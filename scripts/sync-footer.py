#!/usr/bin/env python3
"""页脚版本字面量单源同步（W3-② 的 playground 局部替身，2026-11-21）。

读 product/facts/home-facts.md frontmatter 的 version/date，重写 site/index.html
页脚行为「版本 <v> · 构建 <date>」。replace 后 grep 断言（EXPERIMENTS R5 教训：
无断言 replace 静默 no-op）。版本 bump 后跑一次本脚本即可全链一致。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
prd = (ROOT / "product/facts/home-facts.md").read_text(encoding="utf-8")
fm = dict(re.findall(r"^(\w+):\s*(.+)$", prd.split("---")[1], re.M))
version = fm["version"].strip().strip("'\"")
date = fm["date"].strip().strip("'\"")
new_footer = f"版本 {version} · 构建 {date}"

site = ROOT / "site/index.html"
t = site.read_text(encoding="utf-8")
t2, n = re.subn(r"版本 \d+\.\d+\.\d+ · 构建 \d{4}-\d{2}-\d{2}", new_footer, t)
# 断言：恰好一处被替换，且新字面量在场、旧值无残留
assert n == 1, f"页脚字面量替换命中 {n} 处（预期 1）"
assert new_footer in t2 and f"版本 {version}" in t2
site.write_text(t2, encoding="utf-8")
print(f"页脚同步完成：{new_footer}")
if __name__ == "__main__":
    sys.exit(0)
