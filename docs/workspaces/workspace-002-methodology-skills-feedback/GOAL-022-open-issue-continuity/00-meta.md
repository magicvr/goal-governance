---
id: GOAL-022-open-issue-continuity
title: 目标与议题的显式引用及按需上下文召回研究
status: active
parent: GOAL-001-methodology-skills-feedback-evolution
created: 2026-12-18
updated: 2026-12-18
version: 0.2.2
---

# 目标与议题的显式引用及按需上下文召回研究

**S3 [协议草案呈审](attachments/issue-protocol-draft.md)，待作者审阅。** [设计授权 D-004](01-decision/D-004-design.md) · [共同研究入口](attachments/README.md) · [信息需求](01-decision.md) · [自审](03-audit.md)

从已知目标出发，读者能沿引用取得相关议题吗？如果其中一个问题需要另一议题的背景，读者能继续按需取材，并在足以回答当前问题时停下吗？以 [#48](https://github.com/magicvr/goal-governance/issues/48) 为原始提问，结合 v0.17.0 提出独立存储和显式单向引用的轻量协议草案。

## 父级贡献

[Root R3](../GOAL-001-methodology-skills-feedback-evolution/00-meta.md) 按 [D-008](../GOAL-001-methodology-skills-feedback-evolution/01-decision/D-008-long-running-governance.md) 持续接收实战反馈。本题为是否值得长期维护一项改动提供可复核的判断依据。安装、发行、其他反馈与上层退出仍由 Root 承接。GOAL-021 已结项，本题独立立项。

## 成功标准

草案已覆盖以下三项，勾选留待作者验收。

- [ ] N1 目标指向议题。在目标元数据示例中给出引用位置，读者能沿它定位相关问题，并说明它跟目标有什么关系。
- [ ] N2 议题指向议题。给出独立议题甲元数据中可跟随的引用，读者能从甲取得另一议题乙中解释当前问题的内容。两题可独立存在，无须为乙立项。
- [ ] N3 按需召回。用具体问题说明何时停在甲、何时读乙，区分背景、历史意见与可据以行动的正式依据。引用失效、权限或版本不足时说清能确认的范围。

交付完整协议草案，含存储、引用、职责边界与可复用示例，保留反例、异议、成本和未测边界。无链接发现、反向枚举、主动更新识别和结项余项盘点已移出验收，原标准见 [D-001](01-decision/D-001-scope.md) 和 [D-003 对照](01-decision/D-003-scope.md)。

## 纲领路线图

| 阶段 | 范围及退出证据 | 当前 |
|---|---|---|
| S0 立项与共同准备 | 原 C1～C5 的问题、材料与交稿位置，作者审阅并授权 | 已验收，见 [D-002](01-decision/D-002-research.md) |
| S1 案例与问题核对 | 核齐三稿及后续澄清，说明两案对 N1～N3 各能证明什么，保留异议及未知 | 已验收，见 [A-004](03-audit/A-004-discussion.md) |
| S2 有界设计研究 | 对照现状，设计独立存储和单向元数据引用，走查两种方向、读取边界与失败点，分列实证及示范 | 已完成，[走查记录](02-execution/E-007-design.md) |
| S3 协议草案呈审 | 按 N1～N3 交付完整草案、示例、兼容边界和代价，待作者审阅、验收与关门审计 | 草案已呈审，待作者审阅 |

范围止于设计研究与呈审。框架修改、工程、发行和 Issue 处置均未授权。
