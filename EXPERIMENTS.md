# 实验台账（自进化 campaign · 任务级 token/耗时样本）

> 口径：token = 宿主侧硬数优先（子代理 usage 由宿主回执）；本体增量无逐 turn
> 面记「会话汇总」。时间 = 墙钟步进。门禁/流程命令 = 本地 CLI，0 模型 token。

## R1 · T1 页脚版本行（2026-11-21，HOME-FOOTER，XS）

| 步骤 | 墙钟 | token | 备注 |
|---|---|---|---|
| PRD 表格伺候（FN/R/AC/变更记录四处） | 13s | 本体增量（小） | 真相源先行 |
| plan（任务卡生成） | 5s | 0（本地 CLI） | |
| dispatch（派工单） | 4s | 0（本地 CLI） | |
| 实现 + 暂存（1 行 footer） | 8s | 本体增量（极小） | |
| verify round1（派工包生成） | ~50s | 0（本地 CLI） | 无 impl_review.cli ⇒ 会话执行器 |
| **审查子代理（fresh-context）** | **126s** | **203,919（硬数）** | 读指针×5 + 三问 + 写 cli.json |
| verify 复跑 + finish（含归档） | ~13s | 0（本地 CLI） | E2E 前置显式 SKIP |
| 修复轮（2 low：PRD 版本同步/AC 口径） | ~30s | 本体增量（小） | |
| **合计** | **~4 分钟** | **硬数 204k + 本体小额** | |

**观察 W1（进观察名单，非结论）**：XS 任务的 fresh-context 独立审查 = 204k
tokens，与实现成本（1 行 footer）比例悬殊——审查派的上下文重建是治理侧最贵的
token 项。候选形态不是删审查（四护栏），是**审查分级**（XS 任务轻审查面）。
处置仍按四护栏：双证据 + ≥2 代持续 + 维护者拍板。

## R2 · T2 顶部导航（2026-11-21，HOME-NAV，S）

| 步骤 | 墙钟 | token | 备注 |
|---|---|---|---|
| PRD 伺候 + 口径预同步（吸取 T1 low，版本/递延提前做对） | 9s | 本体小额 | |
| plan + dispatch | ~8s | 0（本地 CLI） | |
| 实现 + 暂存（nav+3 段落+页脚 bump） | 9s | 本体小额 | |
| **审查子代理（fresh-context）** | **135s** | **436,766（硬数）** | 21 次工具 vs T1 的 15 次 |
| verify 复跑 + finish + 归档 | ~14s | 0（本地 CLI） | E2E 前置显式 SKIP |
| 修复轮（1 low：变更行递延登记） | ~20s | 本体小额 | |
| **合计** | **~3.5 分钟** | **硬数 437k + 本体小额** | |

**W1 修正（两轮并排）**：审查成本 **204k → 437k（×2.1）**，同尺寸任务同指针集
——不是固定开销，是**无约束探索的可变开销**（工具调用 15→21 次，探索预算无上界）。
⇒ 观察名单 W1 的候选形态收窄为两条：① 审查分级（XS 任务轻审查面）；② **审查
探索预算约束**（fresh-context 审查器的工具/读文件预算上界）。处置照旧四护栏。

## R3 · T3 反馈表单（2026-11-21，HOME-FEEDBACK，M）——治理回路成本全曲线

**审查成本曲线（4 轮子代理，硬数）**：

| 轮 | token | 工具数 | 触发原因 |
|---|---|---|---|
| r1 | 187,306 | 14 | 常规审查（报 1 high 版本字面量 + 1 low 全局 PRD 欠账——**真缺陷，审查挣到饭钱**） |
| r2 | 682,707 | 19 | high 修复后复审——**撞上实现侧流程脏错误**（先提交后软重置+同 cli 覆写），做了 10 分钟证据链法证 |
| r5 | 355,516 | 16 | 终审（预算约束提示词：只审 2 文件禁读历史轮）——PASS |
| 合计 | **1,225,589** | | 一个 M 任务的三轮审查 |

**三点结论（观察，非判据）**：
1. **W1 强化**：审查成本与 diff 规模零相关（19 行 diff 的 r1=187k < 8 行的 r2=437k）；与**流程脏度强相关**（干净轮 187-204k，脏轮 683k）；**预算约束提示词有效**（683k→356k，-48%）。
2. **流程脏错误的代价倍数**：一次「先提交后重置」操作错误 → 4 轮收敛上限触发（ROUND_CAP=4）+ 升级复议登记 + resolves 申报（词表闭集 fixed/false_positive/intentional/ignored，造词即拒）+ 全程多烧 ~1M tokens。门每一步都拦得对，代价全部来自操作者。
3. **W2 候选（机制面）**：① review 产物目录进暂存面会自我打破 scope 锚（每轮改写 cli.json/review.json 都动暂存内容）——设计上业务 diff 才该 staged；② finish 的「暂存面==实审面」不变式零提示，错误出路指引（「请重新运行 verify」）指向了错解，撞三次才反推出「unstage 审查产物 + 只留实审集」。两条都是**机制提示面改进**候选，不是门逻辑错误。

**T3 收口路径实录**：r1 WARN → 修复 → （流程错误）→ r2 复审 PASS+1 medium/1 low →
ROUND_CAP=4 拦停 → 升级复议登记 → r5 终审 PASS → scope 锚对齐（暂存面==实审面）
→ finish 3/3。

## R4 · T4 暗色模式切换（2026-11-21，HOME-THEME，M）——W3 结构性缺陷源坐实

**审查成本曲线（3 轮子代理，硬数，全部预算约束提示词）**：

| 轮 | token | 工具数 | 内容 |
|---|---|---|---|
| r1 | 156,482 | 12 | 1 medium：R-003/AC-003 版本字面量残留 0.1.3 |
| r2 | 156,500 | 12 | 同一 medium 仍在——**我的修复是静默 no-op**（replace 模式「version」vs 实文「版本」，打印成功未断言） |
| r3 | 254,222 | 15 | PASS，0 问题（行级定位 + grep 断言修复后） |
| 合计 | **567,204** | | |

**两条新读数**：
1. **W1 新证据——预算约束下成本趋稳**：r1/r2 同提示词同任务 = 156,482 vs 156,500（**差 0.01%**），无约束时代同型任务是 187k-683k 摆动。约束不仅降本，还把方差压没了。
2. **W3 坐实（结构性缺陷源）**：版本字面量五处同步（frontmatter/HOME-R-003/HOME-R-006/AC-HOME-003/footer）在 T3、T4 连续两次任务中失败共 **4 次**（T3 high、T4 r1、T4 r2 修复无效、T3 r5 前的口径漂移），**全部被审查抓、零次被门抓**——validate_prd 不查跨文档字面量一致性。机械解法两个候选（进观察名单待拍板）：①路由形小门（footer 字面量 ⇔ PRD frontmatter 一致性）；②单源化（页脚版本由 PRD frontmatter 派生生成）。这正是自进化判据的标本：**机制在稳定地生成重复审查劳动（每次版本 bump 约 150-400k tokens 的复审）**，而修复它只需要一个确定性小门或单源化。

T4 收口：3 轮复审、4/4 任务归档。前置阶段 10 秒（教训全前置）。

## R5 · T5 E2E 补齐（进行中，2026-11-21）——设计期审查三轮 2.2M tokens + 一个 Atlas 级缺陷候选

**§12 设计期审查成本曲线**：r1 590k（FAIL，抓 4 真违例）→ r2 736k（PASS 但
MANIFEST 形态自由发挥被门拒）→ r3 880k（PASS，54 判定）。三轮合计 **2.2M tokens**
——一个 6 用例分片的全维度设计审查。

**r1 抓住的真缺陷（设计期门挣到饭钱的实锤）**：E2E-HOME-004 整条不可证伪
（段落初始即可见，点击与断言正交，链接全删仍绿）；E2E-HOME-003 欠覆盖；
E2E-HOME-006 锚位错位（goto 占 step 1）。修复转结构类用例 + 锚位重排 +
html 根去初始属性（缺席态保基线安全）。

**流程教训**：①先 dry-run 生成再派审查（`#` 转义错误只有生成才炸，review 前一次
dry-run 免费）；②审查产物形态给模板钉死（r2 自由发挥 inputs[] 被门拒）；③指纹
纪律对零语义修正也整轮重审（3 个引号字符 → 880k 重审）——E2E 设计环无轻量
delta 通道，W1 家族+1。

**未竟（finish 被三族新 FAIL 拦停）**：
1. **validate_task_card 拦 T1/T2/T3 归档卡**——根因 = **Atlas 级集成缺陷候选**：
   `atlas workflow plan` 生成域级 AC 验收行（D204 基准同款），而
   validate_task_card 的 AC_TOKEN_RE 只认 `AC-(SOLUTION|CONTRACT)-\d{3}`；
   装配与源包零漂移，1894 测试全绿没抓到（无测试让 plan 产物过 task card 门）。
   修复方向需设计拍板（plan 改发方案层 token / validator 收域级 AC / 非方案项目
   直通形态）。
2. validate_testids 分页双向集合：html-root「抽取源无」（spec 生成面未含）+
   5 个实现 testid 无用例引用（home-nav/home-feedback-form/home-sec-*）。
3. validate_review_report 形态：手搓 review.json 缺「分级闭集 + 回退环」字段。

**已达成**：4 条新用例过 §12 三轮、home.spec.ts 生成、独立审查门 ok、
`生成物最新` 预期态 WARN 清零。

## R5 · 终章（2026-11-21）——T5 收口，5/5，全绿 0 FAIL

**收口链实录**：§12 四轮（590k/736k/880k/677k = 2.88M）→ 观测点迁页脚镜像
（html-root 页前缀不属页的归属问题一并解决）→ spec 生成 → impl 终审 PASS
（277k）→ finish 5/5 → 三族门清零（task-card 靠 D208 + 四卡义务；testids 靠
html-root 退役 + 5 冗余 id 移除；report 形态靠 level/rollback 规范化）→
**fast 21 行 = 13 ok / 4 SKIP / 3 N/A / 1 WARN（软提示）/ 0 FAIL**。

**本轮新增教训（操作者税，如实记账）**：
1. 无断言的 replace 静默失败（R-003 版本字面量修复打印成功实未匹配）——
   字符串替换必须 grep 断言；
2. verdict 词域必须先 dump 再写映射（r4 的 pass/suspicious vs 我假设的「有效」）;
3. 修正脚本本身也要断言（我第二版修正脚本把 status 写成 FAIL 残留）。

**首代 campaign 总账（T1-T5）**：任务 5/5 收口；审查子代理 8 轮合计
**约 3.4M tokens**（impl 1.61M + §12 2.88M 中可归因复核…明细见各 R 节）；
发现并落刀 Atlas 级缺陷 1 个（D208，plan⊗task-card 词表冲突）；观察名单
W1（审查分级+预算约束，方差实证 0.01%）/ W2（机制提示面 ×2）/ W3（版本
字面量结构性缺陷源，4 次失败全审查抓零门抓）。

## 拍板回执（2026-11-21，维护者「都按你推荐的来」）

- **W2-① 暂存面豁免：不开例外**。理由：错误信息三分类修复后，痛点已从「懵三次」
  降级为「多敲一条 unstage 命令」；为低风险便利削弱反替换不变式的绝对性不值。
  重开条件：新指引落地后仍有操作者反复撞墙。
- **W1 审查分级：先不分级，攒证据**。理由：预算约束已把成本稳住（方差 0.01%）；
  W3 类跨文档缺陷 4 次全部由全强度审查抓到，轻审查省的钱可能不够赔漏的。
  重开条件：层 3 积累出「小任务从未漏缺陷」的证据 + complexity 字段落 plan 产物。

**观察名单至此全部有主**：W1 = 预算约束已落（源仓 af2ed24）+ 分级缓议；
W2-② 已修、W2-① 不开例外；W3-① 小门已落、W3-② 不做（sync-footer 替身在岗）。

## R6 · T6 文本面打开率实测（2026-12-04，HOME-CLEAR，S，行为等价重构）

**目的**：为 `RFC-20261204-01`（智能体文本面审计）采第一批「真实任务里装配面文本
被打开」的读数。工具：`atlas/scripts/text_surface_usage.py --inventory`（只读）。

**基线（任务前）**：`atlas_check --fast` 0 FAIL；WARN 均为预期态：
`validate_structure`（适配器缺口）/ `validate_e2e_index`（E2E-HOME-005 持久化写提示）/
`生成物最新` 1 产物 / `装配版本`（源包领先装配：改 26 / 增 3 / 删 0）。

**任务**：把 `site/index.html` 两段内联脚本抽到 `site/app.js`（反馈提交确认、主题切换），
行为与 `data-testid` 契约不变；不新增 AC，任务卡写 `atlas-acceptance: none`。

**过程**：`workflow plan` → `dispatch` → 实现 → fast 绿 → `verify`（机制篇 not-involved
申报 + fresh-context 子代理审查 → review PASS）→ `refresh_structure --advance-baseline`
→ `finish` 归档 `.atlas/tasks/archive/2026-12/HOME-CLEAR`。收口后 fast 复绿。

**装配面盘点**：42 份 / 798,260 B（`.atlas/` 31 份 + skills 10 份 + `AGENTS.md`）。任务期间实际被 **Read** 的只有 2 份：

| 文件 | 字节 | 打开方式 |
|---|---|---|
| `AGENTS.md` | 2,059 | 主代理全文读（开工前） |
| `.atlas/shared/independent-review.md` | 44,571 | 审查子代理按派工单只读 §10.3–§10.5 片段 |

**零打开的重点文本**（任务全程 0 次 Read）：

| 文件 | 字节 |
|---|---|
| `.atlas/rings/e2e/reference.md` | 184,086 |
| `.atlas/shared/gates.md` | 167,898 |
| `.atlas/rings/prd/reference.md` | 68,148 |
| `.atlas/apply/reference.md` | 39,553 |
| `.atlas/shared/stack-profile.md` | 33,957 |
| `.atlas/shared/single-source.md` | 25,783 |
| `.atlas/shared/closeout.md` | 22,251 |
| `.atlas/shared/global-rules.md` | 17,337 |
| 9 份 `atlas-*` skill 全文（另 frontend-design 36,540 亦零打开） | 43,753 合计 |

**被注入而非打开**：`dispatch.md` 自动内联 `.atlas/spec/structure/domains/home.md` 与
`.atlas/spec/conventions/testid.md`（项目生成面，不计入包装配面 42 份）。

**读数解释（重要）**：

1. **门禁错误信息面自足**：本轮四次拦停（task_card 4 条 FAIL、机制篇未申报、
   structure baseline 落后、暂存面≠实审面）全部按错误信息直接改正，未读
   `gates.md` / `closeout.md`。门自己携带了修复所需的最小契约。
2. **independent-review 的读取是强制的**，不是有机需求——派工单第 12 行直接点名
   §10.4，换任何执行器都会读。
3. **E2E 面被任务设计规避**：新增用例会触发 §12 设计审查（历史上 2.2M tokens），
   本轮选重构即无需读 184KB 的 e2e reference。该文本的消费者是「改 E2E」这一动作，
   不是「做任务」这一动作。
4. **样本边界**：n=1、同一操作者、无新增 AC、无 E2E 变更。零打开 ≠ 无用
   （保险型文本按四护栏豁免）；也不能据此断言 42 份里其余 40 份该删。

**对 P2 的决策输入**：证伪条件（`gates.md` 与 `independent-review.md` 读取率均 ≥80%
则不立项）未触发，但 n=1 不足以立案。**P2 暂不立项**，先攒 n≥3 同类真实任务；
P3（值级对账器）继续默认不立项——本轮 `enforceable` 面仍只有 1 份
（`templates/e2e/case-shard.md`）。

**维护记账（下次 campaign 前）**：装配 fd09c37 落后源包 cbb9f3d（改 26 / 增 3），
本轮为保持读数一致未跑 `install.sh --update`；下代开始前先对齐再采集。

