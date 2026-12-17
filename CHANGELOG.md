---
title: Changelog
status: active
created: 2026-07-20
updated: 2026-12-18
parent: null
version: 0.2.3
---

# Changelog

所有可发布变更以 annotated SemVer tag 和对应的 release evidence 为准。工作树中的“Unreleased”内容不构成发布声明。

## Unreleased

（空）

## 0.18.0 - 2026-12-18

- [治理指南 §4a](docs/architecture/governance-guide.md#issue-refs) 增加可选的仓内议题约定。目标和议题都可以用 `issue_refs` 单向引用已有议题，按当前问题选择读取深度。现有项目无需迁移。
- 目标模板提供引用入口。发行包排除生产仓议题，消费仓保留自有议题和扩展字段。消费协议仍为 0.1.0。

## 0.17.0 - 2026-12-17

- 移除框架对宿主问询、暂停、调度和恢复的控制。用户决定、授权边界、信息与审计门禁继续有效。
- 四宿主安装适配保留。兼容矩阵与报告升级至 v2，核验入口安装源、协议、分发镜像。正式发行不依赖 File 或 MCP 的真实 AI 宿主运行记录，历史记录按原版本解释。

## 0.16.0 - 2026-11-16

父子目标漂移的防护与审计修正（[GOAL-020](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-020-goal-drift-detection/00-meta.md)）；协议数据结构仍为0.1.0。

- GD-01～GD-08 将直接父级结果、原始/有效授权、当前目标/路线图与实际交付串成可复核对照；无明显冲突、parent合法或本地清单/测试全绿不能代替正向贡献与授权连续性。
- 立项保留贡献与初始授权；路线图覆盖承诺结果并保留剩余范围；实质变更承诺/验收先获用户明确裁决，保留前后及批准来源；合法阶段子集、信息收集和已批准演进继续允许。
- self/independent 审计自主读取直接父级与原始/变更事实，A条目保留对照、证据及影响门禁；显著漂移/关键证据不足形成required缺口，不改标准追认。既有目标按可用历史重建，禁止伪造基线。
- canonical、目标模板、六个prompt与MCP govern/audit指导同步；新增契约回归及实际宿主反例/正例。静态、语义运行与兼容/发布证据分别陈述，保证等级L0，不宣称系统级任意漂移拦截。

## 0.15.1 - 2026-11-13

独立审计与探索子代理的运行边界修正（[GOAL-019](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-019-independent-audit-lifecycle/00-meta.md)）；协议数据结构仍为0.1.0。

- 正式 `/audit`、`/vision-audit` 按职责适用独立审计契约，不因子代理/CLI承载而自动继承探索角色、只读摘要、固定时限或到时关闭策略；派发方与审计方都受此边界约束。
- 单次wait超时、暂未输出或探索时限到达不能单独作为完成/失败依据；持续核对状态、日志及正式意见与索引。用户明确取消、审计专用预算、实际故障与宿主硬限制仍有效，中断时未满足的门禁保持未满足。
- 用户明确适用于审计的规则、权限和资源硬限制继续生效；审计内部普通探子仍遵守探索策略。保持自动命令正文与独立上下文，不扩大审计写入权限。
- 修正落在canonical principles与完整指南，由既有四入口强制加载并随core镜像分发；未改Skills prompts、宿主wrappers或MCP实现。
- 两份权威均被现行16格证据固定，当前宿主运行证据须重采；不以“不改Skills实现”豁免证据新鲜度。结果见本目标与发行证据；不宣称系统级防截断或真实十分钟取消实验已验证。

## 0.15.0 - 2026-11-12

宿主原生目标待答停止与项目独立审计 CLI 配置（[GOAL-018](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-018-host-wait-and-audit-config/00-meta.md)）；反馈 1、2 合并整改，协议数据结构仍为 0.1.0。

- 等待用户答复时实际调用同步卡片并等待，必要时组合符合宿主工具契约的原生目标停止能力；空答、取消和自动续跑仍等待真实答复。不再因发问自动修改治理 GOAL blocked/active 或写执行索引、目标树、父级投影，不为等待创建或组合目标。
- `.goal-governance.json` 新增可选 `independent_audit`（provider、model、reasoning_effort），显式会话指定优先，合法项目配置跨会话复用，缺失才询问。增加字段/工具/强度校验及安全 argv 映射；MCP 返回有效默认及来源，仍只读、不执行外部 CLI；安装和升级保留项目配置原字节。
- 核心规范、执行模板、四宿主入口/dogfood、MCP guidance 与镜像同步；加入配置解析、MCP消费、宿主边界及安装升级保留回归。
- 当前版本真实代表运行、cross 审计、CI、受保护 Release 与正式资产验收为发行门禁，结果见目标台账及本版本 release evidence。L0 规范与已列代表运行，不宣称所有宿主/模式都具备已验证的原生 `/goal` 硬停止接口。

## 0.14.0 - 2026-11-03

消费仓治理上下文按需加载（[GOAL-017](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-017-on-demand-governance-context/00-meta.md)）。consumer contract 数据结构与协议 0.1.0 保持。

- 消费 AGENTS/Copilot 常驻规则从约 32 KB 缩至 17 行 / 1374 UTF-8 bytes 的最小入口；普通业务任务无需加载治理全文，治理命令、自然语言治理或治理记录修改触发完整指南加载。
- 完整操作规则迁入 `architecture/governance-guide.md`，按需入口 canonical 为 `templates/governance-entry.md`，同时随 Skills/core-only 分发；四宿主治理入口、高级原语和 MCP 薄壳显式接入，缺失指南或非法根配置停止治理。维护者生产仓可保留维护规则。
- 新装与升级保留根 AGENTS/Copilot 受管块外用户字节；旧整文件按准确渲染迁移，dry-run 不写入，安装失败恢复原规则与新文件缺失状态；自定义治理根/包目录、重复安装与同名指南碰撞纳入回归。
- 新增 8 项按需加载/真实安装升级/冲突/回滚/打包回归；原完整规则语义测试沿实际入口读取指南，保留门禁约束。43 对 canonical/分发镜像一致。
- 当前宿主运行证据、self + 用户指定 Grok 4.7 / xhigh 的独立审计、完整回归与严格发布门禁为发行前置；结果以目标台账和本版本 release evidence 为准。L0 保证，不宣称系统级硬拦截所有宿主。
- 新发行身份由 dev PR → main、annotated `v0.14.0`、CI 与 Environment `release` 人工门禁及下载资产验收建立。

## 0.13.8 - 2026-10-26

治理协议 patch（[issue #34](https://github.com/magicvr/goal-governance/issues/34) / [GOAL-016](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-016-charter-version-decoupling/00-meta.md)）。协议 0.1.0、consumer contract 数据结构、MUST 门禁与 File/MCP 渠道边界保持不变。

- **Charter 去可变注册表**：删除 `primary_workspace` 与「现行版本」中的 Primary / active VP / 组合编排登记行；primary 唯一门禁权威改为 `workspace.md` 的 `vision_role: primary`，`workspaces.md` 仅派生展示；旧字段作为 legacy hint 读取/忽略，不参与门禁。
- **`vision_ref` 生命周期分层**：`planned`/`active` VP 仍精确匹配 Charter；`closed`/`abandoned` VP 保留关门时 ref，只校验 `vision_id`；reopen 恢复 current-match；`validate_vision_stack` 与 workspace `plan_refs` 校验按 status 过滤。
- **版本语义**：Charter `version` = 战略对齐版本；`editorial` 只更新 `updated` + `revisions.md` 的 `VR-` 记录，不 bump；`strategic` 至少 minor，只要求 affected `planned`/`active` VP re-align；历史 VP 不重钉。
- **回归**：新增「新建 VP 不改 Charter」「closed VP 历史 ref 通过」「active/planned 旧 ref 失败」「closed 异 `vision_id` 失败」「primary 多声明 fail closed」「旧 `primary_workspace` 忽略」等测试；`docs/tests` 76、`skills/tests` 103、镜像 38 对通过。
- **消费面**：`alignment` 0.11.0、`principles` P-006、`workspace-protocol` 1.3.0、根 `AGENTS` 0.17.0、Charter/模板/consumer-checklist/standalone-bootstrap、四入口 prompts、Claude/Copilot 安装源与 `skills/core` 镜像同步；不要求消费仓批量迁移。
- **16 格 runtime 证据重捕获**：3 宿主 × 4 治理入口 + 四宿主 MCP 目录探针重新采集到 `docs/releases/runtime/v0.13.8/`；`capture_runtime_evidence --check` 与 `compatibility_report --require-ready` 通过；矩阵 `candidateRevision` 与安装/GHCR pin 对齐 `v0.13.8`。
- **审计**：A-001 self、A-002 independent `conditional`（2 required）/ A-003 响应 `fixed`、A-004 independent 复审 `pass`；开放 required 0；A-001 的 S5 重捕获与 L0 边界为 recommended 并已在本轮处理。
- 发布身份须由 main merge、annotated `v0.13.8`、strict release evidence、Environment `release` 人工审批及真实资产核对建立。

## 0.13.7 - 2026-10-17

审计命令形式修正 patch（[GOAL-015](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-015-audit-command-labeled-form/00-meta.md)）。协议 0.1.0、consumer contract 数据结构、MUST 门禁与 File/MCP 渠道边界保持。

- 自动派发独立审计的正式命令改为**带标签形式** `/audit workspace-<NNN> goal-<NNN>` 与 `/vision-audit vp-<NNN>`；裸数字 `/audit 002 013`、`/vision-audit 002` 不再合法。前缀固定小写拼写，编号为 1～3 位十进制正整数并补零为三位。
- 拒绝面明确：裸数字、前缀缺失/大小写或拼写不符、完整 id/slug 冒充选择器、选择器顺序错误、多余参数、换行/注释/包装等一律 fail closed，不截断附言后派发；解析语义（唯一绑定完整身份、Q1/Q2/Q3 与区内短 `parent` 不变）保持。
- 约束同步到 canonical 原则 AD-01/AD-02、`workspace-protocol` §2.7、`alignment` §9.3、根 `AGENTS.md` 摘要、五个 Skills prompts、四宿主安装源与规则模板、MCP guidance 与契约测试（含防再犯守卫），并保持 `skills/core`、`skills/contracts` 镜像与 canonical 一致。
- **16 格 runtime 证据重捕获**：3 宿主 × 4 治理入口 + 四宿主 MCP 目录探针在修正后的工作树上重新采集（探针正文即带标签命令），全部 `pass`，位于 `docs/releases/runtime/v0.13.7/`；`capture_runtime_evidence --check` 与 `compatibility_report --require-ready` 通过。矩阵 `candidateRevision` 与安装/GHCR 示例 pin 对齐 `v0.13.7`。
- 审计：A-001 self 与用户指定 Grok Build 的 A-002 independent 均 `conditional`、开放 required = 0；A-003 响应 `fixed` 3 条、保持 open recommended 2 条（运行验证缺口已由本批重捕获回应、提交边界已由检查点闭合），A-004 关门就绪审视 `pass`。
- 发布身份须由 main merge、annotated `v0.13.7`、strict release evidence、Environment release 人工审批及真实资产核对建立。

## 0.13.6 - 2026-10-17

治理规则 patch（[GOAL-013](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-013-audit-dispatch-and-user-input-gates/00-meta.md)，发布由 [GOAL-014](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-014-release-v0-13-6/00-meta.md) 承载）。协议 0.1.0、consumer contract 数据结构、MUST 门禁与 File/MCP 渠道边界保持。

- 自动派发独立审计时，向审计员提供的输入只允许正式命令 `/audit <工作区编号> <目标编号>` 或 `/vision-audit <vp编号>`；禁止编排器自编、附加或包装审计提示词来收窄审计范围。三位编号唯一解析完整身份，歧义或非法编号停止并询问，不退回自由提示词。
- 需要向用户询问信息时使用可阻塞任务的询问卡片；空返回、取消、超时或未提交预选都不算答复——暂停任务，存在当前目标时置 `blocked` 并同步目标树，保留待答问题与阻塞原因。真实答复并解除相应门禁后才恢复；禁止推定默认选择或虚构答复。
- 上述约束同步到 canonical 原则、AGENTS 摘要、四个宿主 prompts/入口、模板与 MCP guidance，并保持 `skills/core`、`skills/contracts` 镜像与 canonical 一致。
- 审计：A-001 self 与用户指定 Grok Build 的 A-002 independent 均 `pass`；补充归档可移植性问题按 `fixed` 闭合，A-005 关门审视 `pass`，开放 required/recommended 为 0。保证范围限于路径 A 的规范、现有入口消费与已列代表运行，不新增系统级强制拦截。
- 矩阵 candidateRevision 与安装/GHCR 示例 pin 对齐 v0.13.6；复用 GOAL-013 S3 于 2026-10-17 为当前工作树捕获、保持原路径与原日期的 runtime captures，经哈希、协议及完整证据校验，不宣称新宿主运行。
- 发布身份须由 main merge、annotated v0.13.6、strict release evidence、Environment release 人工审批及真实资产核对建立。

## 0.13.5 - 2026-10-15

消费分发修复 patch（issue #24 / [GOAL-011](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-011-standalone-bootstrap-distribution/00-meta.md)，发布由 [GOAL-012](docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-012-release-v0-13-5/00-meta.md) 承载）。协议 0.1.0、consumer contract 数据结构及完整安装 MUST 门禁保持。

- canonical 独立启用说明进入 stage、core-only 与 Skills ZIP；包内 README 链接可在离线分发布局中解析。
- PowerShell/Bash 安装器将说明复制到配置的治理根；受管渲染与 updater 覆盖旧包补齐、手改冲突和失败回滚。
- 说明为 Recommended，缺失不新增消费仓阻断；补充源码仓、core-only 与已安装 Skills 的操作来源区别。
- 新增真实 ZIP 相对链接、core-only 冷启动、旧包升级及回滚回归；源码修复 self / Codex independent 审计均 pass，建议项已 fixed。
- 矩阵 candidateRevision 与安装/GHCR 示例 pin 对齐 v0.13.5；复用原日期、原路径的 v0.13.4 runtime captures，经哈希、协议及完整证据校验，不宣称新宿主运行。
- 发布身份须由 main merge、annotated v0.13.5、strict release evidence、Environment release 人工审批及真实资产核对建立。

## 0.13.4 - 2026-10-01

发布门禁修复 patch（GOAL-010）：把 `dev` 上已经变红的发布门禁转绿并正式发布。协议（`protocol 0.1.0`）与消费契约数据结构不变；三个宿主 × 四个治理入口的 12 格 runtime 证据在 `docs/releases/runtime/v0.13.4/` 重捕获。

### 背景（为什么必须重捕获）

- v0.13.3 的 12 格证据录制于提交 `4d35623`；其后 `d1256eb`（GOAL-009 S2，把 P-005「结果尚不存在时」的例外写进原则、AGENTS 摘要与编排提示）改动了两个 behavior source，使**全部 12 格**的锚点过期。
- 后果：`scripts/compatibility_report.py` 失败、`release_evidence.py --mode rehearsal --run-checks` 失败、`scripts/tests` 4 failures / 12 errors。`skills-pack-release.yml` 的 publish job 以 `--mode release` 为第一步，因此证据刷新前**不可能**产出任何 Release 资产。
- 修复路径是**重捕获**，不是回滚：回滚 `d1256eb` 会撤销 GOAL-009 已关门并已审计的 P-005 语义修正。

### 12 格 runtime 证据重捕获

- 在 `docs/releases/runtime/v0.13.4/` 重捕获 **3 宿主** × 4 治理入口（`govern` / `audit` / `vision` / `vision-audit`），全部 `verdict=pass`，`capture_runtime_evidence.py --check` 一致。
- 宿主实测版本：Claude Code CLI `2.1.285`、Grok Build CLI `1.0.44`、GitHub Copilot CLI `1.0.75`（BYOK，显式 `--model gemini-3.8-flash-high`）。兼容矩阵的 `host.version` 同步改为实测值。
- 探针 corpus 未改：沿用 GOAL-008 冻结的 prompt 文件（哈希未变），并更新了本机环境（见下）。v0.13.3 及更早目录保留为历史捕获点，不改写。

### 本机环境修正（影响探针可复现性）

- Claude Code CLI 的 `ANTHROPIC_BASE_URL` 在用户 settings 中带 `/v1`，而 CLI 会再拼 `/v1/messages`，实际请求打到 `/v1/v1/messages` 并返回 404（模型不可用）。探针通过 `--settings` 覆盖 base URL 修正。
- Claude Code CLI 默认模型别名在本机已不可用，探针显式指定可用模型。
- 控制台代码页为 936（GBK）时，Python 会用 cp936 解码子进程 stdout，破坏宿主 CLI 输出的 UTF-8 字节。探针运行需 `PYTHONUTF8=1`。

### 测试与门禁

- 修好 `test_init_workspace_refuses_existing_path`（GOAL-019 A-001 F-002）：该测试原先用**项目外**的绝对 `-SkillsDir`，被 GOAL-009 引入的 containment 规则在写入前拒绝，导致「第二次 init 被拒」的原意从未被执行到。改为把包复制到临时项目内并以相对路径安装，断言原意不变（见 D-003）。
- `scripts/tests/test_release_evidence.py` 与 `skills/tests/test_skills_orchestrator.py` 的 `candidateRevision` / 证据路径断言由 `v0.13.3` 改为 `v0.13.4`。
- 发布 pin 同步：根 `README.md`、`skills/README.md`、`scripts/bootstrap/README.md` 的安装示例与 GHCR 镜像示例改为 `v0.13.4`（`mcp/README.md` 同步）。

### 发布凭据

- PR **#23** 合入 `main`，merge commit **`43479838d65d97f4a8b70d37d8c8226cb96c81ef`**（merged 2026-10-01T02:56:24Z）；annotated tag **`v0.13.4`**（tag 对象 `acb0a389…`）指向该 commit。
- tag workflow run **`36808519534`**：`pack` 与 `Publish GitHub Release (gated)` 全部 success；Environment `release` 由维护者人工审批。
- Release 发布 **9 项**资产；`goal-governance-skills-v0.13.4.zip`（sha256 `2cc277dc…`）与 `goal-governance-core-v0.13.4.zip`（sha256 `2f5ad1cf…`）重下载摘要**与 sidecar 逐项一致**。
- 独立审计 A-002（`grok-4.6`）verdict `pass`、开放 required = 0；发布产出核对 A-004 `pass`。

## 0.13.3 - 2026-09-13

消费仓双层语义与宿主共存 patch（GOAL-008）：把愿景层「组合编排」与实现层「纲领路线图」的命名与落位判定显式化，把组合编排索引的 VP 状态降为派生投影并定义 legacy 兼容读取，让消费仓拥有根 `AGENTS.md`（受管标记块），并默认提供 `/commit` 便利入口。协议（`protocol 0.1.0`）与消费契约数据结构不变；三个宿主 × 四个治理入口的 12 格 runtime 证据在 `docs/releases/runtime/v0.13.3/` 重捕获。

### 层级命名与落位判定（S2）

- 命名表由 4 类扩为 **6 类**：新增「**子目标**」与「**VP 内阶段结构**」两行，覆盖 `docs/architecture/principles.md` §6.4、`docs/vision/alignment.md` §0.3、根 `AGENTS.md` §6e 与消费端规则面 **§6e.1**（三个宿主规则文件同文）。
- 新增**落位谓词 8 条**（最小充分条件）：内容授权或改变决策 → 愿景层；内容属已落盘 VP 的意图/退出判据/绑定/关门记录 → 愿景层（该 VP 正文）；内容划分某 Root 的纲领阶段 → 实现层（该目标 `00-meta`/`01-decision`）；内容为某阶段内方案 → 阶段计划（非树节点）；内容为可独立验收、需要 `parent` 与五件套的交付节点 → **子目标**；三条层级错位情形 fail closed。
- 明确**判定对象是职责与权威，不是节点数量**：一区一 Root 一 VP、多 VP 绑同区、0 区 `active` VP 均合法。
- 口语「**总路线图**」映射到愿景层组合编排索引 `{governance_root}/vision/roadmap.md`，与目标层纲领路线图区分。
- VP **可**写方向级阶段结构，**不得**写可执行纲领阶段、子目标编号、Goal status 或 progress%。
- 模板：新增 `docs/templates/vision/roadmap.md`；`templates/goal-folder/00-meta.md` 与 `01-decision.md` 新增纲领路线图/阶段计划槽位；`vision-plan.md` 新增受限期节。

### 组合编排索引的投影与兼容（S3）

- `docs/vision/roadmap.md` 的 `status` 列标注为**派生投影**（表头与正文同时标注），权威在各 `plans/VP-*.md` frontmatter；写入顺序改为「先改 VP frontmatter，再刷新投影」。
- `alignment.md` 新增 §0.4：投影、无列要求、**legacy 行/列不得 fail closed**、兼容读取顺序（VP frontmatter 优先）、骨架复制要求；MUST 表 roadmap 行明确**不要求任何特定列**。
- `standalone-bootstrap.md` 不再整文件复制生产仓组合编排索引，改为复制 `templates/vision/roadmap.md` 骨架后按本地 VP 重写（消除他仓 VP 行泄漏）。
- 修正两处漏 VP-004 的组合编排漂移（`architecture/overview.md` 与其镜像、`workspace-001` Root `00-meta.md` 改为指针）。

### 消费仓 `AGENTS.md` 共存（S4）

- 根 `AGENTS.md` **归消费方**；框架规则位于受管区间 `<!-- goal-governance:begin managed -->` … `end managed` 内，**区间外字节永不被安装/更新改写**；标记块契约与 MCP 薄壳收敛为同一语义。
- 新增共享合并实现 `skills/agents_merge.py`，由 `install.sh`、`install.ps1` 与 `update.py` 共用；半写标记 fail closed；无 Python 时拒绝覆盖消费方规则。
- `update.py` 不再把根 `AGENTS.md` 当作完全托管文件，并支持把旧版整份安装迁移为标记形态；`--force-managed` 只替换受管区间。

### 默认 `/commit` 便利入口（S5）

- 四个已支持宿主（claude / grok / codex / copilot）默认安装 `/commit`（`$commit`）壳；安装输出区分 `governance-must` 与便利入口。
- **边界未变**：`/commit` 不是完整安装 MUST、不在治理入口必达集（契约 `hostEntrypoints` 仍四入口）、不替代 `/govern` checkpoint；由测试守卫固定。
- 壳文本含 fail-closed 负例：越界、既有用户改动、无改动、非 Git、hook 拒绝、detached HEAD、用户禁用；禁止 `git add -A`；不 push。

### 验证

- 全量回归：docs 65 / skills 89 / scripts 128 项测试通过；镜像 37 对 0 漂移；`git diff --check` 洁净；`compatibility_report.py --require-ready` 通过。
- **12 格 runtime 证据在 `docs/releases/runtime/v0.13.3/` 重捕获**（claude `2.1.270`、grok `1.0.30`、copilot `1.0.75`，均 `verdict=pass`）；v0.13.2 快照保留为历史。
- 隔离消费仓冷启动与升级重放实测：消费方自有规则保留、受管区间幂等、生产仓 VP 行不泄漏。

## 0.13.2 - 2026-08-11

工作区目录协议 patch：显式工作区从治理根直属的 `workspace-*` 收敛到 `{governance_root}/workspaces/workspace-*`，先修订核心方法论、发现逻辑与安装面，再迁移本仓三个工作区。协议（`protocol 0.1.0`）与消费契约（`contractFormatVersion 0.4.0`）不变；MCP 内部布局版本升至 `0.2.0`。

### 工作区目录收敛

- canonical 协议、目录布局、愿景对齐、模板、AGENTS、四治理入口与宿主安装面统一使用 `{governance_root}/workspaces/workspace-<NNN>-<slug>/`；目标仍在单个工作区内平铺，层级与编号规则不变。
- 发现策略 fail closed：新布局是唯一写入目标；旧的 `{governance_root}/workspace-*` 只作为迁移诊断信号；新旧混合或同 id 冲突均阻断，不做静默双读或自动搬移。
- 本仓 `workspace-001`、`workspace-002`、`workspace-003` 通过可追踪 `git mv` 迁入 `docs/workspaces/`，同步 `canonical_scope`、相对链接、愿景引用、fixture 与历史附件中的有效路径引用，目标 id、parent、状态和审计序列保持不变。
- `install.ps1` / `install.sh` 的新工作区 scaffold 改写到 `workspaces/`，MCP doctor/ledger allowlist 与 schema 同步新布局；Windows MCP stdio 显式固定 UTF-8，避免本地代码页破坏 JSON-RPC。
- Skills/Core 打包结构性排除新旧两种实例工作区路径，防止治理运行记录进入发布包；canonical → Skills 镜像已重新 stage。

### 候选与运行时证据

- 矩阵 `candidateRevision` 固定为 `v0.13.2`；Claude Code `2.1.226`、Grok Build `1.0.0 (3cd0d0cbce)`、GitHub Copilot CLI `1.0.75`（BYOK）四入口共 12 个只读探针于 2026-08-11 全部 `pass`，证据位于 `docs/releases/runtime/v0.13.2/`。
- 根 README、Skills README、bootstrap README 与 MCP Docker 示例统一 pin `v0.13.2` / `0.13.2`；正式身份仍由 main 合并 ancestry、annotated tag、strict release evidence 与 Release 资产共同建立。

本节版本为 **0.13.2** / `v0.13.2`；annotated tag `7cd2613` 指向 main merge commit `f37d67c`，gated run `31416803940` 发布 9 项 Release 资产与 GHCR 镜像，下载后的 skills/core ZIP 摘要与 sidecar 一致。

## 0.13.1 - 2026-08-08

消费交付双通道（workspace-003 / VP-004）完整发布 + 消费面路径收敛（workspace-002 / VP-002 GOAL-006）patch：分发正文相对化 `{governance_root}`、MCP Docker 发布资产、证据链与一致性门禁补强。协议（`protocol 0.1.0`）与契约（`contractFormatVersion 0.4.0`）不变。

### 消费交付双通道（MCP + File）与可配置治理根

- **R1 等价内核**：`mcp/` MCP stdio server（四治理入口工具 `vision`/`vision-audit`/`govern`/`audit`，`commit` 不入集）+ L2 共享等价内核（VP-004 十条检查点）；合同 `deliveryChannel: files | mcp` 分列（`contractFormatVersion` 0.4.0）；L1 分列测试 + 四宿主 L3 抽稀探针。
- **R2 产品化**：bootstrap 双入口（`-Channel files|mcp`，推荐 MCP 同屏声明 File 仍一等）；薄壳 lifecycle（managed 标记、allowlist、默认确认写盘）；`doctor` + 官方 gitignore 片段。
- **R3 可配置治理根**：`governance_root` 解析（默认 `docs`，`.goal-governance.json` pin，仓外 fail closed，内部布局冻结）；canonical 权威面路径叙述相对化。
- **R4 MCP Docker 发布资产与通道资产分离**：MCP 实现迁至仓库根 `mcp/`（File zip 结构性排除实现与 `tests/test_mcp_*`）；`mcp/Dockerfile` + GHCR 同 tag 发布管线（`skills-pack-release.yml` docker 步骤，契约测试断言）；`-Channel mcp` 薄装重定义；README 安装指南。
- **MCP server 硬化**（A-012 修复）：`initialize` 握手门禁（未握手一律 `-32002`）；lifecycle `root` 必须 ⊆ server `--repo-root`（越界 `-32602` fail closed）；`GOAL_GOVERNANCE_MCP_VERSION` 发布钉（镜像内版本与 GHCR tag 同源，`MCP_LAYOUT_VERSION` 独立，doctor 分列报告）；四宿主 L3 证据重捕获绑定当前树。
- v0.13.1 runtime evidence 于 2026-08-08 整批重捕获（12 单元仍全 `runtime-verified`；行为源含消费面相对化后文件）。

### 消费面路径收敛（F-006 / R-001 扫尾）

- 四治理 prompts（00/05/06/07 与 01～04 原语）、MCP 薄壳、安装形态（`skills/install/**`、dogfood `.grok/.claude/.agents/.github`）与 canonical 扫尾（`overview`/`directory-layout`/`docs/README`）的硬编码 `docs/…` 路径**相对化为 `{governance_root}`**（默认 `docs`，可经 `.goal-governance.json` 配置，仓外 fail closed）。
- `AGENTS.template.md` 路径类引用并入 **`{{GOVERNANCE_ROOT}}`** 占位（与既有 `{{...}}` 安装时替换机制一致）；使用说明补治理根条目。
- 防再犯测试：`skills/tests/test_consumer_surface_relativeization.py`（无裸 `docs/` + `governance_root≠docs` 消费场景 e2e：模拟安装到非 docs 根 + 路径读取断言）。

### 工具链与门禁

- **M-001**：`capture_runtime_evidence.py` 新增 `--check` 一致性校验（枚举证据 `behaviorSources` 与当前树哈希比对；`--evidence-dir` 可重复、check 模式必填；历史时点证据须显式检查），10 条测试；发布 workflow pack job 挂接该检查（证据一致性进 CI 门禁）。
- 矩阵证据刷新：`skills-consumer-compatibility-matrix.json` `candidateRevision` → `v0.13.1`，12 个 2026-08-08 runtime captures 绑定当前树；Codex 维持 install surface（非矩阵 committed）。

最新正式版本为 **0.13.1** / `v0.13.1`。

## 0.13.0 - 2026-08-06

愿景治理协议 minor：把持续增长的 Vision Review 台账改为稳定索引与独立报告，保留 legacy inline 兼容并迁移本仓既有 VRev。

### 愿景审视台账

- `docs/vision/reviews.md` 收窄为稳定索引与当前 `open required` 投影；一条正式意见一个 `docs/vision/reviews/VRev-NNN-<slug>.md` 报告。
- self / independent 共用 `VRev-NNN` 序列；finding 响应追加在原报告，保留原 verdict/finding，不改写历史结论。
- legacy inline 与目录报告合并读取；达到 32 KiB、800 行或 12 条记录任一阈值后，下一条必须写独立报告。全新安装从第一条 VRev 起使用目录。
- 本仓 `VRev-001`～`VRev-006` 已无重编号迁移，索引链接、编号唯一性、legacy 合并和文件名/id 一致性纳入自动化验证。

### Skills / 分发 / 证据

- `/vision`、`/vision-audit`、Claude/Codex/Grok/Copilot 安装面、bootstrap、consumer checklist 与 Vision 模板同步新写入契约。
- canonical → Skills 镜像一致；核心包新增 `vision/reviews-index.md` 与 `vision/review.md` 模板。
- Claude Code `2.1.223`、Grok Build `0.2.118`、GitHub Copilot CLI `1.0.75` 的四入口于 2026-08-06 重新执行，共 12 个单元 `runtime-verified`；证据位于 `docs/releases/runtime/v0.13.0/`。

### 仓库维护

- 物理退役已冻结的 FastAPI Web 资产及其专属 CI、compatibility consumer 与 release-evidence check；VP-003 保持 `planned` 并正式挂起。
- 冻结 Web 资产退役保持为历史仓库维护事实；本版不恢复 Web 产品或 consumer。

## 0.12.1 - 2026-08-04

Skills **consumer** patch：完成 workspace-002 GOAL-003 的 A-009/F-001 发布闭环，固化 `v0.12.1` 的 release identity、安装 pin 与可核验资产证据。

### 发布身份 / 证据

- 兼容矩阵 `candidateRevision` 固定为 `v0.12.1`；2026-08-04 的四入口 × 三宿主 runtime captures 在行为源 hash 未变化的前提下复制到 `docs/releases/runtime/v0.12.1/` 并重新校验。
- GOAL-003 的 A-008 close-out 保持 `pass`，A-009/F-001 仅在本版 tag、Actions、Environment、Release 资产与 digest 全部核验后闭合。
- 根 README、Skills README 与 bootstrap README 的固定安装示例同步到 `v0.12.1`。

## 0.12.0 - 2026-08-04

Skills **consumer** minor：把真实消费反馈闭成可发布能力，包括 producer / consumer 证据分层、可扩展 ledger、风险分级审计、安全 checkpoint 与事务型 Skills updater（workspace-002 GOAL-003）。

### 更新 / 分发

- 新增 `skills/update.py`、`update.ps1`、`update.sh`：支持固定版 / latest、在线 Release / 离线 zip、SHA-256、协议 minor 预检、managed-file 冲突检查、备份与失败自动恢复。
- 默认消费包只携带 consumer contract + schema；compatibility matrix、runtime-evidence schema 与 release evidence 保持 producer-only，消费仓不再继承生产发布门禁。
- 根 README、Skills README 与 bootstrap README 的固定安装示例同步到 `v0.12.0`；Skills README 增加安装后更新入口。

### 治理协议 / 长流程

- 新目标从第一条记录起使用 `01-decision/`、`02-execution/`、`03-audit/` 平铺 ledger；legacy inline 继续兼容读取。
- 审计模式按 `none` / `self` / `independent` / `cross` 风险分级；required finding、冲突与 residual 继续按 P-004 fail closed。
- `/govern` 长流程在可验证节点使用显式 owned paths 创建 Git checkpoint；脏树重叠、验证失败或提交失败时停止自动提交。

### 兼容矩阵 / 证据

- 矩阵 `candidateRevision: v0.12.0`；Claude Code `2.1.220`、Grok Build `0.2.118` 与 GitHub Copilot CLI `1.0.75` 的四入口于 2026-08-04 重新执行，共 12 个单元 `runtime-verified`。
- 版本化 runtime evidence 位于 `docs/releases/runtime/v0.12.0/`，其行为源与 stdout/stderr 摘要由 canonical 校验器复核。
- Web parser 保持 `automated-verified`；Codex 继续只声明 install surface，不进入本次 committed/runtime-verified 矩阵。

## 0.11.0 - 2026-07-31

Skills **consumer** minor：新增 **OpenAI Codex** 安装面（GOAL-002 · workspace-002）+ 入口 1 bootstrap 文档 pin 同步最新正式 tag（GOAL-023 D-003）。三宿主四入口 runtime 证据沿用 2026-07-30；本版**不**宣称 Codex 为矩阵 `committed` / `runtime-verified`。

### 宿主 / 安装（GOAL-002）

- 包内 `skills/install/codex/skills/{govern,audit,vision,vision-audit}/SKILL.md` → 消费方 `.agents/skills/*`（官方 REPO skill 根）。
- `install.ps1` / `install.sh`：`-Codex` / `--codex`；**`-All` / `--all` 纳入 Codex**（与 Claude / Grok / Copilot 并列）。
- 主入口 `$govern` 只读 dispatch 探针（Codex CLI · 目标附件证据链）；**非**矩阵单元、**非**写盘 e2e。

### 文档 / pin（GOAL-023 D-003）

- 入口 1 bootstrap 示例 pin **`v0.11.0`**（Release 固定 tag URL；禁止 branch raw 作权威入口）。

### 兼容矩阵 / 证据

- 矩阵 `candidateRevision: v0.11.0`；四入口 × 三宿主（Claude / Grok / Copilot）仍为 **runtime-verified**（证据路径 2026-07-30；behaviorSources 对现树 fresh）。
- 刷新 12 份 2026-07-30 runtime evidence 中 `AGENTS.md` behaviorSource digest（`docs(agents)` 后树变更；**未**全量重采宿主会话；R-021-RUNTIME-RECAPTURE residual 仍 open）。
- Web parser 保持 automated-verified。
- **Codex 不在 matrix 声明面**（I-003 residual / non-blocking）：install surface shipped only。

### 非目标（本 tag 不宣称）

- Codex 矩阵 `committed` / `runtime-verified` 或四入口全量 runtime 重采。
- Root / 阶段 6 产品终态；R-009-X closed；F-006 外部采用。
- `/vision-audit` 写盘全路径 e2e。

## 0.10.0 - 2026-07-30

Skills **consumer** minor：执行链加固 + 方法论镜像 stage SSOT + **双资产分发与双入口安装**（GOAL-021～023）。宿主四入口 runtime 证据沿用 2026-07-30 行为源 capture（源 digest 仍匹配现树）；本版不宣称 Root 终态。

### 分发 / 安装（GOAL-023）

- **双资产**：`goal-governance-skills-vX.Y.Z.zip`（内嵌 core）与并行 **`goal-governance-core-vX.Y.Z.zip`**（core-only / standalone）。
- **双入口**：Release/bootstrap 在线脚本（`install-online.ps1` / `install-online.sh`）与包内 `install.ps1` / `install.sh`；在线默认下 skills zip（含 core），**不**强制再拉 core。
- CI / Release 路径挂载 skills + core + digests + bootstrap 脚本。
- bootstrap 相对路径 zip 相对**进程 CWD** 解析；digest 失败 fail closed。

### 方法论镜像 SSOT（GOAL-022）

- `scripts/stage_skills_mirrors.py`：从 `docs/` stage 到 `skills/core/docs/` 与 `skills/contracts/`；pack/CI 强制 stage + dirty-tree 门禁。
- `skills/templates/` 收敛为指针；包内权威模板源为 `skills/core/docs/templates/`。

### 执行链加固（GOAL-021）

- runtime 证据断言策略 `marker+entrypoint+nontrivial-stdout@1`；兼容性报告重算 stdout，拒绝 marker-only。
- pack 拒绝 symlink 逃逸；install 增加 force / non-interactive / dry-run。
- 愿景/工作区校验收紧（active Charter、plan_refs、Root on disk 等）。

### 兼容矩阵 / 证据

- 矩阵 `candidateRevision: v0.10.0`；四入口 × 三宿主仍为 **runtime-verified**（证据路径 2026-07-30；behaviorSources 对现树 fresh）。
- Web parser 保持 automated-verified。
- residual（non-blocking）：R-021-RUNTIME-RECAPTURE（若要以新断言 payload 作唯一正式证明可另拍全量重采）、R-021-SYMLINK-CI、R-022-ORPHAN-PRUNE、R-022-INSTALL-TEMPLATES-COPY、R-023-BASH-HOST。

### 非目标（本 tag 不宣称）

- Root / 阶段 6 产品终态；R-009-X closed；F-006 外部采用。
- bootstrap 安装后再宿主 slash 全路径 e2e 作为 matrix 单元。
- `/vision-audit` 写盘全路径 e2e。

## 0.9.2 - 2026-07-30

Skills **consumer** patch：默认**四入口**面（`/govern` `/audit` `/vision` `/vision-audit`）全矩阵 runtime 证据 + P-006 愿景栈与路径 D 协议卫生。

### 入口 / runtime

- 默认 install 与契约 `requiredEntrypoints`：govern + audit + vision + **vision-audit**。
- 独立入口：`skills/prompts/07-independent-vision-review.md`；三宿主 wrapper；`/vision-audit` 只写 `docs/vision/reviews.md`。
- 兼容矩阵：四入口 × Claude Code `2.1.220` / Grok Build `0.2.114` / Copilot CLI `1.0.75` 均为 **runtime-verified**（**2026-07-30** 对当前行为源重采；Copilot BYOK；`/vision-audit` 为只读 dispatch，非写盘 e2e）。
- Web parser 保持 automated-verified。
- 矩阵 `candidateRevision: v0.9.2`；coverage **ready-for-release-evidence**。

### 协议 / 愿景 / 路径 D

- P-006 愿景栈 dogfood：Charter / VP / alignment / Vision Review；V-F-001～V-F-007 editorial fixed。
- GOAL-001 路径 D（仅维护不关 Root）：A-015 F-007/F-008 fixed；A-018 F-012～F-015 fixed；GOAL-020 methodology adversarial audit fix done。
- 文档卫生：`skills/README` 装机树/手动安装对齐四入口；Goal 历史「三入口」叙述加现时注（D-018→D-020）。
- standalone / core 分发含 `vision/alignment.md`；权威面与 AGENTS 门禁语义对齐 P-006。

### 发布热修（同 tag 内容补丁 · 2026-07-30）

- 修正 runtime evidence 的 stdout/stderr/behaviorSource **SHA-256** 与 git `text eol=lf` 一致（Windows 采集时 CRLF 哈希导致 Linux CI `stdout digest is stale`）。
- `capture_runtime_evidence` / `compatibility_report` 统一按 LF 落盘与比对，避免再发版门禁假失败。

### 非目标（本 tag 不宣称）

- Root / 阶段 6 产品终态；R-009-X closed；F-006 外部采用。
- `/vision-audit` 写盘全路径 e2e。

## 0.9.1 - 2026-07-28

Skills **consumer** patch：跨区目标限定引用（A0）+ 同窗口治理/愿景澄清；六 CLI runtime 对当前行为源重采。

### 协议 / Skills（A0 · GOAL-010 D-003）

- 工作区协议 **0.5.0** §2.6：短 `GOAL-*` id 不变；跨区限定引用 **Q1**（双字段）/ **Q2**（canonical 路径，**文档默认**）/ **Q3**（行内标签，**对话默认**）；禁止把工作区编号嵌进 goal id。
- 根 `AGENTS.md` / `skills/AGENTS.template.md` **0.9.2**；编排器 `00` 与原语 `01`～`05` 对齐工作区页眉与 Q2/Q3 纪律。
- `skills/core` 镜像同步 protocol / directory-layout / docs README。

### 治理面（同窗口合入）

- finding 三路径闭合与愿景门禁澄清（principles / AGENTS / 编排器）。
- Charter → VP → 工作区愿景对齐体系。

### 兼容矩阵 / 证据

- 矩阵 `candidateRevision: v0.9.1`。
- Claude Code CLI `2.1.220` `/govern` + `/audit`：2026-07-28 **runtime-verified**。
- Grok Build CLI `0.2.112` `/govern` + `/audit`：2026-07-28 **runtime-verified**（CLI 子进程 + proxy-managed key）。
- GitHub Copilot CLI `1.0.71` `/govern` + `/audit`：2026-07-28 **runtime-verified**（GitHub 月度配额耗尽时经 `COPILOT_PROVIDER_BASE_URL` BYOK 走 OpenAI-compatible 代理；宿主仍为 Copilot CLI）。
- Web parser 保持 automated-verified。
- 六 CLI 入口 coverage **ready-for-release-evidence**。

## 0.9.0 - 2026-07-24

Skills **consumer** release 候选（GOAL-019）：**核心方法论与 Skills 同级必备** + 消费方工作区骨架。

### 消费包 / install

- skills zip 内嵌 `skills/core/`（principles、workspace-protocol、overview、directory-layout、templates、精简 docs/README；**不含** tech-stack / dogfood）。
- `install.sh` / `install.ps1` **默认**将 core 安装到目标仓 `docs/architecture/`、`docs/templates/`、`docs/README.md`。
- 可选 `--init-workspace` / `-InitWorkspace`（须显式 `--workspace-slug` + `--root-slug`；只建 `workspace.md` + `goal-tree.md`，不建 Root 五件套；路径已存在则 refuse）。
- 编排器 S0 / 原语 01：空仓先 scaffold 工作区再立 Root；slug 禁止静默默认。
- AGENTS / 宿主 wrappers：architecture 必备与「不完整安装」话术；pack required 校验 core。

### 兼容矩阵 / 证据

- 矩阵 `candidateRevision: v0.9.0`。
- GitHub Copilot CLI `1.0.71` `/govern` + `/audit`：2026-07-24 **runtime-verified**。
- Grok Build CLI `0.2.111` `/govern` + `/audit`：2026-07-24 **runtime-verified**（CLI 子进程 + proxy-managed key）。
- Claude Code CLI `2.1.218` `/govern` + `/audit`：2026-07-24 **runtime-verified**。
- Web parser 保持 automated-verified。
- 六 CLI 入口 coverage **ready-for-release-evidence**（正式 annotated tag 前置条件）。

### 治理

- GOAL-019 有界关门（D-003～D-007；A-001 independent + A-002 self）。

## 0.8.0 - 2026-07-22

Skills **consumer** release（安装包与宿主入口；**不**要求 Web 产品功能完成）。

- Tag 发布路径：`.github/workflows/skills-pack-release.yml` 在 annotated `v*` 上 pack 后，经 Environment `release` 与硬 `release_evidence --mode release` 门禁，自动 `gh release create` 并挂 skills zip / sha256 / evidence。
- Skills 消费 zip 打包入口：`scripts/pack_skills_release.py`；消费/维护者文档见 `skills/README.md`、根 `README.md`、`docs/releases/README.md`。
- 兼容矩阵 `candidateRevision: v0.8.0`；Claude Code / Grok Build / Copilot CLI 的 `/govern` 与 `/audit` 六单元以 2026-07-22 机读 runtime evidence 重新验证；Web parser 保持 automated-verified（CI/parser 检查，非产品终态）。
- 工作区协议与 Skills 适配（GOAL-010）、Release 打包与自动发版路径（GOAL-018）纳入本 skills 发布面。

## 0.7.0 - 2026-07-20

- 完成 Skills 消费适配器兼容矩阵、GitHub Copilot CLI runtime replay、Web parser CI replay 与 release evidence 链路。
- 以 annotated `v0.7.0` tag、clean candidate commit 和内部 checks 绑定可追溯候选证据。
