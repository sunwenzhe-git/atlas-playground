# products 页骨架声明（构造协议生成，scripts/gen_demo_pages.py）

> 词表封闭：`区块:` 绑定 + `A 在 B 上方/下方/左边/右边/内`；消费方 scripts/layout_probe.py。
> 绑定 = 区块内已有合法锚点（元素级）；理想容器锚点缺失记入下表，不硬补。

```
layout: products
  区块: 侧边栏 = products-nav-dashboard
  区块: 筛选栏 = products-filter-cat
  区块: 卡片网格 = products-grid
  区块: 分页 = products-pager-next
  侧边栏 在 筛选栏 左边
  筛选栏 在 卡片网格 上方
  卡片网格 在 分页 上方
```

## 锚点缺口台账

| 区块 | 理想锚 | 现状 |
|---|---|---|
| 侧边栏/顶栏/筛选栏/分页等区块容器 | 容器级 testid | 无（容器非必要元素，纪律不埋）；骨架改绑区块内代表锚点 |
