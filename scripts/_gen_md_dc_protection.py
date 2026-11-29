# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blog_dc_protection_content as C  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md = (
    "# " + C.TITLE_EN + "\n\n"
    + "**Slug:** " + C.SLUG + "  \n"
    + "**Date:** " + C.DATE + "  \n"
    + "**Read time:** " + str(C.READ_TIME) + " min  \n"
    + "**Tags:** " + ", ".join(C.TAGS) + "\n\n"
    + "---\n\n## English\n\n" + C.BODY_EN + "\n\n"
    + "---\n\n## 中文\n\n" + C.BODY_ZH + "\n"
)
fp = os.path.join(ROOT, ".workbuddy", "output", "blog-bess-dc-protection-2026.md")
with open(fp, "w", encoding="utf-8") as f:
    f.write(md)
print("written", len(md), "chars ->", fp)
