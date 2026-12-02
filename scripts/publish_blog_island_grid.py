# -*- coding: utf-8 -*-
"""Publish island-grid-battery-storage-diesel-replacement-guide to Supabase.
REST-first (idempotent: slug check -> per-locale skip), Management API SQL fallback."""
import json, os, sys, subprocess, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog_island_grid_content import SLUG, DATE, READ_TIME, TAGS, EN, ZH

ENV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env.local")
with open(ENV, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line.startswith("NEXT_PUBLIC_SUPABASE_ANON_KEY="):
            ANON = line.split("=", 1)[1].strip()
        if line.startswith("NEXT_PUBLIC_SUPABASE_URL="):
            BASE = line.split("=", 1)[1].strip()

REST_URL = f"{BASE}/rest/v1"


def curl(method, url, data=None):
    cmd = ["curl", "-s", "--max-time", "60", "--ssl-no-revoke", "-X", method, url,
           "-H", f"apikey: {ANON}", "-H", f"Authorization: Bearer {ANON}",
           "-H", "Content-Type: application/json"]
    if method == "POST":
        cmd += ["-H", "Prefer: return=representation"]
        tmp = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
        json.dump(data, tmp, ensure_ascii=False)
        tmp.close()
        cmd += ["--data-binary", "@" + tmp.name]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    return r.stdout.strip()


def rest_get(path):
    out = curl("GET", REST_URL + path)
    if not out:
        return None
    try:
        return json.loads(out)
    except Exception:
        return None


def rest_post(path, data):
    out = curl("POST", REST_URL + path, data)
    if not out:
        return "empty", None
    try:
        return "ok", json.loads(out)
    except Exception:
        return "bad", out


def sql_fallback():
    """Management API SQL fallback."""
    from _sb_mgmt import query, esc
    rows = query(f"select id from blog_articles where slug='{SLUG}'")
    if rows and rows[0].get("id"):
        aid = rows[0]["id"]
        existing = query(f"select locale from blog_article_translations where article_id='{aid}'")
        have = {r["locale"] for r in existing}
    else:
        tag_lit = "{" + ",".join(TAGS) + "}"
        r = query(f"insert into blog_articles (slug,date,read_time,tags) values "
                  f"('{SLUG}','{DATE}',{READ_TIME},'{tag_lit}') returning id")
        aid = r[0]["id"]
        have = set()
    for loc in (EN, ZH):
        if loc["locale"] in have:
            print(f"[sql] zh/en {loc['locale']} already exists, skip")
            continue
        q = ("insert into blog_article_translations (article_id,locale,category,title,description,body) "
             f"values ('{aid}','{loc['locale']}','{esc(loc['category'])}','{esc(loc['title'])}',"
             f"'{esc(loc['description'])}','{esc(loc['body'])}')")
        query(q)
        print(f"[sql] inserted {loc['locale']}")
    print("[sql] done, article_id =", aid)


def main():
    arts = rest_get("/blog_articles?select=id,slug&slug=eq." + SLUG)
    if arts is None:
        print("[rest] read failed -> SQL fallback")
        return sql_fallback()
    print(f"[rest] slug check: {len(arts)} match(es)")

    aid = arts[0]["id"] if arts else None
    if not aid:
        st, rep = rest_post("/blog_articles", {"slug": SLUG, "date": DATE, "read_time": READ_TIME, "tags": TAGS})
        if st == "ok" and isinstance(rep, list) and rep:
            aid = rep[0]["id"]
            print("[rest] article inserted, id =", aid)
        else:
            print("[rest] article insert failed -> SQL fallback; resp:", str(rep)[:300])
            return sql_fallback()
    else:
        print("[rest] article exists, id =", aid)

    tr = rest_get(f"/blog_article_translations?select=locale&article_id=eq.{aid}")
    have = {r["locale"] for r in tr} if tr else set()
    for loc in (EN, ZH):
        if loc["locale"] in have:
            print(f"[rest] {loc['locale']} already exists, skip")
            continue
        st, rep = rest_post("/blog_article_translations", {
            "article_id": aid, "locale": loc["locale"], "category": loc["category"],
            "title": loc["title"], "description": loc["description"], "body": loc["body"]})
        ok = st == "ok" and isinstance(rep, list) and rep
        print(f"[rest] insert {loc['locale']}: {'OK' if ok else 'FAILED ' + str(rep)[:200]}")

    chk = rest_get(f"/blog_articles?select=id,slug,date&slug=eq.{SLUG}")
    print("[verify]", json.dumps(chk, ensure_ascii=False)[:200])
    body = rest_get(f"/blog_article_translations?select=locale&article_id=eq.{aid}")
    print("[verify] locales:", json.dumps(body))


if __name__ == "__main__":
    main()
