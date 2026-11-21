# 实现方案 — HOME-E2E-T5

- acs: AC-HOME-003,AC-HOME-004,AC-HOME-005,AC-HOME-006

## 方案说明

- 用例 ×4（E2E-HOME-003..006）过 §12 设计期审查四轮（r1 抓 4 真缺陷，r4 PASS）
- spec：`product/e2e/scripts/home.spec.ts`（生成器 --apply，独立审查门 ok）
- 主题观测代理：页脚 data-theme（html 根 dark class 两值原子同步；初始缺席态保基线安全）
- 审查证据：`product/reviews/2026-11-21-impl-review-HOME-E2E-T5/review.json`（PASS）
- 结构类登记：AC-HOME-003/004（PRD 结构类清单）
