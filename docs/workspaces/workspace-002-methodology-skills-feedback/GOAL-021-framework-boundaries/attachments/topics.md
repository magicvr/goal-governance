---
title: 初始议题与原始材料
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-17
updated: 2026-12-17
version: 0.1.0
---

# 初始议题与原始材料

[返回共同入口](README.md) · [立项时的 dev 树](https://github.com/magicvr/goal-governance/tree/d74ec3e4118f04873999eed06a5e0d033f949900)。下列仓内相对链接方便浏览，复核历史时在该提交读取同路径。

## A · 强制停机等待契约是否值得保留

[消费仓 Issue #47 原文](https://github.com/magicvr/goal-governance/issues/47)（2026-12-17，更新于 02:32:11 UTC）报告普通反馈可能被当作阻断式待答。原建议保留必要等待和已建立的阻断交互，澄清触发与恢复边界。第 7 节 A～E 是建议场景，发生频率和跨宿主成本尚待验证。

**提交后作者的新倾向**（本次委托原文）

> 作者目前倾向于直接取消 Issue #47 所涉及的框架级强制停机等待机制，而非继续增加规则来限制其副作用。

请分别考察取消、简化、原样保留。框架、宿主与用户各掌握什么决定权？抽去停机控制后，哪些现行条款仍能保护必要裁决、授权范围、信息真实性和门禁？用同一句“按照原有授权继续”对照可选反馈与保留决定权的情形，再看空返回、部分答复及自动续跑。既找误停，也找越权继续。区分书面要求、模拟结果和真实运行。

- [P-004 §4.0 与相邻 P-003、P-005](../../../../architecture/principles.md#user-input-wait) · [操作指南](../../../../architecture/governance-guide.md) · [交互契约测试](../../../../../skills/tests/test_governance_interaction_contract.py)
- [原始需求](../../GOAL-013-audit-dispatch-and-user-input-gates/01-decision/D-001-scope-and-roadmap.md) · [等待与 CLI 契约](../../GOAL-018-host-wait-and-audit-config/01-decision/D-002-wait-and-cli-contract.md) · [运行证据边界](../../GOAL-018-host-wait-and-audit-config/02-execution/E-003-runtime-and-regression.md)

## B · 宿主支持承诺与正式发行验证

**作者本次委托原文**

> 随着实际使用逐渐集中于 Codex CLI 和 Grok Build CLI，作者目前倾向于继续保留现有四宿主 Skills 安装与适配能力，但不再将 Claude Code 和 GitHub Copilot 的真实宿主运行验证作为每次正式发行的必备条件。

作者希望强制运行验证主要面向 Codex CLI 和 Grok Build CLI。个人使用变化不能代表全体用户。逐宿主区分安装与适配、对外支持承诺、静态测试、真实运行和正式发行放行。核清现状后，比较维持现行要求、作者方向、按变更风险触发或周期抽验。哪些承诺仍有证据？何时需要补验？遗漏回归的代价由谁承担？

- [消费契约](../../../../contracts/skills-consumer-contract.json) · [兼容矩阵](../../../../contracts/skills-consumer-compatibility-matrix.json) · [运行证据结构](../../../../contracts/runtime-evidence.schema.json) · [仓库说明](../../../../../README.md)
- [采集](../../../../../scripts/capture_runtime_evidence.py) · [兼容报告](../../../../../scripts/compatibility_report.py) · [发行证据](../../../../../scripts/release_evidence.py) · [测试](../../../../../scripts/tests/test_release_evidence.py) · [工作流](../../../../../.github/workflows/skills-pack-release.yml)
- [v0.16.0 运行记录](../../GOAL-020-goal-drift-detection/02-execution/E-003-runtime-and-validation.md) · [正式验收](../../GOAL-020-goal-drift-detection/02-execution/E-005-formal-release-acceptance.md)

## 两题共用的比较方法

每个候选都回答同一组问题。保护了谁，失败时谁受损，一次规则调整需同步几处，每轮使用或发行需要多少人工介入、重试和等待？把一次迁移、持续维护和风险转移分开。列出观察区间、样本与估算假设，缺数据就标未知。两项倾向均未裁决，允许反对或分题给出不同去向。

[Issue #48](https://github.com/magicvr/goal-governance/issues/48) 讨论未立项及结项后未解议题的追踪，保留独立，不计入验收。[消费仓协作档案](https://github.com/magicvr/worId-model-modern-cultivation/blob/59bde6ae5ffcb91dff122628ec64cb4a2685a671/governance/workspaces/workspace-004-worldbuilding-method-improvement/GOAL-014-research-collaboration-and-open-issue-requirements/attachments/README.md) 仅供参考首稿分存、讨论及版本交接。历史权限已终止。
