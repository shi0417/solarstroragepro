# -*- coding: utf-8 -*-
"""Publish India BESS market guide to Supabase via REST (read anon key from .env.local).
Idempotent: skips slug if exists, skips per-locale translations that exist."""
import json
import os
import sys
import urllib.request
import urllib.error

BASE = "https://qujcrmbzuzlgjrexbzga.supabase.co"
ENV_PATH = os.path.join(os.path.dirname(__file__), "..", ".env.local")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blog_india_market_content as C  # noqa: E402


def load_anon_key():
    with open(ENV_PATH, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("NEXT_PUBLIC_SUPABASE_ANON_KEY="):
                return line.split("=", 1)[1].strip()
    raise RuntimeError("anon key not found")


KEY = load_anon_key()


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


def main():
    # 1. slug check
    st, existing = req("GET", "/rest/v1/blog_articles?slug=eq." + C.SLUG + "&select=id,slug")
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

    # 2. existing translations
    st, locs = req("GET", "/rest/v1/blog_article_translations?article_id=eq." + art_id + "&select=locale")
    have = {r["locale"] for r in locs} if isinstance(locs, list) else set()

    payloads = {
        "en": {"article_id": art_id, "locale": "en", "category": C.EN_CATEGORY,
               "title": C.EN_TITLE, "description": C.EN_DESCRIPTION, "body": C.EN_BODY},
        "zh": {"article_id": art_id, "locale": "zh", "category": C.ZH_CATEGORY,
               "title": C.ZH_TITLE, "description": C.ZH_DESCRIPTION, "body": C.ZH_BODY},
    }
    for loc in ("en", "zh"):
        if loc in have:
            print(f"{loc} translation already exists, skip")
            continue
        st, resp = req("POST", "/rest/v1/blog_article_translations", payloads[loc])
        ok = st in (200, 201)
        print(f"{loc} insert: status={st} ok={ok}")
        if not ok:
            print(resp)
            sys.exit(1)

    # 3. verify
    st, arts = req("GET", "/rest/v1/blog_articles?slug=eq." + C.SLUG + "&select=id,slug,date")
    print("verify article:", arts)
    st, trs = req("GET", "/rest/v1/blog_article_translations?article_id=eq." + art_id +
                  "&select=locale,title,category")
    for t in trs:
        print("verify trans:", t["locale"], "|", t["category"], "|", t["title"][:60])


if __name__ == "__main__":
    main()
