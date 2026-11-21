# 实现代码独立审查 —— impl-review HOME-FOOTER

## 1. 审查总结

- 结论：**通过**（`PASS`；round 1）
- **应审 2 / 实审 2**
- CLI 状态：`completed`；失败文件：0 个；预算击穿：否；CLI warnings：0 条
- 内容封口：`scope-manifest.json`，2 个实审文件，scope_sha256 `c58b935d57c1e7ad…`


## 2.③ Minor

- **D1** `product/prd/home-prd.md:7-8` [documentation] 域级 PRD 自述版本与本次变更不一致：frontmatter 仍为 `version: 0.1.0`、`date: "2026-10-25"`（home-prd.md:7-8），而同一暂存改动新增了 0.1.1 修订记录行（home-prd.md:66）、规则 HOME-R-003（home-prd.md:39）并要求页面自证「版本 0.1.1」（site/index.html:6 页脚）。触发条件：任何以 frontmatter version 为键的读者/工具会读到 0.1.0，与页面自证的 0.1.1 冲突。已检查上游守卫：MANIFEST 五个权威输入与暂存 diff 中均无「收口时才 bump frontmatter」的成文约定；若项目确有该约定则本条可忽略，但当前证据链内不可见。判 low：0.1.1 行标注「进行中」，bump 时机存在合理解释，不阻断收口。（回退环：implement）
- **D2** `product/prd/home-prd.md:47-47` [test] AC-HOME-003 断言弱于其回指规则：AC 仅断言「页脚含『版本 0.1.1』」（home-prd.md:47），而 HOME-R-003 要求「页脚常驻显示『版本 0.1.1 · 构建 2026-11-21』」（home-prd.md:39）——构建日期与「常驻」（页面加载即存在、非交互后才出现）两个维度未被 AC 覆盖；只渲染「版本 0.1.1」的页脚也能过 AC 但违反规则。当前实现（site/index.html:6，静态 footer、完整字符串）无实际缺陷，故判 low；但 home-prd.md:66 已声明 E2E 用例随 T5 补，届时用例断言应对齐规则全文（含「构建 2026-11-21」）并覆盖加载即渲染，避免判据永久弱于规则。（回退环：implement）

## 3. 优化建议（other，不计门禁）

- （无）

- triage 提示：AC / 断言本身的缺陷应把回退环改判 `prd` / `e2e` 并登记 backfill（`apply/reference.md` §5.2）；本转换器默认全部 `implement`。
