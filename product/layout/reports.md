# reports 页骨架声明（构造协议生成，scripts/gen_demo_pages.py）

> 词表封闭：`区块:` 绑定 + `A 在 B 上方/下方/左边/右边/内`；消费方 scripts/layout_probe.py。
> 绑定 = 区块内已有合法锚点（元素级）；理想容器锚点缺失记入下表，不硬补。

```
layout: reports
  区块: 顶栏 = reports-nav-dashboard
  区块: 筛选栏 = reports-filter-range
  区块: 表格 = reports-table
  区块: 分页 = reports-pager-next
  顶栏 在 筛选栏 上方
  筛选栏 在 表格 上方
  表格 在 分页 上方
```

## 锚点缺口台账

| 区块 | 理想锚 | 现状 |
|---|---|---|
| 侧边栏/顶栏/筛选栏/分页等区块容器 | 容器级 testid | 无（容器非必要元素，纪律不埋）；骨架改绑区块内代表锚点 |
