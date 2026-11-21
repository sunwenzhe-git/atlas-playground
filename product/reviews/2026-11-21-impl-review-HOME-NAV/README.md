# 实现代码独立审查 —— impl-review HOME-NAV

## 1. 审查总结

- 结论：**通过**（`PASS`；round 1）
- **应审 2 / 实审 2**
- CLI 状态：`completed`；失败文件：0 个；预算击穿：否；CLI warnings：0 条
- 内容封口：`scope-manifest.json`，2 个实审文件，scope_sha256 `c38d4db516bfde3c…`


## 2.③ Minor

- **D1** `product/prd/home-prd.md:70-70` [test] AC-HOME-004 新增但 E2E 覆盖缺口未登记递延：0.1.2 变更行（home-prd.md:70）「影响」列仅写「home 域 +1 AC」，未沿 0.1.1 行（home-prd.md:69）「E2E 用例随 T5 补」的先例登记递延；e2e-index.md:5-6 仅映射 AC-HOME-001/002，product/e2e/cases/home.md 无导航用例，本次暂存新增的 testid home-nav / home-sec-features / home-sec-about / home-sec-contact（site/index.html:3-11）无任何用例消费；home-prd.md:58-62 不可验 AC 清单为空，AC-HOME-004 亦未声明不可验。触发条件：导航 href 与段落 id 不匹配（如 #features 误写为 #feature）时 E2E 门仍全绿，无任何机器门会红，AC-HOME-004 实际零覆盖。已检查上游守卫：e2e-index 状态列 green 仅覆盖 001/002；本次暂存 diff 不含任何 e2e 文件改动；MANIFEST 权威输入中亦无 AC→E2E 强制映射的约定。判 low：任务卡 HOME-NAV 的完成定义未要求新增 E2E 用例，域内存在 T5 递延先例，属登记缺口而非阻断缺陷；建议在 0.1.2 行补「E2E 用例随 T5 补」类递延说明，或随 T5 补用例时对齐 AC-HOME-004 断言。（回退环：implement）

## 3. 优化建议（other，不计门禁）

- （无）

- triage 提示：AC / 断言本身的缺陷应把回退环改判 `prd` / `e2e` 并登记 backfill（`apply/reference.md` §5.2）；本转换器默认全部 `implement`。
