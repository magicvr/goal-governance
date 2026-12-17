---
id: D-007
goal: GOAL-021-framework-boundaries
doc: decision
title: A、B 的工程方案与验收安排
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-17
updated: 2026-12-17
version: 0.1.0
---

# A、B 的工程方案与验收安排

D-006 授权下选择 v0.17.0 作为候选。发行契约与交互行为改变，目标文件协议字段仍兼容 0.1.0。先修改 canonical，分项验证后合并发行。适用 cross，项目 .goal-governance.json 指定 Grok Build CLI / grok-4.7 / xhigh，以干净会话和 AD 命令派发。研究顾问和 A-005 不替代工程独立审计。

| 范围 | 实施及验证 |
|---|---|
| A | 从 P-004、模板、手维提示词、四宿主入口、本仓副本、MCP 指引删除 UI 契约和转述。检查安装及升级后产物，核对未授权动作仍受 P-004、P-005、GD、审计及用户明确指令约束。保留 AD、审计完整性和独立写入边界 |
| B | 让矩阵描述四家安装源和入口，报告实查文件与协议，发行不再取决于 L3。撤除 pack 检查及测试对旧证据的读取。保留专项证据校验。隔离副本不带运行档案，使用本地 annotated 候选标签全跑 strict。反测入口破损、协议错、镜像漂移、虚假报告及不一致资产 |
| 综合 | stage 与 --check，文档、Skills、脚本回归、安装升级、MCP stdio 与容器、发行预演。验收 A、B 后执行 cross 并闭合适用意见。经 dev PR 与 CI、main 和标签走受保护的 release，人工审批由维护者操作。核对九项资产、摘要、Core 子集、下载消费安装升级及 GHCR 对应版本，按交付事实回应 #47。完成 S7 审计后依协议验收 |

涉及 D-005 的旧实测计数、两目标安排和旧运行记录仅作历史依据。无条件实测承诺、等价替代机制和 #48 不纳入验收。
