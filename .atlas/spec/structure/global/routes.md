<!-- atlas:facts:begin -->
# 全站路由总表

> 取证：`site/index.html`；`实现状态` 仅 landing 需要，全部元素直接在单页加载。

| 应用 | 页面/路由 | 域 | 用途 | 关键交互 | 实现状态 | 来源文件 |
|---|---|---|---|---|---|---|
| site | `/index.html` | `home` | 验收靶场首页（标题展示、导航锚点、反馈表单、主题切换、页脚） | 主按钮更新标题与面板、`home-theme-btn` 切换 dark 类、提交反馈展示确认文案 | 已实现 | `site/index.html` |
<!-- atlas:facts:end -->

## 语义说明

仅含静态单页路由 `/index.html`，页面内 `#features` / `#about` / `#contact` 为同页锚点跳转。
