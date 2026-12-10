# profile 页骨架声明（构造协议生成，scripts/gen_demo_pages.py）

> 词表封闭：`区块:` 绑定 + `A 在 B 上方/下方/左边/右边/内`；消费方 scripts/layout_probe.py。
> 绑定 = 区块内已有合法锚点（元素级）；理想容器锚点缺失记入下表，不硬补。

```
layout: profile
  区块: 侧边栏 = profile-nav-dashboard
  区块: 头像区 = profile-avatar
  区块: 资料表单 = profile-name
  区块: 保存按钮 = profile-save
  侧边栏 在 头像区 左边
  头像区 在 资料表单 上方
  资料表单 在 保存按钮 上方
```

## 锚点缺口台账

| 区块 | 理想锚 | 现状 |
|---|---|---|
| 侧边栏/顶栏/筛选栏/分页等区块容器 | 容器级 testid | 无（容器非必要元素，纪律不埋）；骨架改绑区块内代表锚点 |
