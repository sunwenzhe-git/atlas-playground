#!/usr/bin/env python3
"""gen_demo_pages.py — 演示页面生成器（版面骨架实验证明段，构造协议见 product/layout/README.md）。

【已退役 2026-12-10】本件为 atlas-playground 自养靶场实验底稿（证明段页面生成器），**已被正式件取代**：
生产通道 = Atlas `scripts/gen_layout_spec.py`（RFC-20261209-02 / D223）。
保留原因 = 实验取证底稿（五判据实测 + 变异 4/4 记录见 atlas `archive/2026-12-09/layout-skeleton-pilot/`）。
**不再维护、不入装配集**；如需复跑实验，直接运行本件（依赖不变）。

确定性生成：10 个典型后台页 `site/<slug>.html` + 共享样式 `site/app.css` +
对应骨架声明 `product/layout/<slug>.md`。同输入同输出；变异验证后重跑本脚本即还原。
testid 纪律按 rings/e2e/reference.md §4：交互元素 + 断言所需容器有锚；区块容器/逐行元素不打。
"""
from __future__ import annotations

from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
SITE = PKG / "site"
LAYOUT = PKG / "product" / "layout"

CSS = """/* 三版式共享样式（侧边栏 / 顶部导航 / 居中卡） */
* { box-sizing: border-box; margin: 0; }
body { font: 14px/1.5 system-ui, sans-serif; color: #1f2329; }
.sidebar-layout { display: flex; min-height: 100vh; }
.sidebar-layout aside { width: 180px; background: #f5f6f7; padding: 16px 12px; }
.sidebar-layout aside a { display: block; padding: 6px 8px; color: #1f2329; text-decoration: none; border-radius: 4px; }
.sidebar-layout aside a:hover, .sidebar-layout aside a.active { background: #e2e3e5; }
.sidebar-layout main { flex: 1; padding: 20px 24px; }
.topnav-layout header { display: flex; gap: 16px; align-items: center; padding: 10px 24px; background: #f5f6f7; }
.topnav-layout header a { color: #1f2329; text-decoration: none; }
.topnav-layout main { padding: 20px 24px; }
.center-card { display: flex; align-items: center; justify-content: center; min-height: 100vh; }
.center-card .card { width: 320px; border: 1px solid #e2e3e5; border-radius: 8px; padding: 24px; }
.filterbar { display: flex; gap: 8px; margin-bottom: 12px; }
input, textarea, select { padding: 6px 8px; border: 1px solid #d0d3d6; border-radius: 4px; }
button { padding: 6px 14px; border: 1px solid #d0d3d6; border-radius: 4px; background: #fff; cursor: pointer; }
button.primary { background: #3370ff; color: #fff; border-color: #3370ff; }
table { width: 100%; border-collapse: collapse; }
th, td { border-bottom: 1px solid #f0f1f2; padding: 8px 10px; text-align: left; }
.pager { display: flex; gap: 8px; align-items: center; margin-top: 12px; }
.cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-bottom: 12px; }
.cards .card { border: 1px solid #e2e3e5; border-radius: 8px; padding: 14px; }
.kpis { display: flex; gap: 12px; margin-bottom: 16px; }
.kpis .kpi { flex: 1; border: 1px solid #e2e3e5; border-radius: 8px; padding: 14px; }
.kpis .kpi b { font-size: 22px; display: block; }
.two-col { display: flex; gap: 24px; }
.two-col .col { flex: 1; }
.two-col .col h3 { margin-bottom: 8px; }
.fieldline { margin-bottom: 10px; }
.fieldline label { display: block; color: #646a73; margin-bottom: 4px; }
.timeline { border-left: 2px solid #e2e3e5; padding-left: 14px; }
.timeline li { margin-bottom: 10px; list-style: none; }
form.group { border: 1px solid #e2e3e5; border-radius: 8px; padding: 16px; margin-bottom: 16px; max-width: 520px; }
"""

def pager(tid_prefix: str) -> str:
    return (f'<div class="pager"><button data-testid="{tid_prefix}-pager-prev">上一页</button>'
            f'<span data-testid="{tid_prefix}-pager-indicator">1 / 3</span>'
            f'<button data-testid="{tid_prefix}-pager-next">下一页</button></div>')

PAGES: list[dict] = [
    dict(slug="dashboard", kind="sidebar", title="仪表盘", nav=True, skeleton="""layout: dashboard
  区块: 侧边栏 = dashboard-nav-orders
  区块: KPI行 = dashboard-kpi-orders
  区块: 图表行 = dashboard-chart-trend
  侧边栏 在 KPI行 左边
  KPI行 在 图表行 上方
""", body=lambda p: f"""
  <div class="kpis">
    <div class="kpi" data-testid="{p}-kpi-orders"><span>今日订单</span><b>128</b></div>
    <div class="kpi" data-testid="{p}-kpi-gmv"><span>今日 GMV</span><b>¥86,400</b></div>
    <div class="kpi" data-testid="{p}-kpi-users"><span>活跃用户</span><b>2,043</b></div>
    <div class="kpi" data-testid="{p}-kpi-conv"><span>转化率</span><b>3.2%</b></div>
  </div>
  <div class="cards">
    <div class="card" data-testid="{p}-chart-trend">趋势图占位</div>
    <div class="card" data-testid="{p}-chart-channel">渠道分布占位</div>
  </div>
"""),
    dict(slug="orders", kind="sidebar", title="订单列表", nav=True, skeleton="""layout: orders
  区块: 侧边栏 = orders-nav-dashboard
  区块: 筛选栏 = orders-filter-input
  区块: 表格 = orders-table
  区块: 分页 = orders-pager-next
  侧边栏 在 筛选栏 左边
  筛选栏 在 表格 上方
  表格 在 分页 上方
""", body=lambda p: f"""
  <div class="filterbar">
    <input data-testid="{p}-filter-input" placeholder="搜订单号">
    <select data-testid="{p}-filter-status"><option>全部状态</option><option>已支付</option></select>
    <button class="primary" data-testid="{p}-filter-btn">查询</button>
  </div>
  <table data-testid="{p}-table"><thead><tr><th>订单号</th><th>金额</th><th>状态</th></tr></thead>
  <tbody>
    <tr><td>SO-2026-1001</td><td>¥299.00</td><td>已支付</td></tr>
    <tr><td>SO-2026-1002</td><td>¥1,280.00</td><td>待支付</td></tr>
    <tr><td>SO-2026-1003</td><td>¥89.00</td><td>已发货</td></tr>
    <tr><td>SO-2026-1004</td><td>¥456.00</td><td>已完成</td></tr>
  </tbody></table>
  {pager(p)}
"""),
    dict(slug="users", kind="sidebar", title="用户列表", nav=True, skeleton="""layout: users
  区块: 侧边栏 = users-nav-dashboard
  区块: 搜索栏 = users-filter-input
  区块: 表格 = users-table
  区块: 分页 = users-pager-next
  侧边栏 在 搜索栏 左边
  搜索栏 在 表格 上方
  表格 在 分页 上方
""", body=lambda p: f"""
  <div class="filterbar">
    <input data-testid="{p}-filter-input" placeholder="搜用户名/手机号">
    <button class="primary" data-testid="{p}-filter-btn">搜索</button>
  </div>
  <table data-testid="{p}-table"><thead><tr><th>用户</th><th>手机号</th><th>注册时间</th></tr></thead>
  <tbody>
    <tr><td>张三</td><td>138****0001</td><td>2026-11-02</td></tr>
    <tr><td>李四</td><td>139****0002</td><td>2026-11-15</td></tr>
    <tr><td>王五</td><td>137****0003</td><td>2026-12-01</td></tr>
  </tbody></table>
  {pager(p)}
"""),
    dict(slug="products", kind="sidebar", title="商品列表", nav=True, skeleton="""layout: products
  区块: 侧边栏 = products-nav-dashboard
  区块: 筛选栏 = products-filter-cat
  区块: 卡片网格 = products-grid
  区块: 分页 = products-pager-next
  侧边栏 在 筛选栏 左边
  筛选栏 在 卡片网格 上方
  卡片网格 在 分页 上方
""", body=lambda p: f"""
  <div class="filterbar">
    <select data-testid="{p}-filter-cat"><option>全部分类</option><option>数码</option></select>
    <input data-testid="{p}-filter-input" placeholder="搜商品名">
    <button class="primary" data-testid="{p}-filter-btn">筛选</button>
  </div>
  <div class="cards" data-testid="{p}-grid">
    <div class="card">机械键盘 K870 · ¥399</div>
    <div class="card">无线鼠标 M3 · ¥129</div>
    <div class="card">显示器 27寸 · ¥1,299</div>
    <div class="card">USB-C 扩展坞 · ¥249</div>
    <div class="card">升降桌 · ¥1,899</div>
    <div class="card">人体工学椅 · ¥999</div>
  </div>
  {pager(p)}
"""),
    dict(slug="reports", kind="topnav", title="报表中心", nav=True, skeleton="""layout: reports
  区块: 顶栏 = reports-nav-dashboard
  区块: 筛选栏 = reports-filter-range
  区块: 表格 = reports-table
  区块: 分页 = reports-pager-next
  顶栏 在 筛选栏 上方
  筛选栏 在 表格 上方
  表格 在 分页 上方
""", body=lambda p: f"""
  <div class="filterbar">
    <select data-testid="{p}-filter-range"><option>近 7 天</option><option>近 30 天</option></select>
    <button class="primary" data-testid="{p}-filter-btn">生成</button>
  </div>
  <table data-testid="{p}-table"><thead><tr><th>日期</th><th>订单量</th><th>GMV</th></tr></thead>
  <tbody>
    <tr><td>2026-12-08</td><td>128</td><td>¥86,400</td></tr>
    <tr><td>2026-12-07</td><td>117</td><td>¥79,120</td></tr>
    <tr><td>2026-12-06</td><td>102</td><td>¥68,880</td></tr>
  </tbody></table>
  {pager(p)}
"""),
    dict(slug="settings", kind="sidebar", title="系统设置", nav=True, skeleton="""layout: settings
  区块: 侧边栏 = settings-nav-dashboard
  区块: 邮件表单 = settings-smtp-host
  区块: 保存按钮 = settings-save
  侧边栏 在 邮件表单 左边
  邮件表单 在 保存按钮 上方
""", body=lambda p: f"""
  <form class="group">
    <div class="fieldline"><label>SMTP 主机</label><input data-testid="{p}-smtp-host" placeholder="smtp.example.com"></div>
    <div class="fieldline"><label>端口</label><input data-testid="{p}-smtp-port" placeholder="465"></div>
    <div class="fieldline"><label>发件人</label><input data-testid="{p}-smtp-sender" placeholder="no-reply@example.com"></div>
  </form>
  <button class="primary" data-testid="{p}-save">保存设置</button>
"""),
    dict(slug="profile", kind="sidebar", title="个人资料", nav=True, skeleton="""layout: profile
  区块: 侧边栏 = profile-nav-dashboard
  区块: 头像区 = profile-avatar
  区块: 资料表单 = profile-name
  区块: 保存按钮 = profile-save
  侧边栏 在 头像区 左边
  头像区 在 资料表单 上方
  资料表单 在 保存按钮 上方
""", body=lambda p: f"""
  <div class="cards" style="grid-template-columns: 1fr;"><div class="card" data-testid="{p}-avatar">头像占位 · sunwenzhe</div></div>
  <form class="group">
    <div class="fieldline"><label>昵称</label><input data-testid="{p}-name"></div>
    <div class="fieldline"><label>邮箱</label><input data-testid="{p}-email"></div>
  </form>
  <button class="primary" data-testid="{p}-save">保存资料</button>
"""),
    dict(slug="login", kind="center", title="登录", nav=False, skeleton="""layout: login
  区块: 用户名 = login-user
  区块: 密码 = login-pass
  区块: 提交 = login-submit
  用户名 在 密码 上方
  密码 在 提交 上方
""", body=lambda p: f"""
  <div class="card">
    <div class="fieldline"><label>用户名</label><input data-testid="{p}-user"></div>
    <div class="fieldline"><label>密码</label><input data-testid="{p}-pass" type="password"></div>
    <button class="primary" data-testid="{p}-submit">登录</button>
  </div>
"""),
    dict(slug="order-detail", kind="topnav", title="订单详情", nav=True, skeleton="""layout: order-detail
  区块: 顶栏 = order-detail-back
  区块: 状态栏 = order-detail-status
  区块: 时间线 = order-detail-timeline
  顶栏 在 状态栏 上方
  状态栏 在 时间线 上方
""", body=lambda p: f"""
  <div class="fieldline" data-testid="{p}-status">订单 SO-2026-1001 · <b>已支付</b> · ¥299.00</div>
  <div class="two-col">
    <div class="col"><h3>订单信息</h3>
      <div class="fieldline">收货人：张三</div>
      <div class="fieldline">地址：杭州市西湖区 **路 **号</div>
    </div>
    <div class="col"><h3>流转时间线</h3>
      <ul class="timeline" data-testid="{p}-timeline">
        <li>2026-12-08 10:00 创建</li>
        <li>2026-12-08 10:05 支付成功</li>
        <li>2026-12-08 14:20 发货</li>
      </ul>
    </div>
  </div>
"""),
    dict(slug="user-detail", kind="topnav", title="用户详情", nav=True, skeleton="""layout: user-detail
  区块: 顶栏 = user-detail-back
  区块: 角色栏 = user-detail-role
  区块: 权限表 = user-detail-perm-table
  顶栏 在 角色栏 上方
  角色栏 在 权限表 上方
""", body=lambda p: f"""
  <div class="fieldline" data-testid="{p}-role">张三 · <b>运营</b> · 138****0001</div>
  <table data-testid="{p}-perm-table"><thead><tr><th>权限</th><th>状态</th></tr></thead>
  <tbody><tr><td>订单导出</td><td>已开启</td></tr><tr><td>用户管理</td><td>已关闭</td></tr></tbody></table>
"""),
]

def nav_html(current: str, prefix: str) -> str:
    items = [("dashboard", "仪表盘"), ("orders", "订单"), ("users", "用户"),
             ("products", "商品"), ("reports", "报表"), ("settings", "设置"), ("profile", "资料")]
    links = []
    for slug, label in items:
        if slug == current:
            continue
        links.append(f'<a href="{slug}.html" data-testid="{prefix}-nav-{slug}">{label}</a>')
    sep = ' · '
    return sep.join(links)


def render(page: dict) -> str:
    slug, kind, title = page["slug"], page["kind"], page["title"]
    body = page["body"](slug)
    nav = nav_html(slug, slug) + f' · <a href="#" data-testid="{slug}-nav-logout">退出</a>' if page["nav"] else ""
    if kind == "sidebar":
        return f"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="app.css"></head>
<body><div class="sidebar-layout">
<aside><b>靶场后台</b><br>{nav}</aside>
<main><h2>{title}</h2>{body}</main>
</div></body></html>
"""
    if kind == "topnav":
        back = (f'<a href="orders.html" data-testid="{slug}-back">← 返回</a> · '
                if slug.endswith("-detail") else "")
        return f"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="app.css"></head>
<body><div class="topnav-layout">
<header><b>靶场后台</b> {back}{nav}</header>
<main><h2>{title}</h2>{body}</main>
</div></body></html>
"""
    return f"""<!doctype html>
<html lang="zh"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="app.css"></head>
<body><div class="center-card">{body}</div></body></html>
"""


def skeleton_md(page: dict) -> str:
    return f"""# {page['slug']} 页骨架声明（构造协议生成，scripts/gen_demo_pages.py）

> 词表封闭：`区块:` 绑定 + `A 在 B 上方/下方/左边/右边/内`；消费方 scripts/layout_probe.py。
> 绑定 = 区块内已有合法锚点（元素级）；理想容器锚点缺失记入下表，不硬补。

```
{page['skeleton'].strip()}
```

## 锚点缺口台账

| 区块 | 理想锚 | 现状 |
|---|---|---|
| 侧边栏/顶栏/筛选栏/分页等区块容器 | 容器级 testid | 无（容器非必要元素，纪律不埋）；骨架改绑区块内代表锚点 |
"""


def main() -> None:
    SITE.mkdir(exist_ok=True)
    (SITE / "app.css").write_text(CSS, encoding="utf-8")
    for page in PAGES:
        (SITE / f"{page['slug']}.html").write_text(render(page), encoding="utf-8")
        (LAYOUT / f"{page['slug']}.md").write_text(skeleton_md(page), encoding="utf-8")
    print(f"generated {len(PAGES)} pages + {len(PAGES)} skeletons + app.css")


if __name__ == "__main__":
    main()
