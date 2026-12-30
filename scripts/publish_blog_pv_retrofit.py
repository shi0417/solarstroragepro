# -*- coding: utf-8 -*-
"""Publish solar-pv-plant-bess-retrofit-surplus-interconnection-guide-2026. REST-first, idempotent, SQL fallback."""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog_pv_retrofit_bess_content import SLUG, DATE, READ_TIME, TAGS, EN, ZH
from _sb_mgmt import query as sql_query, esc as sql_esc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = os.path.join(ROOT, ".env.local")


def load_key():
    for line in open(ENV, encoding="utf-8"):
        if line.startswith("NEXT_PUBLIC_SUPABASE_ANON_KEY"):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise RuntimeError("anon key not found")


KEY = load_key()
BASE = "https://qujcrmbzuzlgjrexbzga.supabase.co/rest/v1"
HDR = ["-H", f"apikey: {KEY}", "-H", f"Authorization: Bearer {KEY}"]


def curl(args):
    cmd = ["curl", "-s", "--ssl-no-revoke", "--max-time", "60"] + HDR + args
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout.strip()


def curl_post(table, payload):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)
    try:
        return curl([
            "-X", "POST", f"{BASE}/{table}",
            "-H", "Content-Type: application/json",
            "-H", "Prefer: return=representation",
            "-d", f"@{path}",
            "-w", "\n__HTTP:%{http_code}",
        ])
    finally:
        os.unlink(path)


def rest_ok(resp):
    return "__HTTP:201" in resp or "__HTTP:200" in resp


def strip_http(resp):
    return resp.split("\n__HTTP:")[0].strip()


# ---- 1. slug check (REST, fallback SQL) ----
existing = curl([f"{BASE}/blog_articles?select=id,slug&slug=eq.{SLUG}"])
if not existing or "connection" in existing.lower() or existing.startswith("curl:"):
    rows = sql_query(f"select id,slug from blog_articles where slug='{sql_esc(SLUG)}'")
else:
    rows = json.loads(existing) if existing.startswith("[") else []

if rows:
    article_id = rows[0]["id"]
    print(f"[INFO] Article already exists: {article_id} ({SLUG})")
else:
    payload = {"slug": SLUG, "date": DATE, "read_time": READ_TIME, "tags": TAGS}
    resp = curl_post("blog_articles", payload)
    if rest_ok(resp):
        created = json.loads(strip_http(resp))
        article_id = created[0]["id"]
        print(f"[OK] REST inserted article {article_id}")
    else:
        print("[WARN] REST article insert failed:", resp[:400])
        tags_lit = "{" + ",".join('"' + sql_esc(t) + '"' for t in TAGS) + "}"
        sql_query(
            f"insert into blog_articles (slug,date,read_time,tags) "
            f"values ('{sql_esc(SLUG)}','{sql_esc(DATE)}',{READ_TIME},'{tags_lit}'::text[]) "
            f"returning id"
        )
        rows = sql_query(f"select id from blog_articles where slug='{sql_esc(SLUG)}'")
        article_id = rows[0]["id"]
        print(f"[OK] SQL inserted article {article_id}")

# ---- 2. translations (per-locale, idempotent) ----
for locale, data in (("en", EN), ("zh", ZH)):
    chk = curl([f"{BASE}/blog_article_translations?select=id&article_id=eq.{article_id}&locale=eq.{locale}"])
    if chk and chk.startswith("[") and len(json.loads(chk)) > 0:
        print(f"[INFO] {locale} translation already exists, skip")
        continue
    payload = {
        "article_id": article_id,
        "locale": locale,
        "category": data["category"],
        "title": data["title"],
        "description": data["description"],
        "body": data["body"],
    }
    resp = curl_post("blog_article_translations", payload)
    if rest_ok(resp):
        print(f"[OK] REST inserted {locale} translation ({len(data['body'])} chars)")
    else:
        print(f"[WARN] REST {locale} insert failed:", resp[:400])
        sql_query(
            "insert into blog_article_translations (article_id,locale,category,title,description,body) values ("
            f"'{sql_esc(article_id)}','{locale}','{sql_esc(data['category'])}',"
            f"'{sql_esc(data['title'])}','{sql_esc(data['description'])}','{sql_esc(data['body'])}')"
        )
        print(f"[OK] SQL inserted {locale} translation ({len(data['body'])} chars)")

# ---- 3. verify ----
verify = curl([f"{BASE}/blog_article_translations?select=locale,category,title,body&article_id=eq.{article_id}"])
if verify and verify.startswith("["):
    for t in json.loads(verify):
        body = t.get("body", "") or ""
        print(f"[VERIFY] {t['locale']}: {len(body)} chars, h2={body.count(chr(10)+'## ')}, "
              f"tables={body.count('|---')}, links={body.count('](/')}, doubled-quotes={body.count(chr(39)*2)}")
        print(f"         title: {t.get('title')}")
else:
    rows = sql_query(f"select locale,category,title,body from blog_article_translations where article_id='{sql_esc(article_id)}'")
    for t in rows:
        body = t.get("body", "") or ""
        print(f"[VERIFY-SQL] {t['locale']}: {len(body)} chars, h2={body.count(chr(10)+'## ')}")

print("[DONE] article_id =", article_id)
