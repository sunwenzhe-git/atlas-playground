# 实现方案 — HOME-CLEAR

（任务卡声明 `atlas-acceptance: none`：行为等价重构，无 AC 投影。）

## 方案说明

- 实现：`site/index.html` 删除两段内联 `<script>`，改为 `<script src="app.js"></script>`；新增 `site/app.js` 承载既有监听器（反馈提交显示确认文案、主题按钮切换 `html.dark` 并镜像到页脚 `data-theme`）。
- 等价性：脚本逻辑逐行搬迁，不改选择器、不改 `data-testid`、不改 DOM。
- 验收：`atlas check --fast` 与既有 E2E 用例语义一致；`home.spec.ts` 无需重生成。
