# 任务需求卡 — 首页内联脚本外置（行为等价重构）

**任务编号**：`HOME-CLEAR`
**前置依赖**：`无`
**影响业务域**：`home`

<!-- ATLAS:START -->
atlas-acceptance: none（reason=行为等价重构，不改变任何既有 AC 的可观测行为，无新增业务验收；owner=maintainer；due=2026-12-31）
<!-- ATLAS:END -->

## 1. 任务背景与目标

`site/index.html` 现有两段内联脚本（反馈表单提交确认、主题切换）。内联脚本与页面结构混排，后续调整交互需在 HTML 中定位；本任务把两段脚本抽到同目录 `site/app.js`，页面改为外链引用，行为与 `data-testid` 契约完全不变。

## 2. 确认口径与证据台账 (Confirmed)

| 确认项 | 确认口径 | 证据状态 | 证据指针 |
|---|---|---|---|
| 行为等价 | 既有 E2E 用例（E2E-HOME-001..006）覆盖的交互语义不变 | verified | product/e2e/cases/home.md |
| 结构契约 | `data-testid` 集合与 DOM 层级不变 | verified | site/index.html |

## 3. 变更范围与完成定义

- [ ] `site/index.html` 移除内联脚本，改为 `<script src="app.js"></script>`
- [ ] 新增 `site/app.js`，承载反馈提交与主题切换两个监听器
- [ ] `atlas check --fast` 0 FAIL（WARN 为基线预期态）
