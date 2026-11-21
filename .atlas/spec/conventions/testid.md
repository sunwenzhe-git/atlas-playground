---
paths:
  - 'site/**'
---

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
