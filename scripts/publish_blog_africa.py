# -*- coding: utf-8 -*-
"""Publish Africa BESS market guide to Supabase via REST (read anon key from .env.local).
Idempotent: skips slug if exists, skips per-locale translations that exist.
Falls back to Management API SQL if REST endpoint is unreachable."""
import json
import os
import sys
import urllib.request
import urllib.error

BASE = "https://qujcrmbzuzlgjrexbzga.supabase.co"
ENV_PATH = os.path.join(os.path.dirname(__file__), "..", ".env.local")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blog_africa_content as C  # noqa: E402


def load_key(prefix):
    with open(ENV_PATH, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith(prefix):
                return line.split("=", 1)[1].strip()
    return None


KEY = load_key("NEXT_PUBLIC_SUPABASE_ANON_KEY=")


def req(method, path, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    r = urllib.request.Request(BASE + path, data=data, method=method)
    r.add_header("apikey", KEY)
    r.add_header("Authorization", "Bearer " + KEY)
    if data:
        r.add_header("Content-Type", "application/json")
        r.add_header("Prefer", "return=representation")
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            body = resp.read().decode("utf-8")
            return resp.status, json.loads(body) if body.strip() else []
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8")
    except Exception as e:  # network-level failure -> caller falls back
        return 0, str(e)


def esc(s):
    return s.replace("'", "''")


def sql_publish(art_id=None):
    """Management API fallback: insert missing rows via SQL."""
    import _sb_mgmt
    rows = _sb_mgmt.query("select id from blog_articles where slug = '%s';" % C.SLUG)
    if rows:
        art_id = rows[0]["id"]
    else:
        tags_arr = "{" + ",".join('"%s"' % t for t in C.TAGS) + "}"
        out = _sb_mgmt.query(
            "insert into blog_articles (slug, date, read_time, tags) values ('%s','%s',%d,'%s'::text[]) returning id;"
            % (C.SLUG, C.DATE, C.READ_TIME, tags_arr))
        art_id = out[0]["id"]
        print("SQL: article inserted", art_id)
    for loc, trans in (("en", (C.EN_CATEGORY, C.EN_TITLE, C.EN_DESCRIPTION, C.EN_BODY)),
                       ("zh", (C.ZH_CATEGORY, C.ZH_TITLE, C.ZH_DESCRIPTION, C.ZH_BODY))):
        have = _sb_mgmt.query(
            "select locale from blog_article_translations where article_id = '%s' and locale = '%s';" % (art_id, loc))
        if have:
            print("SQL: %s translation exists, skip" % loc)
            continue
        cat, title, desc, body = trans
        _sb_mgmt.query(
            "insert into blog_article_translations (article_id, locale, category, title, description, body) "
            "values ('%s','%s','%s','%s','%s','%s');" % (art_id, loc, esc(cat), esc(title), esc(desc), esc(body)))
        print("SQL: %s translation inserted" % loc)
    check = _sb_mgmt.query("select id, slug, date from blog_articles where slug = '%s';" % C.SLUG)
    print("SQL verify:", check)
    return art_id


def main():
    st, existing = req("GET", "/rest/v1/blog_articles?slug=eq." + C.SLUG + "&select=id,slug")
    if st == 0:
        print("REST unreachable (%s) -> Management API SQL fallback" % existing)
        sql_publish()
        return
    if st != 200:
        print("slug check failed:", st, existing)
        sys.exit(1)
    if existing:
        art_id = existing[0]["id"]
        print("article exists:", art_id)
    else:
        st, created = req("POST", "/rest/v1/blog_articles",
                          {"slug": C.SLUG, "date": C.DATE, "read_time": C.READ_TIME, "tags": C.TAGS})
        if st not in (200, 201) or not created:
            print("insert article failed:", st, created)
            sys.exit(1)
        art_id = created[0]["id"]
        print("article inserted:", art_id)

    st, locs = req("GET", "/rest/v1/blog_article_translations?article_id=eq." + art_id + "&select=locale")
    have = {r["locale"] for r in locs} if isinstance(locs, list) else set()

    payloads = {
        "en": {"article_id": art_id, "locale": "en", "category": C.EN_CATEGORY,
               "title": C.EN_TITLE, "description": C.EN_DESCRIPTION, "body": C.EN_BODY},
        "zh": {"article_id": art_id, "locale": "zh", "category": C.ZH_CATEGORY,
               "title": C.ZH_TITLE, "description": C.ZH_DESCRIPTION, "body": C.ZH_BODY},
    }
    failed = False
    for loc in ("en", "zh"):
        if loc in have:
            print(f"{loc} translation already exists, skip")
            continue
        st, resp = req("POST", "/rest/v1/blog_article_translations", payloads[loc])
        ok = st in (200, 201)
        print(f"{loc} insert: status={st} ok={ok}")
        if not ok:
            failed = True

    if failed:
        print("-> falling back to Management API SQL for missing rows")
        sql_publish(art_id)
        return

    st, arts = req("GET", "/rest/v1/blog_articles?slug=eq." + C.SLUG + "&select=id,slug,date")
    print("verify article:", arts)
    st, trs = req("GET", "/rest/v1/blog_article_translations?article_id=eq." + art_id +
                  "&select=locale,title,category")
    for t in trs:
        print("verify trans:", t["locale"], "|", t["category"], "|", t["title"][:60])


if __name__ == "__main__":
    main()
