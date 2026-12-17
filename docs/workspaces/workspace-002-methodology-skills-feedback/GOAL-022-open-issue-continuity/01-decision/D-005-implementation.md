---
id: D-005
goal: GOAL-022-open-issue-continuity
doc: decision
title: D-005 · 验收协议草案并授权最小实施
status: active
parent: GOAL-022-open-issue-continuity
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
---

# D-005 · 验收协议草案并授权最小实施

2026-12-18，作者在本仓 /govern 指定 dev@4f198f51e7accc4256489240426fd350b6c07ae4 的[首席顾问综合意见](../attachments/c1/reply-2.md)，直接书面授权如下。

> 作者同意该综合意见及拟实施方向，正式验收当前协议草案，并授权按该意见推进最小必要的正式实施。
>
> 请按现行治理协议完成授权登记、必要的路线图调整及工程实施，在工程候选与自审完成、具备独立交叉审计条件时停机呈审。

作者验收 [v0.1.0 草案](../attachments/issue-protocol-draft.md)及 S2、S3 成果。N1～N3 在设计范围通过，I-007 verified。[2 号复核](../attachments/c2/reply-2.md)和首席综合均保留为研究输入。两位均无前置必改，2 号撤回四列表主张。A-001～005 无遗留必改。

## GD-03 变更与工程计划

[立项](D-001-scope.md)经 [D-003](D-003-scope.md) 收缩、[D-004](D-004-design.md) 限至设计。原 S3 后待验收及关门，现承接同一问题的正式实现，关门移至工程验证、交叉审计及获准交付之后。保留 [4f198f5 当前基线](https://github.com/magicvr/goal-governance/blob/4f198f51e7accc4256489240426fd350b6c07ae4/docs/workspaces/workspace-002-methodology-skills-feedback/GOAL-022-open-issue-continuity/00-meta.md)。[Root R3](../../GOAL-001-methodology-skills-feedback-evolution/01-decision/D-008-long-running-governance.md) 的消费反馈由方案判断延伸至工程候选。上层边界及进度不变，消费仓自定业务协作。

- S4 按 R-1～4 在治理指南集中规定独立存储、可选单向引用、字段扩展、用途及按需读取，在目标模板留入口，按 canonical 白名单 stage。普通议题维护沿用项目权限。保留既有授权、资料边界和信息及审计要求。无需新解析服务、自动扫描、宿主指令副本或协作流程。
- S4 按 E-1～5 验证项目文件保护、两种包与镜像隔离、根与路径边界、现有契约和分发，按风险补打包保护及回归。E-6 留真实使用反馈，不要求逐版 AI 实测。协议兼容按实际验证判定。候选以 Git 提交标识，不签发版本。
- 正式协议变更采用 **cross**。本轮完成 self 后停机，配置为 grok / grok-4.7 / xhigh。S5 独立审计须另获放行，入口仅 `/audit workspace-002 goal-022`，按 P-003/P-004 响应后再判断门禁。
- R-5 留 S6。在获准且有正式发行证据后回复 #48，链接版本、协议和实际交付，说明发现、主动更新、反查、全局余项、外部同步和具体协作均未内置，再按 completed 关闭。另办关门审计及验收。本轮不派审、不合并发行、不处置 Issue、不关门。
