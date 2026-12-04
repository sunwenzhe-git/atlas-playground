---
paths:
  - '**'
---

<!-- atlas:facts:begin -->
# 验收靶场 · 代码导航（codebase tour）

> atlas 结构基线蒸馏的**入口索引**——告诉 agent **去哪读**，不复制结构事实正文。基线 `e19918016f4ead2b7d19ae44d15847a84e607750`。

## 项目概况

- 应用：`site`（landing）
- 候选域：1


## 全局事实（跨域）

| 事实 | 出处 |
|---|---|
| 目录与模块地图 | `.atlas/spec/structure/global/directory-map.md` |
| 全站路由总表 | `.atlas/spec/structure/global/routes.md` |

## 域速查表

| 域 | 中文名 | 涉及 app | 状态 |
|---|---|---|---|
| `home` | 首页 | site | 已定稿 |

> 碰某域代码时，对应 `.atlas/spec/structure/domains/<domain>.md` 会自动注入，含该域结构文档链接。

## 维护约定

- **事实区**：标记内由 `refresh_structure.py`（`after_finish` hook）刷新。
- **语义区**：标记外内容由结构环语义维护（AI / 人工）。
- 技术栈 / 启动、测试 / 运行见 `_meta.json` 的 `truth_carriers`（缺省为项目根 `README.md`）。
<!-- atlas:facts:end -->
## 维护约定

- **事实区**：标记内由 `refresh_structure.py` 刷新。
- **语义区**：标记外内容由结构环语义维护，覆盖全站静态展示页域边界与靶场基线约束。
