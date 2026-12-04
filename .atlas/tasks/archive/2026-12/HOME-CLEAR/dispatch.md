# 任务派发执行单 (Task Dispatch) — 需求工作单元 HOME-CLEAR

**任务编号**：`HOME-CLEAR`
**状态**：`in_progress`

## 1. 任务需求 (Task PRD)
# 任务需求卡 — 需求工作单元 HOME-CLEAR

**任务编号**：`HOME-CLEAR`  
**前置依赖**：`无`  
**影响业务域**：`通用`

<!-- ATLAS:START -->
atlas-acceptance: none
<!-- ATLAS:END -->

## 1. 任务背景与目标
需求工作单元 HOME-CLEAR

## 2. 确认口径与证据台账 (Confirmed)

| 确认项 | 确认口径 | 证据状态 | 证据指针 |
|---|---|---|---|
| 功能实现 | 代码实现符合既有规范且测试绿灯 | pending | N/A |

## 3. 变更范围与完成定义
- [ ] 代码实现完成，无多余未跟踪修改
- [ ] 暂存区通过 `atlas review --staged` 独立审查
- [ ] 确定性测试/工具链全部通过

## 2. 权威验收标准 (AC Scope)
- （无直接关联的业务 AC，遵循常规代码规范及单元测试）

## 3. 受影响域架构透镜 (Domain Focus)
- 通用基础设施 / 跨域

## 4. 最小结构上下文（按改动路径自动注入）
> 本次范围：`product/prd/home-prd.md`, `product/prd/prd.md`, `product/e2e/e2e-index.md`, `product/e2e/cases/home.md`, `site/index.html`；只注入命中规范，未命中的请按需 Read。

### 命中 `site/**` → `.atlas/spec/structure/domains/home.md`

```md
<!-- atlas:facts:begin -->
# home 域 · 逆向导航

> 首页（已定稿）
- 涉及应用：site

## 改动本域前按需 Read

（本域暂无结构文档）

## 使用口径

- 结构事实给**现状与契约**；方法签名 / 字段名等细节以**源码为最终真值**。
- 改公共契约（API / 表结构）前，先看跨域影响。
- 任务级深挖：把上表相关的 1–3 份由 `atlas workflow dispatch` 注入派工单。
<!-- atlas:facts:end -->
## 使用口径

本域承载验收靶场全部页面交互（标题 CTA、三段锚点导航、反馈表单前端确认、暗色主题切换、页脚版本），无后端服务依赖；新增或调整 DOM 交互须保持 `data-testid` 契约与 `product/prd/home-prd.md` 一致。
```

### 命中 `site/**` → `.atlas/spec/conventions/testid.md`

```md
<!-- atlas:testid:begin -->
# testid 约定（实现期）

实现按**第一块（分片应然）**命名 `data-testid`，**不得自造**；既有实现保持现有 `data-testid`（见第二块实然）。

命名规则正文：`.atlas/rings/e2e/reference.md` §4（本文件是**派生视图**，由 `python3 .atlas/scripts/gen_testid_stub.py --root .` 生成，**勿手改**）。

前端扫描源：`site/index.html`。

## 第一块：分片应然（按页）

> 用例分片 `testid:` / step / expected 引用的集合 —— **实现者的命名依据**（应然源）。

| 页 slug | 应然 testid |
|---|---|
| home | `home-cta-btn` |
| home | `home-panel` |
| home | `home-title` |

## 第二块：前端实然（按页）

> 前端源码已有的 `data-testid` —— 现状；与第一块的差集 = 待实现面 / 漂移面。

| 页 slug | 实然 testid |
|---|---|
| home | `home-cta-btn` |
| home | `home-panel` |
| home | `home-title` |

<!-- atlas:testid:end -->
```


## 5. 执行规范与完成定义 (Instructions for Agent)
1. 请依据上述需求卡与 AC 断言完成代码修改；
2. 修改完成后，请执行 `git add <改动文件>` 暂存修改；
3. 运行暂存区独立审查与测试：
   ```bash
   atlas review --unit HOME-CLEAR --staged
   # 或: python3 scripts/atlas_review.py --unit HOME-CLEAR --staged
   ```
4. 审查通过并生成 `review.json` 证明后，方可进行提交或进入下一任务。

## 6. 召回校准（advisory）

- 信号：`prediction_blocked_dirty`
- 无 FRAS 账文件（请直读源码，收口时考虑补账）：`product/e2e/cases/home.md`、`product/e2e/e2e-index.md`、`product/prd/home-prd.md`、`product/prd/prd.md`、`site/index.html`
