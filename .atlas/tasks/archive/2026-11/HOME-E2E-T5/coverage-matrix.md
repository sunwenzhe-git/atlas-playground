# 需求条目覆盖矩阵 — 落实 E2E 用例补齐：home 分片补 4 条用例（页脚/导航/表单/暗色，过 §12 设计期审查）+ 生成 spec + 审查刷新（product/e2e/reviews/2026-11-21-e2e-home），解锁生成物最新门。

> 每格只能是「覆盖（位置）」或「不涉及（理由）」，两者都给不出写 `UNRESOLVED`；留空格或存在 UNRESOLVED ⇒ `atlas workflow verify` WARN（纪律面起步，升格 FAIL 另案）。
> 行 = `requirement-items.md` 的条目 ID；实现列以**当前代码**取证，文档说覆盖而代码没有按未覆盖处理。

| ID | PRD | 设计文档 | 实现 | E2E |
|---|---|---|---|---|
