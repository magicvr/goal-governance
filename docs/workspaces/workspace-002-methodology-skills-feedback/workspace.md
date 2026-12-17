---
id: workspace-002-methodology-skills-feedback
title: 方法论与 Skills 反馈演进工作区
status: active
root_goal: GOAL-001-methodology-skills-feedback-evolution
canonical_scope: docs/workspaces/workspace-002-methodology-skills-feedback/
shared_materials_catalog: docs/shared-materials/
vision_role: delivery
plan_refs: VP-002-methodology-skills-feedback-evolution
primary_plan: VP-002-methodology-skills-feedback-evolution
created: 2026-07-31
updated: 2026-12-18
version: 0.6.27
---

# 工作区上下文 · 方法论与 Skills 反馈演进

当前 [GOAL-022](GOAL-022-open-issue-continuity/00-meta.md) 在 Root R3 下独立承接 #48。[共同研究入口](GOAL-022-open-issue-continuity/attachments/README.md)已收齐两份复核，S3 草案已验收，S4 已验收，S5 交叉审计已验收，S6 已发行 v0.18.0 并关闭 #48，待关门独审与响应。下一编号 GOAL-023。

最近完成的 [GOAL-021](GOAL-021-framework-boundaries/00-meta.md) 已随 v0.17.0 交付两项修订，S0～S7 全部完成。[共同研究入口](GOAL-021-framework-boundaries/attachments/README.md)与[正式发行记录](GOAL-021-framework-boundaries/02-execution/E-012-release.md)可分别查阅。

此前完成的 [GOAL-020](GOAL-020-goal-drift-detection/00-meta.md) 交付了父子目标漂移防护及 v0.16.0 正式资产验收。D-002/E-006 结项，指定 Grok S3/S4 独立意见 pass，全部 finding 已响应。Root/R3/VP 长期 active，状态以目标 meta 和 goal-tree 为准。

前次完成：[GOAL-019-independent-audit-lifecycle](GOAL-019-independent-audit-lifecycle/00-meta.md)，正式独立审计与探索子代理的运行边界修正及v0.15.1发布。D-003/E-010关门，A-003/A-006指定Grok独立审计pass，A-007响应全部意见，开放required/recommended0；PR #43/main双平台CI、正式九资产/安装与GHCR验收均通过。工作区继续长期反馈治理，GOAL-020已立项；状态仍以目标meta与goal-tree为准。

本工作区承载 **VP-002** 的交付：以真实项目 / 消费方使用中发现的问题为触发，持续修正核心方法论与 Skills。`goal-tree.md` 与所有 `GOAL-*` 文件夹直接位于本目录；它们是本工作区唯一的目标状态真相。

**奠基封存区**见 [workspace-001-goal-governance](../workspace-001-goal-governance/workspace.md)（`vision_role: primary`，Root done）。本区为 **delivery**，不替代 monorepo primary 身份。

## 绑定

| 字段 | 当前值 | 说明 |
|------|--------|------|
| 工作区 ID | `workspace-002-methodology-skills-feedback` | 共享资料引用的 `workspace_id` 必须一致。 |
| Root Goal | `GOAL-001-methodology-skills-feedback-evolution` | `parent: null`。 |
| canonical 范围 | `docs/workspaces/workspace-002-methodology-skills-feedback/` | 本区唯一目标状态范围。 |
| 共享资料目录 | `docs/shared-materials/` | 工作区外的共同资料根；不保存目标状态。 |
| 愿景角色 | `delivery` | monorepo primary 仍为 workspace-001；本区交付 VP-002。 |
| 规划对齐 | `VP-002-methodology-skills-feedback-evolution` | `primary_plan`；`vision_ref` 须匹配 Charter `vision-goal-governance@0.2.0`。 |
| 工作区 status | `active` | 2026-07-31 scaffold + Root 立项。 |

## 愿景对齐

完整治理下仓库**必有**唯一 [docs/vision/](../../vision/) Charter。本工作区通过必填 `plan_refs` / `primary_plan` 对齐 [VP-002](../../vision/plans/VP-002-methodology-skills-feedback-evolution.md)；VP 再对齐 Charter `vision-goal-governance@0.2.0`。细则见 [vision/alignment.md](../../vision/alignment.md) 与 P-006。
**不要**在本文件维护 progress% 或把愿景目录当作第二套目标树。

## 固定共享资料引用

> `shared-materials/index.json` 只能提供候选路径与摘要。缺 `material_id`、`source`、`version`、64 位十六进制 `sha256` 或匹配 `workspace_id` 的行无效，不能作为事实、证据或跨工作区上下文来源。

| reference_id | workspace_id | material_id | source | version | sha256 | purpose | local_record | status |
|--------------|--------------|-------------|--------|---------|--------|---------|--------------|--------|

## 边界

- 目标仅能由本工作区内的五件套和 `goal-tree.md` 表达；禁止跨区 `parent`。
- **禁止**把 [workspace-001](../workspace-001-goal-governance/) 已 done Root 下的编号或状态当作本区真相。
- 跨区提及目标：文档默认 **Q2** 路径，对话默认 **Q3** 标签。
- 共享资料只按固定版本和哈希引用；内容须用户确认才可成事实或证据。
- 本区不把本仓 Web 产品终态作为成功条件（人类 UI 见 **VP-003**）；GOAL-004 只承接冻结资产退役和 producer 边界验证，不激活 VP-003。

## 备注

- **2026-11-03 S1 冻结**：GOAL-017 D-003 冻结按需加载/升级兼容与 v0.14.0 候选发布方案；S1 完成、S2 进行中，active / 25%；Root/VP-002 保持 active。

- **2026-11-03 恢复**：GOAL-017 Q-001 已答，independent provider = Grok Build CLI（Grok 4.7 / xhigh）；active / 0%，S1 继续；Root/VP-002 保持 active。

- **2026-11-03**：新建 [GOAL-017-on-demand-governance-context](GOAL-017-on-demand-governance-context/00-meta.md)，承接消费仓规则常驻开销反馈及一次 CI 新资产发布；S1～S4 0/4，blocked / 0%（Q-001 待本会话指定 cross independent provider）。尚未实施；Root/VP-002 保持 active，下一编号 GOAL-018。

- 开区：用户 2026-07-31 `/govern` 确认 slug、Root、首子目标（Codex Skills 入口）与 `delivery` 角色。
- VP-002 原「0 区空转」自本区 scaffold 起结束；`lead_workspace` 指向本区。
- **长期持续治理（2026-08-08，D-008）**：用户确认本区与 VP-002 为长期持续治理项目，暂不关门——Root/VP-002 保持 `active`；R3 转为「持续闭环与长期演进」；退出判据挂起（核对结论留档于 Root 01-decision D-008）；新工作按反馈随时立项（GOAL-002～009 已 done；GOAL-009 承接第三批反馈并于 2026-10-01 关门，不包含正式发布；下一编号 GOAL-010）。
- **2026-10-26**：GOAL-010～GOAL-015 已 done（v0.13.4～v0.13.7 均已发布并验收）；用户 `/govern` 要求新建子目标解决 issue #34 并发布新版本 → 创建 [GOAL-016-charter-version-decoupling](GOAL-016-charter-version-decoupling/00-meta.md)。S1～S4 已完成（cross 审计开放 required 0）；**v0.13.8 已正式发布并完成 9 项资产验收，issue #34 已关闭**；用户 Q-008 确认关门，D-004 将 GOAL-016 标为 **done / 100%（S1～S5 5/5）**；开放 required 0，R-016-001 为下一 patch recommended。当前下一编号 **GOAL-017**。
