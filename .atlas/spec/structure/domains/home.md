---
paths:
  - 'site/**'
---

<!-- atlas:facts:begin -->
# home 域 · 结构导航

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

本域承载验收靶场全部页面交互（标题 CTA、三段锚点导航、反馈表单前端确认、暗色主题切换、页脚版本），无后端服务依赖；新增或调整 DOM 交互须保持 `data-testid` 契约与 `product/facts/home-facts.md` 一致。
