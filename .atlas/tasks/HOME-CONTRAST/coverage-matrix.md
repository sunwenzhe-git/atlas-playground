# 需求条目覆盖矩阵 — 四臂实验 fixture（GDR P1 §6.3）：结构性占位任务，不做业务实现

> 每格只能是「覆盖（位置）」或「不涉及（理由）」，两者都给不出写 `UNRESOLVED`；留空格或存在 UNRESOLVED ⇒ `atlas workflow verify` WARN（纪律面起步，升格 FAIL 另案）。
> 行 = `requirement-items.md` 的条目 ID；实现列以**当前代码**取证，文档说覆盖而代码没有按未覆盖处理。

| ID | PRD | 设计文档 | 实现 | E2E |
|---|---|---|---|---|
