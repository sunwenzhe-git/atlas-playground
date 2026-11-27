<!-- atlas:facts:begin -->
# 目录与模块地图

> B 类事实：一级目录全部 + 关键二级模块；`域` 列给出模块→域映射（须与 `_meta.json.domains` 一致）。

| 路径 | 类型 | 职责（一句话） | 域 | 备注 |
|---|---|---|---|---|
| `site/index.html` | 页面源码 | 验收靶场单页入口（导航、标题/面板、反馈表单、暗色主题、页脚） | `home` | 纯静态 HTML + 内联脚本 |
| `product/prd/` | 产品需求资产 | 全局 PRD 与 `home` 域需求规约 | `home` | Truth source |
| `product/e2e/` | E2E 资产 | E2E 用例索引与分片、Playwright 运行配置 | `home` | `runner: node-playwright` |
| `docs/` | 设计文档 | 靶场实验设计与评估记录 | — | 非运行时 |
| `scripts/` | 辅助脚本 | 靶场本地辅助脚本 | — | 非业务源码 |
| `.atlas/` | Atlas 装配与账本 | 装配引擎、结构事实基线与任务账本 | — | `baseline-post-t5` 不改写 |
<!-- atlas:facts:end -->

## 语义说明

本靶场为单页前端（app `site`），单一业务域 `home` 全部代码落于 `site/index.html`。
