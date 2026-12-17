---
id: GOAL-022-open-issue-continuity
title: 目标与议题的显式引用及按需上下文召回研究
status: done
parent: GOAL-001-methodology-skills-feedback-evolution
created: 2026-12-18
updated: 2026-12-18
version: 0.2.9
---

# 目标与议题的显式引用及按需上下文召回研究

**v0.18.0 已交付，目标已结项** · [作者放行](01-decision/D-007-release.md) · [授权及工程计划](01-decision/D-005-implementation.md) · [研究入口](attachments/README.md) · [信息需求](01-decision.md) · [审计](03-audit.md)

从已知目标出发，读者能沿引用取得相关议题吗？如果其中一个问题需要另一议题的背景，读者能继续按需取材，并在足以回答当前问题时停下吗？以 [#48](https://github.com/magicvr/goal-governance/issues/48) 为原始提问，结合 v0.17.0 落实仓内议题存储、单向引用和按需召回。

## 父级贡献

[Root R3](../GOAL-001-methodology-skills-feedback-evolution/00-meta.md) 按 [D-008](../GOAL-001-methodology-skills-feedback-evolution/01-decision/D-008-long-running-governance.md) 持续接收实战反馈。本题将消费反馈落实为可分发的通用约定及验证。其他反馈与上层退出由 Root 承接。GOAL-021 已结项，本题独立立项。

## 成功标准

作者已验收 N1～N3 的设计。工程交付已通过 S4～S6 复核。

- [x] N1 目标指向议题。在目标元数据示例中给出引用位置，读者能沿它定位相关问题，并说明它跟目标有什么关系。
- [x] N2 议题指向议题。给出独立议题甲元数据中可跟随的引用，读者能从甲取得另一议题乙中解释当前问题的内容。两题可独立存在，无须为乙立项。
- [x] N3 按需召回。用具体问题说明何时停在甲、何时读乙，区分背景、历史意见与可据以行动的正式依据。引用失效、权限或版本不足时说清能确认的范围。

交付完整协议草案，含存储、引用、职责边界与可复用示例，保留反例、异议、成本和未测边界。无链接发现、反向枚举、主动更新识别和结项余项盘点已移出验收，原标准见 [D-001](01-decision/D-001-scope.md) 和 [D-003 对照](01-decision/D-003-scope.md)。

## 纲领路线图

| 阶段 | 范围及退出证据 | 当前 |
|---|---|---|
| S0 立项与共同准备 | 原 C1～C5 的问题、材料与交稿位置，作者审阅并授权 | 已验收，见 [D-002](01-decision/D-002-research.md) |
| S1 案例与问题核对 | 核齐三稿及后续澄清，说明两案对 N1～N3 各能证明什么，保留异议及未知 | 已验收，见 [A-004](03-audit/A-004-discussion.md) |
| S2 有界设计研究 | 对照现状，设计独立存储和单向元数据引用，走查两种方向、读取边界与失败点，分列实证及示范 | 已完成，[走查记录](02-execution/E-007-design.md) |
| S3 协议草案呈审 | 按 N1～N3 交付完整草案、示例、兼容边界和代价 | 已验收，见 [D-005](01-decision/D-005-implementation.md) |
| S4 工程候选与自审 | 正式约定覆盖 N1～N3，验证分发、隔离、兼容和消费边界，self 通过 | [A-006](03-audit/A-006-candidate.md) self pass，已验收 |
| S5 交叉审计 | 独立意见落盘，响应全部相关意见并合法闭合必改 | [A-007](03-audit/A-007-s5-independent.md) pass，[A-008](03-audit/A-008-response.md) 已响应，作者已验收 |
| S6 正式交付及关门 | 验证正式发行，回复并关闭 #48，核对验收及关门审计 | [已发行并关闭 #48](02-execution/E-014-release.md)，[关门通过](03-audit/A-011-close.md) |

[D-008](01-decision/D-008-close.md) 记录验收及结项。
