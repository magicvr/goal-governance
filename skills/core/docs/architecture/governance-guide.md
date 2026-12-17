---
title: 目标治理完整操作指南
status: active
created: 2026-07-18
updated: 2026-12-18
parent: null
version: 1.3.0
---

# 目标治理完整操作指南

> 本指南是按需读取的完整操作规则，不放在宿主自动加载的 AGENTS/CLAUDE 文件中。根规则的最小入口由 [governance-entry 模板](../templates/governance-entry.md) 提供。仅在治理命令、自然语言治理请求或治理记录修改时加载；普通业务任务不要求加载。
>
> 先校验 `.goal-governance.json` 的治理根（无配置才默认 docs），再完整读取本指南、同根 `architecture/principles.md`、`architecture/workspace-protocol.md` 与 `vision/alignment.md`，之后才扫描 Charter/VP/工作区/Goal。配置非法或指南/必备权威缺失时停止受影响治理操作并补装，不回退镜像。P-001～P-006 全文以 principles 为准。

面向在本仓库工作的 AI 助手（及人类协作者）。**以下规则必须遵守。**

## 1. 文档真相来源

| 内容 | 路径 | 要求 |
|------|------|------|
| 目标与过程记录 | `{governance_root}/workspaces/workspace-<NNN>-<slug>/` | 当前工作区内的唯一长期存储 |
| 目标树与状态 | `<workspace-root>/goal-tree.md` | **必读、必更新** |
| 核心方法论（architecture） | `{governance_root}/architecture/` | **与 Skills 同级必备**（install 默认安装）；含 principles、workspace-protocol 等 |
| 治理原则全文 | `{governance_root}/architecture/principles.md` | **必备**；P-001～**P-006** 权威长文；本指南 §6/6b/6d/6e 为操作摘要 |
| 仓库愿景体系 | `{governance_root}/vision/` | **完整安装必备**；**单愿景** Charter→VP→工作区；**不是** goal-tree / progress 权威 |
| 文档使用规范 | `{governance_root}/README.md` | **必备**（install 默认精简入口） |
| 核心模板 | `{governance_root}/templates/`（或 `{governance_root}/templates`） | **必备**；创建五件套与 workspace 上下文 |
| 工作区与共享资料协议 | `<workspace-root>/workspace.md`、`{governance_root}/architecture/workspace-protocol.md` | workspace.md 存在时必读；protocol **必备**；目标状态仍以该工作区根为准 |

冲突时以已验证的工作区 canonical root 与本文件为准。

## 2. 目标存储与编号

1. **工作区内扁平存储**：所有目标文件夹平铺在 `{governance_root}/workspaces/workspace-<NNN>-<slug>/` 根，**禁止**用子文件夹表达父子关系。
2. **Root**：每个工作区的 `GOAL-001` 固定为总目标，其 `parent` 必须为 `null`；禁止改号。
3. **编号**：先读当前工作区 `goal-tree.md`（或扫描其 canonical root），新编号 = 当前最大编号 + 1，三位数字（如 `004`）。编号在工作区内**单调不复用**（含 `cancelled`）；历史空洞可保留；**禁止**把已取消编号赋予新含义。跨工作区 id **可重复**；**禁止**把工作区编号嵌进 goal id。跨区引用见 `{governance_root}/architecture/workspace-protocol.md` §2.6：文档默认 **Q2** 路径，对话默认 **Q3** 标签；裸 `GOAL-*` 仅限已绑定当前工作区。
4. **文件夹名**：`GOAL-NNN-short-slug`（`NNN` 三位；slug 小写英文、短横线）。
5. **`id` = 文件夹名**：`00-meta.md` 的 `id` 必须与文件夹名完全一致（如 `GOAL-004-foo-bar`）。
6. **层级唯一来源**：仅通过各目标 `00-meta.md` 的 `parent` 字段维护。
   - 值为**父目标完整 id**（含 slug，例：`GOAL-001-your-root-slug`），Root 为 `null`。
   - Root 的 slug **由项目自定**（不要照搬其他仓库的 `main-vision` 等示例名）。
   - **禁止**用目录嵌套、文件名或正文标题充当层级真相。

## 3. 目标五件套（创建时一次建齐）

```text
{governance_root}/workspaces/workspace-001-example/GOAL-NNN-short-slug/
├── 00-meta.md
├── 01-decision.md
├── 02-execution.md
├── 03-audit.md
├── 01-decision/       # D-NNN-<slug>.md，平铺
├── 02-execution/      # E-NNN-<slug>.md，平铺
├── 03-audit/          # A-NNN-<slug>.md，平铺
└── attachments/          # 可为空，目录必须存在
```

- 不得省略任一文件或目录。
- 新目标从第一条记录起使用上述 ledger 目录；三个 `.md` 文件保留 frontmatter 与索引。legacy inline 继续可读；达到 32 KiB / 800 行 / 12 条任一阈值后，下一次追加必须改走目录。
- 若项目提供独立核心模板层，优先从 `{governance_root}/templates/goal-folder/` 复制；否则从 `<SKILLS_PKG>/core/docs/templates/goal-folder/` 复制（常见：`<SKILLS_PKG>/core/docs/templates/goal-folder/`；包目录名可能不是 `skills`）。

## 4. Frontmatter 最低要求

每个 Markdown 至少包含：

| 字段 | 说明 |
|------|------|
| `status` | 见下表 |
| `created` | `YYYY-MM-DD` |
| `updated` | 修改内容时更新为当日 |
| `parent` | 目标：父目标完整 id 或 `null`；非目标文件可用 `null` |
| `version` | 文档版本号 |

`00-meta.md` **必须**另含：`id`、`title`；可选含派生展示字段 `progress`。`progress` 只能由目标内显式路线图/计划检查点确定性计算，不是状态、门禁或审计事实。

### status 取值

| 值 | 含义 |
|----|------|
| `draft` | 草稿，未正式启动 |
| `active` | 进行中 |
| `blocked` | 阻塞 |
| `done` | 已完成 |
| `cancelled` | 已取消 |

<a id="issue-refs"></a>

## 4a. 仓内议题与按需引用（可选）

议题用来单独保存值得重访的问题和背景。普通议题写作按项目权限和文档规则进行，无须为此开工作区、立目标或更新目标树。修改目标元数据、作正式决定或使用受限资料时，仍须按相应治理规则办理。未使用议题的项目无须初始化、迁移或补录。

**存储。** 首次保存时创建 `{governance_root}/issues/YYYY-MM/<slug>/issue.md`。按创建月份平铺，同月用不同短名区分。路径是仓内定位依据，不分配全局编号。更题、跨月或目标结项保留原路径，旧址不转给另一题。确需迁移时修正受影响的已知引用。入口沿用 §4 的五个通用字段，`status` 只描述文档，`parent: null` 不建立目标关系。用一级标题和正文交代问题及背景。其他文件按需放在同目录。

议题独立于工作区与目标生命周期。项目可自定扩展字段、材料组织、讨论分工、业务状态和收束方式。维护文档时保留未知字段与项目内容，不把它们解释为治理状态或门禁。议题不要求五件套、路线图、进度、审计或开闭同步。

**引用。** 目标 `00-meta.md` 和议题 `issue.md` 的 frontmatter 都可以写 `issue_refs`，由起点单向指向同仓议题。多处可指向同一题，无需回填、集中索引或同步转引。外部网址、具体段落及版本放在正文。路径难以说明阅读理由时，可在正文用一句话提示用途。

- 只写一行文本，用英文逗号分隔，去掉各项两侧空格，同一路径只写一次。无引用就省略键。空值、空项、尾逗号、数组（含 `[]`）和多行列表无效。
- 每项完整匹配下式。年为四位数字（0001～9999），月为 01～12，短名由小写英文字母或数字组成，词间用单个短横线。只使用正斜线，排除根名前缀、绝对路径、父目录跳转、网址和片段。

```text
issues/(?!0000)[0-9]{4}-(?:0[1-9]|1[0-2])/[a-z0-9]+(?:-[a-z0-9]+)*/issue[.]md
```

**按需读取。** 先校验治理根和访问权限。在解析后的治理根下按原路径定位。读写前核对真实路径，`issues/` 本身不得重定向到其他目录，后续路径经符号链接等解析后也必须留在该根的 `issues/` 内。不能确认指向指定议题入口时拒绝读取。根非法时遵守原有停止规则。格式非法、越界或不能确认边界时拒绝相应访问并说明原因，不猜测替代项。普通断链、无权或版本缺失时说明哪部分无法确认。

根据当前问题选择引用，答案已足够就停下。避免自引，遇到已读项或环路不重复读取。不要求递归加载、主动发现、监听更新、反向枚举或全局盘点。

`issue_refs` 只提供导航，区别于工作区必填的 `plan_refs`。缺少或无法使用议题引用本身不阻断目标。引用不产生权限、执行依赖、正式决定或证据效力。若实际依赖触及 P-003、P-005 等门禁，按原规则处理。涉及跨区目标、隔离或共享资料，仍遵守[工作区协议](workspace-protocol.md)的限定引用、匹配、固定版本与哈希、用户确认要求。历史原话核相应版本，现行决定回查正式记录。

**示例。** 以下仅列各文件的引用行，保留原有文档头。

| 起点 | 元数据 | 正文提示 |
|---|---|---|
| 目标 `00-meta.md` | `issue_refs: issues/2026-12/draft-handoff/issue.md` | 交稿安排见交稿议题。 |
| 甲 `issues/2026-12/draft-handoff/issue.md` | `issue_refs: issues/2026-11/reading-evidence/issue.md` | 各自在约定的本人目录交稿。要判断是否读过，再查阅读证据。 |
| 乙 `issues/2026-11/reading-evidence/issue.md` | 省略 | 文件出现只能说明稿件可取。要确认接手者读过哪部分，需核对相应回应。 |

问交稿位置读到甲即可。问提交能否证明已读再从甲读乙。问能否写入则核当前授权。若目标自身同时用到两题，可写 `issue_refs: issues/2026-12/draft-handoff/issue.md, issues/2026-11/reading-evidence/issue.md`。

## 5. 内容写作要求

| 文件 | 写什么 | 禁止 |
|------|--------|------|
| `01-decision` | 决定了什么 + 为什么；重要取舍写未选方案 | 编造未发生的决策 |
| `02-execution` | 按时间线记**事实**（做了什么、产物路径、进度评估） | 虚构未完成工作 |
| `03-audit` | 阶段复盘与**全部**审计意见（`self` / `independent`）：编号节、source、verdict、成果/偏差/findings；长文可链到 `attachments/` | 无复盘节点硬写「已完成」；独立意见只留聊天不落盘；仅附件无索引节 |

不确定标注「待确认」。语言简洁真实。

## 6. 目标可执行性与路线图（P-001）

**判定**：范围大、步骤不明、或明显需要拆成多个可独立交付的子目标 → 视为「尚不可直接执行」。

**强制顺序**：

1. **禁止**在尚不可直接执行时，直接批量创建细粒度子目标并开工。
2. **必须先**写可追踪的高层路线图：主要阶段 + 先后关系（可含完成标记）。
3. 路线图写在该目标的 `00-meta.md` 或 `01-decision.md`，并随进展更新。
4. 路线图就位后，再**按阶段**创建与执行具体子目标。
5. 已可直接执行的小目标**无需**强行补路线图。

**派生进度展示**：仅当目标内存在显式、可枚举的路线图或阶段计划检查点时，才可写 `progress`。默认等权计算 `已完成检查点数 / 总检查点数`；若使用权重，权重必须随检查点显式落盘。无来源或来源不一致时省略/显示 `—`，不得手填百分比兜底。任何 progress 值都不得放行阶段、关闭 finding、覆盖信息门禁、推导 `done`，也不得进入愿景目录作为权威。

原则以**本指南第 6 节**为操作入口；**全文**以 `{governance_root}/architecture/principles.md` 为准（**完整安装必备**）。
Skills 与核心方法论**同级必备**：缺 `{governance_root}/architecture/` 视为不完整安装，应先补 core（重跑 install 或从包内 `core/docs` 复制），不得当作可跳过。

## 6b. 治理闭环、交叉审计与信息就绪（P-002～P-005）

**目标漂移必查**：[principles · GD-01～GD-08](principles.md#goal-drift) 为权威。立项时读取直接父目标并保留原始授权/贡献基线；路线图把承诺结果映射到阶段退出证据，未覆盖结果继续保留；实质改承诺/验收前取得用户明确裁决，保留前后及批准来源。推进与 self/independent 审计对照「直接父级结果→原始及有效授权变更→当前范围/路线图→实际产物」，在 A 条目保留差异、证据、结论及影响门禁。显著漂移或关键证据不足不得按当前清单/测试全绿放行；形成 required finding/信息项，由 /govern 响应，独立审计不改状态。合法阶段子集、信息收集与已批准演进不自动算漂移；既有目标从可用记录重建，不伪造基线，不全量回写历史。本规范仍为 L0。

操作摘要如下；**全文**见 `{governance_root}/architecture/principles.md`。
降级兜底：若 principles 文件暂时缺失，仍须遵守本小节，并在推进前报告不完整安装——**这不是「architecture 可选」产品定位**。

### P-002 · 阶段质量意识

- 目标态：设立 → 信息发现与就绪判断（P-005）→ **（若尚不可直接执行）高层路线图（P-001）** → 审视目标 → 方案/计划 → 审视方案 → 实施并记**事实** → 审视事实（可整改环）→ 关门审计后结项。
- 小目标可合并审视步骤、可跳过路线图槽位；不得省略可验证事实与关门前结论。
- 实施事实 ≠ 实施流水账；审计须能指回证据。
- 长流程默认在方案冻结、独立验证切片、required finding 闭合、关门前验证后创建 Git checkpoint；只暂存显式 owned paths，禁止 `git add -A`。用户可在任务开始时禁用；验证失败、路径含既有用户改动或 commit 失败时 fail closed。
- 普通消费仓不承担 生产仓的兼容矩阵与发行证据门禁；默认消费安装只携带 consumer contract + schema。producer 发布门禁仍在生产仓 fail closed。

### P-003 · 交叉审计与意见响应

- **独立/交叉审计**可在编排流程外进行；默认**只写审计意见**，不直接改 `status`/`progress`/方案正文。
- **编排器**汇总并响应与焦点相关的**全部**意见（`self` + `independent`），驱动修正/复审/推进。
- **开放必改门禁**：存在**未合法闭合**的 required / 必改 findings（不论 self 还是 independent、不论是否与其它意见冲突）时，**不得**推进该门禁对应的下一阶段，**不得**将目标标为 `done`（关门）。仅汇总意见而不闭合必改项 = 违规放行。
- **Finding 合法闭合**（三路径，全文见 principles）：`fixed`（可核对修正）｜`accepted-residual`（用户书面接受残余，含范围与复审触发）｜`user-overruled`（用户书面驳回/降级，**单条意见亦可**）。口头不算。
- 默认主入口仍为编排器；交叉审计为专用入口（如 `/audit`），非四填表并列主路径。
- **自动派发 AD-01～AD-06**（全文 `{governance_root}/architecture/principles.md#audit-dispatch`）：只向独立审计员输入 `/audit workspace-NNN goal-NNN` 或 `/vision-audit vp-NNN`；带标签的三位正整数唯一解析完整身份，拒绝裸数字、附言、包装与非法编号。禁止自编审计提示词、scope/文件清单/结论预期及隐藏上下文注入，不复制编排历史；审计员自主定范围，入口失败不自由提示兜底。人类直调可给关注点，MCP 参数兼容不豁免自动请求；规则约束不宣称系统级强制拦截。
- **正式审计的运行边界**（全文 [principles · audit-session-lifecycle](principles.md#audit-session-lifecycle)）：派发方与审计方都须区分正式审计与普通探索子代理；不能仅因子代理/CLI承载，就自动套用探子的默认角色、只读/摘要输出、固定时限或到时关闭策略。单次wait超时、暂未输出或达到探索时限，不构成审计失败/完成；持续核对状态、日志与完整正式意见及索引，未完成不放行。
- 用户明确取消、审计专用预算/时限、实际故障与宿主硬限制仍有效；中断留痕且门禁未满足，不自动换provider。审计内部普通探子仍遵守探索策略。用户明确适用于审计的规则及系统/工具权限不被豁免，冲突按P-004处理；不扩大审计写入权限或自动命令正文。


#### 审计模式（实施前按风险确定）

| 模式 | 适用 scope | 最低要求 |
|------|------------|----------|
| `none` | 低风险、可逆、无门禁语义变化的局部维护 | 无阶段意见；后继/关门审计兜底 |
| `self` | 常规、边界清楚、可逆的非平凡实施 | 覆盖 scope 的 self |
| `independent` | security/data/migration/production/release/compatibility 高影响门禁 | 至少一个会话指定 provider 的 independent |
| `cross` | 元规则/协议、不可逆/跨边界、证据矛盾或用户要求多工具 | self + 至少一个指定 provider 的 independent |

规则能唯一判定时不询问。provider/model/reasoning_effort 按「本轮/会话显式指定 → `.goal-governance.json.independent_audit` → 缺失才询问」解析；合法项目默认跨会话直接复用，配置字段与 CLI 参数见 principles P-003。非法配置、provider 失败不得静默替换/降级或由编排器冒充 independent。

#### 审计意见落盘（强制）

| 项 | 约定 |
|----|------|
| **权威位置** | 被审目标的 `03-audit.md` 索引 + `03-audit/A-NNN-*.md`（共同构成唯一正式台账） |
| **编号** | `A-001` 起递增，自审与独立审**共用**序列 |
| **条目头** | 至少：`source`（`self` \| `independent`）、日期、scope、`verdict`（pass \| conditional \| fail） |
| **长文** | 证据可放 `attachments/audit-A-00N-….md`，但 `03-audit/A-00N-*.md` **必须**保留摘要 + verdict + findings + 链接，索引文件登记该 A 条目 |
| **禁止** | 仅聊天未写入；仅附件无 `03-audit` 节；用全局目录替代目标下 `03-audit` |
| **写入** | 交叉工具直接追加，或代贴并保留 `source: independent` |

#### 意见状态（最小约定）

| 概念 | 最小判定 |
|------|----------|
| **相关意见** | 同一目标 `03-audit` 中，scope 覆盖当前推进焦点（目标整体 / 某阶段 / 某门禁）的 A-00N 条目 |
| **开放必改** | 条目中标为 required/必改、且尚未按三路径合法闭合的 finding |
| **已闭合** | `fixed` / `accepted-residual` / `user-overruled` 之一 + 决策或审计响应留痕；仅口头不算 |
| **冲突** | 同范围下 verdict 相反，或对同一必改项一要一否（见 P-004） |

### P-004 · 用户裁决点（必须询问，禁止静默自动裁）

| 情形 | 行为 |
|------|------|
| 审计模式 / provider 无法唯一确定 | 按风险选择 `none` / `self` / `independent` / `cross`；仅 independent/cross 已确定且会话与项目配置都无 provider，或风险分级实质歧义时询问 |
| 多条意见在结论/必改项上冲突 | 展示冲突 + **给建议** + **等用户决策**并留痕；未决不放行/不关门 |
| 单条（或无冲突）required finding 要否决/residual | 停止放行；说明风险；等用户选 fixed / residual / overruled 并留痕（P-003） |
| 信息 residual、有界实验、信息冲突 | 按 P-005 字段要求问用户并留痕；不得静默推断 |

已有 independent 而无 self 不再单独触发询问：`independent` 不固定要求 self，`cross` 必须有 self。required finding、冲突、residual / overruled 与信息冲突仍必须由用户裁决。

### P-005 · 信息就绪与未知项门禁

- **允许带未知立项**：目标不必在设立时已知所有信息；但必须能写明意图、初始边界、父级与最小可验证方向。已识别的未知、假设或待验证事实不得伪装为决策、成功事实或已关闭风险。
- **信息需求登记**：在目标的 `00-meta.md` 或 `01-decision.md` 维护信息项，至少含：编号、要回答的问题/所需信息、`required` 或 `non-blocking` 级别、影响的决策或门禁、最晚需要阶段、验证/收集动作、状态、延期/复核和证据或结论。`deferred` 必须有延期理由、责任人和下一复核日期或触发条件。
- **阶段门禁**：影响方案冻结、实施、验收或关门的 `required` 信息项，必须在对应阶段前由证据关闭。经用户裁决并记录的有界实验只可进入明确的信息收集范围，信息项仍为 `collecting`；唯一能解除明确门禁的例外是用户书面接受的、有范围和复审触发条件的残余风险，接受不等于信息已经验证。
- **结果尚不存在时**：某个 required 信息项只有做完它要挡住的那项工作才有答案，则它不是进入该项工作的门禁。调查、研究或澄清本身就是这项工作时，做这项工作就是在收集该信息。工作开始前已经可以独立查询或核对的事实，仍然可以是进入执行、发布或验收的 required 门禁。
- **发现后的回流**：实施中发现新的关键未知时，暂停受影响范围，记录事实，并回到信息登记、决策或路线图；信息冲突、是否以有界实验收集信息、或是否接受残余风险由用户按 P-004 裁决。到达最晚需要阶段时，未获 residual 接受的 `deferred required` 视为开放 required 并阻断受影响门禁。
- **按规模拆分**：先登记并设定门禁；只有澄清/收集工作具有独立范围、依赖、交付证据或并行价值时，才创建“信息澄清/验证”或“信息收集”子目标。禁止为每个低风险问题机械创建两个子目标。

## 6c. 工作区与共享资料边界

先定位当前 `{governance_root}/workspaces/workspace-<NNN>-<slug>/workspace.md`，再按 `{governance_root}/architecture/workspace-protocol.md`（完整安装必备）校验其 `root_goal`、`canonical_scope` 和共享资料引用。多个工作区而用户未指定焦点时必须 fail closed：

1. 工作区绑定一个 `parent: null` 的 Root Goal 与其 canonical 目标范围；它不是 `parent` 层级、审计 scope 或第二套状态。
2. Root 路线图的**纲领阶段**通常串行；**同一纲领阶段内**允许并行子目标。只有长期目的、成功边界或战略方向实际变化时，才记录决策后改写 Root Goal 定义。
3. **隐式工作区唯一路径**：没有显式工作区根时，**仅当**存在 `{governance_root}/goals/` 才可作为 legacy 隐式单工作区；否则不得猜测工作区根（应空治理 scaffold）。禁止自动发现、读取、混合或写入其他工作区上下文。
4. 共享资料只能以匹配当前 `workspace_id` 的 `material_id`、`source`、`version` 和有效 `sha256` 固定引用。引用缺失/不匹配、资料目录为 `none` 或来源不可固定时，必须 fail closed；资料内容仍须经用户确认才可成为事实、证据或 finding 关闭依据。
5. 跨工作区提及目标须用限定引用（§2.6）：文档 **Q2**、对话 **Q3**、机器 **Q1**；`GOAL-*` 仅工作区内唯一，形状不嵌工作区号。区内 `parent` 仍用短 id。
6. 本协议不自动放行共享资料物理存储、用户 CRUD、AI 读取执行、跨工作区导航、Web 写入或访问安全模型；这些留给对应目标的信息门禁与验证。

## 6d. 愿景体系（单愿景 · Charter → VP → Workspace）

**完整安装必有**现行 `{governance_root}/vision/charter.md`（`status: active`）与 `{governance_root}/vision/alignment.md`（规则权威）。缺省 = **不完整安装**：仅允许引导补齐；拒绝非引导开区/推进/放行/关门。

1. **单愿景制**：每项目有且仅有一个现行 Charter；禁止多愿景。换代用 `superseded`，不是第二北极星。
2. **冷启动严格串行**：最小完备 Charter → 首个 VP 落盘 → 工作区 + Root（挂 `plan_refs`/`primary_plan`）→ 区内纲领路线图/子目标。
3. **先读** Charter 与 `{governance_root}/vision/alignment.md`（或 consumer-checklist），再定位工作区与推进目标。
4. **对齐递归**：子目标→父目标→Root→VP→Charter（源头）。机读字段链 + 语义不与上一级边界/非目标明显冲突。
5. **所有工作区**必须 `plan_refs` + `primary_plan`；当前规范角色仅 `primary` / `delivery`，不存在 plan opt-out。
6. 缺 plan、VP 缺失、`planned`/`active` VP 的 `vision_ref` 与 Charter 版本不一致、或 `closed`/`abandoned` VP 的 `vision_id` 不一致 → **fail closed**。
7. **版本语义**：Charter `version` = 战略对齐版本，仅 `strategic` bump（至少 minor）；`editorial` 只更新 `updated` + `revisions.md` 的 `VR-` 记录，不 bump、不要求 active/planned VP 重钉。`closed`/`abandoned` VP 保留历史 `vision_ref`，不因 Charter bump 重写。
8. **primary 单一权威**：`workspace.md` 的 `vision_role: primary` 是唯一门禁权威；`workspaces.md` 的 role 是派生展示，不参与门禁；Charter 不再声明 `primary_workspace`（旧字段仅 legacy hint）。≥2 个工作区声明 primary → fail closed。
9. `{governance_root}/vision/` **不是** goal-tree、progress% 或 Goal 审计台账；Vision Review 由 `{governance_root}/vision/reviews.md` 稳定索引与 `{governance_root}/vision/reviews/VRev-NNN-<slug>.md` 平铺报告共同构成。legacy inline 继续可读；新条目写报告并更新索引。
10. 细则：`{governance_root}/vision/alignment.md`；原则全文 **P-006**；协议摘要：`{governance_root}/architecture/workspace-protocol.md` §4b。

## 6e. 级联流程、结构选型与分层审视（P-006 操作摘要）

```text
决策层：Charter → 组合编排 → 意图(VP) → 结构选型 → Vision Review
实现层：工作区+Root → 纲领路线图 → 阶段计划 → 子目标（可嵌套）→ Goal Audit
回流：实现偏差可回到决策层；strategic 后宽阻断直至 re-align
交叉 /audit：目标 03-audit（independent）；/vision-audit：reviews.md；均不改 status
```

**结构选型**：改源头→Charter strategic；新波次→VP；独立树/隔离→新工作区；同 Root→子目标；高不确定探索先按 P-005 建立有界信息收集阶段或目标。
工具：决策层 → `/vision`；实现层 → `/govern`；独立 Vision Review → `/vision-audit`。
### 6e.1 层级命名与判定谓词（防「路线图」混淆）

| 名称 | 层 | 含义 / 写什么 | 不写什么 |
|------|----|---------------|----------|
| **组合编排** | 愿景 | VP 索引、波次先后/并行、lead 区；VP status 只可作**显式标注的派生投影** | progress%、goal-tree、finding、作为 VP status 第二权威 |
| **纲领路线图** | 实现（Root/大目标） | 该目标的纲领阶段与先后、完成标记；写在**该目标**的 `00-meta.md` / `01-decision.md` | 细任务流水；愿景层不得出现同名的可执行纲领路线图 |
| **阶段计划** | 实现（目标内） | 某阶段方案与实施安排（多在 `01-decision`） | 独立生命周期实体、第二套状态源 |
| **意图（VP）** | 愿景（权威） | 已落盘 `VP-*.md`：意图、方向级退出判据、`vision_ref`、工作区绑定、关门记录 | 目标五件套、`parent`、Goal status、progress% 权威、可执行纲领路线图 |
| **子目标** | 实现 | 工作区内 `GOAL-NNN-<slug>` 五件套节点；`parent` = 父**目标**完整 id | 把 VP/Charter 当 `parent`；把 VP 写成可执行子目标 |
| **VP 内阶段结构** | 愿景（受限） | 波次内**方向级**阶段（先后与退出方向） | 可执行纲领阶段、子目标编号、Goal status、progress% |

**「总路线图」**（口语）= 愿景层组合编排索引 `{governance_root}/vision/roadmap.md`，**不是**目标层纲领路线图；两者不得互相替代。
**判定谓词**（任一成立即层级错位，须改写或升级修订）：①把 VP / Charter / 愿景文件当目标节点、`parent` 或 Goal 状态源；②在愿景层写可执行纲领阶段、子目标编号、Goal status 或 progress%；③在目标层复写第二套愿景边界（超出短 `serves_summary` + 链接）。
**判定对象是职责与权威，不是节点数量**：一区一 Root 一 VP、多 VP 绑同区、0 区 `active` VP 都合法。
**VP 状态权威**在该 VP 文件 frontmatter；组合编排索引里的同名列只是派生投影，不得用于门禁。

## 7. 必须同步更新 goal-tree.md

以下任一操作后，**必须**更新当前工作区的 `goal-tree.md`：

- 新建目标
- 修改 `status` / `progress`
- 修改 `parent`（调整树）
- 完成或取消目标
- 重命名文件夹或 slug（并修正所有引用）

更新内容至少包括：**ASCII/文本树** + **状态表格**。
只改单目标文件、不更新 goal-tree → **视为任务未完成**。

## 8. 代码与文档边界

- **目标真相源**：长期过程记录在已验证工作区的 canonical root。业务代码与 UI 可以引用目标，但不得建立全局 `{governance_root}/goals/` 或第二状态源。
- **代码布局（默认策略）**：
  - 默认：应用/库代码可在**仓库根**，或按该语言/生态惯例分布。
  - 若项目已约定子目录（如 `web/`、`app/`、`services/`）：按该约定；`{{APP_DIR}}` 仅在有约定时填写。
  - 刚装本包、文件很少时：项目性质与代码路径标为待确认，**问用户**或读已有 README/架构；目录观察只作参考。
- **语言与日期**：标题/正文跟随用户语言；slug 建议小写英文短横线；日期用会话/系统 `YYYY-MM-DD`。
- **architecture**：完整安装必须具备；缺失时先补 core 再推进治理写入。改治理元规则时先更新 `{governance_root}/architecture/` 再改实现。

## 8b. Skills 包路径

- 常见目录名 `skills/`，也可改名。
- **定位 SKILLS_PKG**：含 `prompts/00-govern-orchestrator.md`（或 `prompts/01-create-new-goal.md`）的目录。原语与模板相对该根。
- `<SKILLS_PKG>` = 包根相对仓库根的路径。

## 9. 交付形态（按项目裁剪）

默认：**文档驱动的目标治理**；代码与可视化应用按项目实际叠加。

1. **文档体系（本包约定）**：`{governance_root}/workspaces/workspace-<NNN>-<slug>/` + 工作区内 `goal-tree.md`
2. **产品/代码（常见）**：仓库根或项目实际目录
3. **独立可视化应用（可选）**：有则按项目路径
4. **Skills 包（可选）**：`<SKILLS_PKG>`

## 9b. Skills 主入口（若已安装本包）

- **实现主路径**：`<SKILLS_PKG>/prompts/00-govern-orchestrator.md` → **`/govern`**。
  扫描 → 意见台账 → 分类 → P-004 裁决 → 提议 → 确认 → 原语 `01`～`04`。
- **决策层**：**`/vision`** → `<SKILLS_PKG>/prompts/06-vision-orchestrator.md`（Charter / VP / Vision Review / re-align；冷启动优先）。
- **交叉审计**：`<SKILLS_PKG>/prompts/05-independent-audit.md` → **`/audit`**（只出意见，不改 status；响应归 `/govern`）。
- advanced 填表 slash 可选（`--with-primitives`）。
- **P-001** 第 6 节；**P-002～P-005** 第 6b 节；**P-006** 第 6d/6e 节；**全文** `{governance_root}/architecture/principles.md`（必备）。

## 10. 变更工作流

```text
1. 判定愿景完整性：缺 Charter / alignment → 仅引导补齐（Charter→VP），停止非引导推进
2. 读 Charter 版本与 alignment；再读 workspace.md → 校验 Root/canonical/资料/`plan_refs`+`primary_plan`；再读 goal-tree
3. 未指定原子操作时 → 实现层优先 `/govern`；愿景/开区结构决策走 **`/vision`**
4. 尚不可直接执行 → 先高层路线图（P-001）；存在影响门禁的未知 → 先登记信息需求（P-005）
5. 推进时检查审计意见、信息门禁、愿景对齐、Vision Review required、strategic 宽阻断；P-004 先问用户
6. **若存在未关闭 required/必改项 → 先响应/修正，不得假装放行或关门**
7. 创建或修改五件套
8. 更新 goal-tree.md（树 + 表）
9. 按需更新 {governance_root}/README、architecture、vision
10. 再改代码或 Skills
```

步骤 **1–2、4–8 强制**；编排优先；9–10 按影响面。

## 11. 正确做法与硬约束

**正确做法**

- 层级：平铺文件夹 + `parent` 完整 id。
- 改 status/progress/parent/新建：同步 goal-tree 树与表。
- 大目标：先路线图，再按阶段建子目标；阶段内可并行。
- 执行/审计：只写有证据的事实；计划单独标注。
- 代码布局与 Root slug：默认见第 8 节；以用户/项目约定为准（`web/` 等为可选约定示例）。
- Skills 包：按内容定位 SKILLS_PKG。
- P-001：第 6 节；P-002～P-005：第 6b 节；**P-006**：第 6d/6e 节；architecture 原则全文**必备**（与 Skills 同级；缺则不完整安装）。
- 空仓 S0：**先** Charter→VP，再 scaffold 工作区+Root（slug **用户确认**）；禁止静默默认 slug、禁止无 Charter 开区。
- 目标可带未知立项，但信息项、阶段门禁、证据与残余风险接受必须可追踪；按工作量而非固定“两子目标”拆分。
- 交叉审计意见由编排器统一响应；冲突、是否自审、单条 finding residual/overruled、信息 residual 均问用户并给建议。
- 单愿景 + 冷启动串行 + 对齐递归；结构选型用判定树。

**硬约束**

- Root 编号保持 `GOAL-001`；`parent: null`。
- 新建一次建齐五件套。
- 决策、执行、审计只记录真实内容。
- 不静默自动裁决 P-004 情形（含 4.1～4.4）；独立审计默认不直接改目标状态。
- 不得以“以后再说”绕过 required 信息门禁；残余风险只有用户书面接受并留痕后才可解除其明确范围内的门禁。
- 正式审计意见必须落在被审目标 `03-audit/A-NNN-*.md` 并更新 `03-audit.md` 索引；未落盘意见不作为放行依据。
- 未合法闭合的 required/必改 findings 存在时，禁止推进对应门禁或 `status: done`（闭合仅限 fixed / accepted-residual / user-overruled）。
- 无显式工作区时禁止把任意路径当作隐式工作区根；仅 legacy `{governance_root}/goals/` 或空治理 scaffold。
- **完整安装必有唯一 active Charter + alignment**；缺则仅引导补齐。
- **所有工作区必须挂 VP**；角色仅 `primary` / `delivery`；禁止跨区 `parent`；禁止多愿景。

## 12. 完成前检查清单

- [ ] 编号未冲突；`id` = 文件夹名；未复用 cancelled 号作新含义
- [ ] `parent` 为完整父 id 或 `null`
- [ ] 五件套 + 三个 ledger 目录齐全（若新建）
- [ ] 大目标路线图已写/更新（若适用）
- [ ] 工作区：显式已校验，或 legacy `{governance_root}/goals/`，或已识别为空治理；共享资料引用未被当成跨工作区状态或未确认事实
- [ ] 已识别的未知项已登记；本次要推进的阶段没有开放 required 信息门禁，或该门禁的答案只有做完本阶段工作才存在，或残余风险已获用户书面接受
- [ ] `goal-tree.md` 已同步
- [ ] `updated` / `progress` / `status` 与事实一致
- [ ] 若涉及推进/放行：相关审计意见已汇总；P-004 已询问用户（若适用）
- [ ] 无未合法闭合的 required/必改 findings（fixed / accepted-residual / user-overruled 之一）

## 写法对照（简表）

| 推荐 | 说明 |
|------|------|
| 平铺 + `parent: GOAL-001-<slug>` | 完整 id |
| 改 progress 同时改 goal-tree | 两处一致 |
| 大目标先路线图 | 再按阶段立项；阶段内可并行 |
| 计划与已完成分开写 | 时间线只记事实 |
| 复制模板后改真实 id | 例如勿留 GOAL-042 |
| 按 prompts 文件定位包目录 | 包名可以是 `skills` 或其他 |
| 独立审只出意见；编排器响应 | P-003 |
| 审计意见写入 `03-audit/A-00N-*.md` 并更新索引（A-00N + source） | P-003 落盘 |
| finding：fixed / residual / overruled | P-003 闭合 |
| 冲突 / 是否自审 / residual → 问用户 + 建议 | P-004 |
| 无显式区 → 仅 legacy `{governance_root}/goals/` 或 scaffold | 工作区协议 |
| 跨区：文档 Q2 路径 / 对话 Q3 标签 | 不改 `GOAL-NNN-slug`；裸 id 仅当前区 |
| 区内 parent 仍短 id | 不把工作区号嵌进 goal id |


## 快速链接

- 原则全文：[principles.md](principles.md)
- 工作区协议：[workspace-protocol.md](workspace-protocol.md)
- 愿景对齐：[alignment.md](../vision/alignment.md)
- 最小入口：[governance-entry.md](../templates/governance-entry.md)
