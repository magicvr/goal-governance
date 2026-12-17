---
id: GOAL-022-open-issue-continuity
doc: decision
title: 决策与信息需求 · GOAL-022
status: active
parent: GOAL-001-methodology-skills-feedback-evolution
created: 2026-12-18
updated: 2026-12-18
version: 0.2.8
---

# 决策与信息需求 · GOAL-022

[D-001 · 立项授权、父级贡献与研究边界](01-decision/D-001-scope.md)（2026-12-18）

[D-002 · 验收 S0，放行 S1 首轮独立研究](01-decision/D-002-research.md)（2026-12-18）

[D-003 · 按作者澄清收缩范围及验收](01-decision/D-003-scope.md)（2026-12-18）

[D-004 · 验收 S1，限定设计研究及协议草案呈审](01-decision/D-004-design.md)（2026-12-18）

[D-005 · 验收协议草案并授权最小实施](01-decision/D-005-implementation.md)（2026-12-18）

[D-006 · 验收 S4 并授权 S5 独立交叉审计](01-decision/D-006-cross.md)（2026-12-18）

[D-007 · 验收 S5 并授权正式发行、反馈及关门](01-decision/D-007-release.md)（2026-12-18）

[D-008 · 依据连续授权完成验收及结项](01-decision/D-008-close.md)（2026-12-18）

## 信息需求

| ID | 问题 | 级别 | 影响门禁 | 最晚需要阶段 | 验证或收集动作 | 状态 | 延期或复核 | 证据或结论 |
|---|---|---|---|---|---|---|---|---|
| I-001 | 原始需求、两案和正式框架对应哪些版本？ | required | 准备呈审 | S0 呈审前 | 对照 GitHub、正式标签、dev 与案例出处 | verified | 来源更新时另比差异 | [材料与取样](attachments/sources.md)，仅核来源 |
| I-002 | 作者是否接受准备包，放行哪些研究和归档操作？ | required | 开研及个人写入 | 进入 S1 前 | 核作者书面指令、版本及各人权限 | verified | 授权或基线条件变化时复核 | [D-002](01-decision/D-002-research.md) 验收 886092d，允许各自在本人目录归档、提交和推送首轮研究意见 |
| I-003 | 两案的亲历、自述、研究推断和决定各有何证据？三方依据是否齐备？ | required | 案例归纳 | S1 退出前 | 按原件及版本核对各方输入、缺件、更正与效力 | verified | 新原件或更正影响依据时复核 | [E-005](02-execution/E-005-scope.md) 核齐三稿、澄清及两案证据分级，[E-006](02-execution/E-006-discussion.md) 补核三方回应，仅确认取材范围 |
| I-004 | 已知目标与已知议题各自的引用能否带读者到所指问题？ | required | N1、N2 引用可用性 | S2 退出前 | 分别从目标和议题元数据示例跟随，核对落点与关系，分列实证和演示 | verified | 出处迁移或关系不明时 | [E-007](02-execution/E-007-design.md) 核对元数据与跨文件路径示例，未实测交接 |
| I-005 | 沿引用取得的内容何时足够回答当前问题？ | required | N3 召回边界 | S2 退出前 | 对照只读一处与继续读取的情形，核旧稿效力、缺权及失效时的可答范围 | verified | 所问事项或所依版本变化时 | [草案 §3～4](attachments/issue-protocol-draft.md) 读取与停止边界，缺权为推演 |
| I-006 | 现有办法是否足够，若失效，补救的代价由谁承担？ | required | 建议与验收 | S3 呈审前 | 对照 N1～N3、反例及三方意见，比较写入引用、理解和修复的代价 | verified | 出现影响判断的反例时 | [E-007](02-execution/E-007-design.md) 及草案 §5 比较替代做法和成本 |
| I-007 | 作者是否验收研究成果，如何处置草案？ | required | S3 验收及关门 | S3 退出前 | 核对作者对呈审版本的明确意见与授权范围 | verified | 授权变化时 | [D-005](01-decision/D-005-implementation.md) 作者验收草案并授权实施 |
| I-008 | 消费文件是否保留，生产资料是否隔离？ | required | 候选隔离 | S4 退出前 | 安装升级、回滚、适用卸载、镜像与两包核验 | verified | 受管面变化时 | [E-009](02-execution/E-009-candidate.md) 双根保留与两包隔离 |
| I-009 | 引用边界与协议兼容性如何？ | required | 候选兼容 | S4 退出前 | 核语法示例、路径、扩展字段、分发与 0.1.0 | verified | 消费方式变化时 | [E-009](02-execution/E-009-candidate.md) 文档约定、示例及 0.1.0 兼容 |
| I-010 | 是否放行独立审计？ | required | S5 进入 | 派发前 | 核作者后续明确指令 | verified | 授权变化时复核 | [D-006](01-decision/D-006-cross.md) 作者验收 S4 并授权 S5 |
| I-011 | S5 是否验收并获 S6 授权？ | required | 进入 S6 | 发行前 | 对照作者书面指令与提交 | verified | 授权变更时 | [D-007](01-decision/D-007-release.md) |
| I-012 | 正式版本、资产及消费路径是否一致可用？ | required | 反馈及关门 | 回复 #48 前 | 核 tag、严格证据、下载件、安装、升级及镜像 | verified | 版本或资产变化时 | [E-014](02-execution/E-014-release.md) 正式下载及消费验证 |
| I-013 | #48 是否按边界回复并完成关闭？ | required | 关门 | 结项前 | 回读评论及状态原因 | verified | Issue 变化时 | [E-014](02-execution/E-014-release.md) 已回复并核实 completed |

I-004～I-006 按 [D-003](01-decision/D-003-scope.md) 收缩，原问题及状态可查该决定中的历史版本。[D-004](01-decision/D-004-design.md) 进一步限定为设计研究，验证结论不延伸到工具运行。新增有界实验、证据冲突或接受残余按 P-004 处理。
