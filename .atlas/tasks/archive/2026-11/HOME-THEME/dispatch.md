# 任务派发执行单 (Task Dispatch) — 落实暗色模式切换：site/index.html 加主题按钮，点击后 html 根元素切换 dark class 全站配色变暗、再点复原，页脚版本随 PRD 0.1.4，满足 AC-HOME-006。

**任务编号**：`HOME-THEME`
**状态**：`in_progress`

## 1. 任务需求 (Task PRD)
# 任务需求卡 — 落实暗色模式切换：site/index.html 加主题按钮，点击后 html 根元素切换 dark class 全站配色变暗、再点复原，页脚版本随 PRD 0.1.4，满足 AC-HOME-006。

**任务编号**：`HOME-THEME`  
**前置依赖**：`无`  
**影响业务域**：`home`

<!-- ATLAS:START -->
atlas-acceptance: AC-HOME-006
<!-- ATLAS:END -->

## 1. 任务背景与目标
落实暗色模式切换：site/index.html 加主题按钮，点击后 html 根元素切换 dark class 全站配色变暗、再点复原，页脚版本随 PRD 0.1.4，满足 AC-HOME-006。

## 2. 确认口径与证据台账 (Confirmed)

| 确认项 | 确认口径 | 证据状态 | 证据指针 |
|---|---|---|---|
| 验收基准 AC-HOME-006 | 满足对应断言并经独立审查通过 | pending | N/A |

## 3. 变更范围与完成定义
- [ ] 代码实现完成，无多余未跟踪修改
- [ ] 暂存区通过 `atlas review --staged` 独立审查
- [ ] 确定性测试/工具链全部通过

## 2. 权威验收标准 (AC Scope)
- **`AC-HOME-006`**：请严格对照此验收项实现业务逻辑

## 3. 受影响域架构透镜 (Domain Focus)
- 业务域 `home` PRD 索引：`product/prd/home-prd.md`

## 4. 最小结构上下文（按改动路径自动注入）
> 本次范围：`site/index.html` · 域 `home`；只注入命中规范，未命中的请按需 Read。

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
   atlas review --unit HOME-THEME --staged
   # 或: python3 scripts/atlas_review.py --unit HOME-THEME --staged
   ```
4. 审查通过并生成 `review.json` 证明后，方可进行提交或进入下一任务。
