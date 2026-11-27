---
paths:
  - 'site/**'
---

<!-- atlas:facts:begin -->
# home 域 · 逆向导航

> 首页（已定稿）
- 涉及应用：site

## 改动本域前按需 Read

- 产品需求：`product/prd/home-prd.md`
- 全站目录与路由：`global/directory-map.md`、`global/routes.md`
- 页面实现：`site/index.html`
<!-- atlas:facts:end -->

## 使用口径

本域承载验收靶场全部页面交互（标题 CTA、三段锚点导航、反馈表单前端确认、暗色主题切换、页脚版本），无后端服务依赖；新增或调整 DOM 交互须保持 `data-testid` 契约与 `product/prd/home-prd.md` 一致。
