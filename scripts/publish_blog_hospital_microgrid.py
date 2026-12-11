# -*- coding: utf-8 -*-
"""Idempotent publisher for the hospital BESS article via Supabase REST API.

Usage: python scripts/publish_blog_hospital_microgrid.py
Reads the anon key from .env.local. Uses curl --ssl-no-revoke (schannel) with
retry, and writes JSON payloads to temp files so multiline bodies survive.
"""
import json
import os
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import blog_hospital_microgrid_content as C  # noqa: E402

BASE = "https://qujcrmbzuzlgjrexbzga.supabase.co/rest/v1"
PROJECT = "qujcrmbzuzlgjrexbzga"


def load_key():
    env = os.path.join(ROOT, ".env.local")
    with open(env, encoding="utf-8") as f:
        for line in f:
            if line.strip().startswith("NEXT_PUBLIC_SUPABASE_ANON_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise RuntimeError("NEXT_PUBLIC_SUPABASE_ANON_KEY not found in .env.local")


KEY = load_key()
HDRS = [
    "-H", f"apikey: {KEY}",
    "-H", f"Authorization: Bearer {KEY}",
    "-H", "Content-Type: application/json",
]


def curl(method, url, payload=None, prefer_repr=True, attempts=4):
    cmd = ["curl", "-s", "--ssl-no-revoke", "-X", method, url] + HDRS
    if prefer_repr:
        cmd += ["-H", "Prefer: return=representation"]
    tmp = None
    if payload is not None:
        fd, tmp = tempfile.mkstemp(suffix=".json", dir=HERE)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False)
        cmd += ["-d", f"@{tmp}"]
    last = ""
    try:
        for i in range(attempts):
            try:
                r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=60)
                out = (r.stdout or "").strip()
                if r.returncode == 0:
                    return json.loads(out) if out else []
                last = f"exit {r.returncode}: {(r.stderr or '')[:200]}"
            except Exception as e:  # noqa: BLE001
                last = str(e)
            if i < attempts - 1:
                time.sleep(2 * (i + 1))
        raise RuntimeError(f"curl failed after {attempts} attempts ({method} {url}): {last}")
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)


def main():
    slug = C.SLUG
    print(f"[1/5] slug check: {slug}")
    articles = curl("GET", f"{BASE}/blog_articles?select=id,slug&slug=eq.{slug}")
    article_id = None
    if articles:
        article_id = articles[0]["id"]
        print(f"  -> exists, id={article_id}")
    else:
        print("  -> not found, will insert")

    translations = curl("GET", f"{BASE}/blog_article_translations?select=locale,body&article_id=eq.{article_id}") if article_id else []
    have = {t["locale"] for t in translations if t.get("body")}
    print(f"  -> locales already present: {sorted(have) or 'none'}")

    if not article_id:
        print("[2/5] inserting blog_articles record")
        article = {
            "slug": slug,
            "date": C.DATE,
            "read_time": C.READ_TIME,
            "tags": C.TAGS,
        }
        res = curl("POST", f"{BASE}/blog_articles", article)
        if not res:
            raise RuntimeError("article insert returned empty representation")
        article_id = res[0]["id"]
        print(f"  -> new id={article_id}")

    payloads = {
        "en": {
            "article_id": article_id, "locale": "en",
            "category": C.CATEGORY_EN, "title": C.TITLE_EN,
            "description": C.DESC_EN, "body": C.BODY_EN,
        },
        "zh": {
            "article_id": article_id, "locale": "zh",
            "category": C.CATEGORY_ZH, "title": C.TITLE_ZH,
            "description": C.DESC_ZH, "body": C.BODY_ZH,
        },
    }

    print("[3/5] inserting translations")
    for loc in ("en", "zh"):
        if loc in have:
            print(f"  -> {loc} already present, skipping")
            continue
        curl("POST", f"{BASE}/blog_article_translations", payloads[loc])
        print(f"  -> {loc} inserted")

    print("[4/5] verifying")
    verify = curl("GET", f"{BASE}/blog_articles?select=id,slug,date,read_time,tags&slug=eq.{slug}")
    print(json.dumps(verify, ensure_ascii=False))
    trans = curl("GET", f"{BASE}/blog_article_translations?select=locale,title,category,body&article_id=eq.{article_id}")
    for t in trans:
        body = t.get("body") or ""
        print(f"  {t['locale']}: title={t.get('title')!r}, body_chars={len(body)}, h2={body.count(chr(10)+'## ')}, links={body.count('](/')}, doubled_quotes={body.count(chr(34)*2)}")

    print("[5/5] done. ARTICLE_ID=" + article_id)


if __name__ == "__main__":
    main()
