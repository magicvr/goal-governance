---
id: E-007
goal: GOAL-022-open-issue-continuity
doc: execution
title: E-007 · 走查两种引用并提交协议草案呈审
status: active
parent: GOAL-022-open-issue-continuity
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
---

# E-007 · 走查两种引用并提交协议草案呈审

在 S1 检查点 7409ea2 后，依 [D-004](../01-decision/D-004-design.md) 形成[协议草案](../attachments/issue-protocol-draft.md)。本轮只读对照 v0.17.0 及 a4a5599。架构、模板、Skills 和文档测试在两版间无差异。

| 信息 | 实际核对及其边界 |
|---|---|
| I-004，N1、N2 | [前案](../../GOAL-021-framework-boundaries/00-meta.md)裸编号需另找地址，[本题](../00-meta.md)原帖链接可直达。抽取草案 §3 的三个 YAML 样例，分别核对目标指向甲、甲指向乙、乙省略字段，及目标同时指向两题的写法。示例路径在 docs 与 governance 两个根下分别拼接，月份不同仍能定位同一组相对入口。只在文档示例内核对，未创建实体或运行消费者。 |
| I-005，N3 | 按问题走查，交回位置到甲即可，已读依据继续读乙，推送权回到授权。模拟乙无权时仅答交回位置。对照[两案](../attachments/sources.md)的实际回读和前案 D-005 到 D-006 改判，验证历史意见不单独决定现行效力。只读原帖、断链和环路按推演保留。 |
| I-006，维护成本 | 对照[助手](../attachments/r/reply-1.md)、[2 号](../attachments/c2/reply-1.md)及[1 号](../attachments/c1/reply-1.md)。正文链接可用但位置不定，四列表可解释用途但与新字段并存会重复维护。选择单处可选路径和按需说明，写入者承担定位，迁移者修复路径，读者核依据。长行和移动成本仍在，未量化节省。 |

[工作区规则](../../../../architecture/workspace-protocol.md)的工作区元数据表中可查 plan_refs 的逗号分隔写法。[文档测试解析函数](../../../../../docs/tests/test_workspace_protocol.py) parse_frontmatter 按行切首个冒号，单行可作为一个字符串保留。[安装映射](../../../../../skills/render_managed.py) 的 trees 未列议题目录。两处为静态核对，不能推断所有工具均保留字段或安装升级、卸载安全。若另获实施授权，才需核实兼容性。以上三项仅在设计研究范围 verified。

草案保留通用文档字段并明确效力，未建立议题生命周期。进入 S3 仅呈审，作者是否采纳仍待确认。
