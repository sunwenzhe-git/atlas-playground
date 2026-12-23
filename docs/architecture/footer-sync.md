---
mechanism-paths:
  - scripts/sync-footer.py
  - site/index.html
  - product/facts/home-facts.md
---

# 页脚版本字面量同步机制

页脚「版本 X · 构建 Y」不是手写内容：唯一事实源是 `product/facts/home-facts.md`
frontmatter 的 `version`/`date`，`scripts/sync-footer.py` 读取后重写
`site/index.html` 页脚行为字面量。

为什么不是直接手改页脚：版本 bump 只动 PRD 一处，页脚跟着脚本走，杜绝双源
漂移——页脚字面量曾滞留旧构建日期，2026-11-21 靠本机制单源化（见
EXPERIMENTS.md W3-②）。

为什么脚本里必须有断言：replace 静默 no-op 是 R5 实测教训——正则不命中时
`re.subn` 返回 0 但不报错，页面看起来「同步成功」实未写入。脚本的断言锁三件
事：恰好替换一处、新字面量在场、旧值无残留。

改动边界：改 `version`/`date` 只动 home-facts.md 然后跑一次脚本；改页脚结构
（`data-testid`、文案模板）须同步核对 sync-footer.py 的正则与断言是否仍然
恰好命中一处。
