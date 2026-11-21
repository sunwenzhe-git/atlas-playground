# 实现代码独立审查 —— impl-review HOME-FEEDBACK

## 1. 审查总结

- 结论：**通过**（`PASS`；round 7）
- **应审 2 / 实审 2**
- CLI 状态：`completed`；失败文件：0 个；预算击穿：否；CLI warnings：0 条
- **升级复议（4 轮收敛上限，本轮 round 7）**：→ `atlas-playground-keeper（维护者）`：scope 锚与暂存面对齐收口（前轮污染已清理，实审集=暂存集=2 业务文件）
- 内容封口：`scope-manifest.json`，2 个实审文件，scope_sha256 `520b652f1b9d8fc4…`


## 2.③ Minor

- **D1** `product/prd/home-prd.md:41-51` [maintainability] 版本字面量仍为四处手工复制，r1-D1 的最小修复已落实但根因未除。证据链：当前暂存内容四处版本字面量已全部一致为 0.1.3（frontmatter product/prd/home-prd.md:7；HOME-R-003 home-prd.md:41；AC-HOME-003 home-prd.md:51；页脚 site/index.html:24，经 `git show :product/prd/home-prd.md | sed -n '41p;51p'` 与 `git show :site/index.html | grep home-footer` 双向复核），判据与实现不再矛盾；但「版本随 PRD 版本走」仍靠人手同步 4 处——本轮 0.1.2→0.1.3 正是靠再手抄两行才对齐，下一轮升版（0.1.4）将重演同一多点位手工同步，漏任一处即复发 r1-D1 同型缺陷（AC 字面量断言打红）。非阻断：本 changeset 内四处已核一致。建议：在 R-003/AC-003 处改用符号化表述（如「版本号 = 本 PRD frontmatter version 字段」），把字面量收敛到 frontmatter 单点。｜建议：| `HOME-R-003` | 页脚常驻显示「版本 <本 PRD version 字段> · 构建 2026-11-21」（版本随 PRD 版本走） | `FN-HOME-003` | 页面加载 | P2 | home |（回退环：implement）
- **D2** `site/index.html:12-16` [maintainability] 新增 5 个 data-testid（home-feedback-form/name/message/submit/confirm，site/index.html:12-16）均不在分片应然集合内：testid 约定（.atlas/spec/conventions/testid.md 第一块，经派发单 .atlas/tasks/HOME-FEEDBACK/dispatch.md §4 注入）明确「按第一块（分片应然）命名、不得自造」，而应然集合仅含 home-cta-btn/home-panel/home-title（product/e2e/cases/home.md 现仅 E2E-HOME-001/002 两条，无反馈表单用例）。因本任务口径将 E2E 用例推迟到 T5（home-prd.md:74 变更记录「E2E 用例随 T5 补」，与 product/e2e/e2e-index.md 仅两案的现状一致、如实），应然集合尚无从包含反馈 testid，此为流程时序使然、非实现过错；但后果是应然⊖实然漂移面挂起：T5 写用例时必须逐字引用这 5 个 id，且派生视图（gen_testid_stub.py 扫描 site/index.html 生成）需再生成，否则漂移面误报。建议：T5 补用例时以 site/index.html:12-16 现有 id 为准落分片，并重跑 `python3 .atlas/scripts/gen_testid_stub.py --root .` 刷新派生视图。（回退环：implement）

## 3. 优化建议（other，不计门禁）

- （无）

- triage 提示：AC / 断言本身的缺陷应把回退环改判 `prd` / `e2e` 并登记 backfill（`apply/reference.md` §5.2）；本转换器默认全部 `implement`。
