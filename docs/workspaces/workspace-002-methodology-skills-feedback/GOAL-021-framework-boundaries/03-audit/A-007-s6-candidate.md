---
id: A-007
goal: GOAL-021-framework-boundaries
doc: audit
source: independent
date: 2026-12-18
scope: S5 一致性修订与 S6 工程候选
verdict: pass
title: S6 工程候选独立审计
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
auditor: Grok Build / grok-4.7 / xhigh
---

# S6 工程候选独立审计

配置来源为仓库根 `.goal-governance.json` 的 `independent_audit`（grok / grok-4.7 / xhigh）。本意见只覆盖 D-006 / D-007 授权下的 A、B 工程候选。S0～S3 研究结论按当时验收保留，不重开。S7 的正式 tag、受保护 Release、九项资产、#47 关单和关门不在本 scope。

## 范围与区间

当前工作区 `workspace-002-methodology-skills-feedback`，目标 `GOAL-021-framework-boundaries`，父级为同区 Root。对照基线为 D-001、D-005、D-006、D-007，以及 `44b5597` 之后至 `865a373` 的工程与记录。保证等级 L0。

## 成果（有证据）

| 主张 | 本审计核对 |
|---|---|
| A 撤除框架级宿主问询、暂停、调度控制 | `docs/architecture/`、`skills/prompts/`、`mcp/`、模板与四宿主安装源的现行文本不再含 `UI-01`～`UI-06`。`test_no_host_execution_control_in_governance_surfaces` 本轮通过。P-004 的「不得以沉默」「用户明确的停止要求」仍在 principles，交互契约测试通过 |
| B 发行不依赖真实宿主运行档案 | 矩阵 v2 的 `evidenceLevels` 仅为 L1、L2。四家 `verificationStatus` 均为 `unverified`。`compatibility_report.py` 在非 `unverified` 时拒绝放行。coverage 范围是安装源，不读取 `docs/releases/runtime/`。本轮 `compatibility_report.py --require-ready` 结果为 `ready-for-release-evidence`，`uncovered` 为空 |
| 负例与发布顺序仍受约束 | 工作流测试确认 pack/publish 不含 `capture_runtime_evidence`，证据门在镜像推送和 `gh release create` 之前，且 Environment `release` 仍在。资产测试拒绝摘要不符与重写 sidecar 后的多余成员；`verify_release_assets.py` 对 bootstrap 字节不符抛出 `bootstrap mismatch` |
| 历史记录不被改写成新证明 | `docs/releases/runtime/` 仍保留旧探针中的 `UI-01` 字样。`docs/releases/README.md` 写明这些是当时点的原始 capture，通用发行测试不读取它们 |
| 双平台预检 | 草稿 [PR #49](https://github.com/magicvr/goal-governance/pull/49) 指向 `865a373`。Actions run `50098826911` 的 `contract-and-report` 与 `windows-install-surface` 均为 SUCCESS。两 job 均执行 skills/docs/scripts 测试和 rehearsal `--run-checks`，不调用宿主运行档案 |
| 范围边界 | 远端无 `v0.17.0` tag。#47、#48 均为 OPEN。#48 未进入本目标验收 |

E-010 记录的首次会话没有正式意见，不计入完成。本文件是该次 cross 的独立意见。

## 对照成功标准

S5 退出条件与当前树一致：宿主控制义务已从所列规范面移除，治理裁决、授权、信息和审计门禁仍在；发行依据改为安装源、协议、镜像和确定性检查。S6 的「无运行档案仍能跑通检查集」由上述报告和 CI rehearsal 支持。S6 条文里的正式独立意见现已落盘，响应和开放必改清零仍待 `/govern`。S7 未开始，本意见不宣布 S6 退出或目标可关门。

## 目标漂移对照

| 父级 | 原始承诺与授权变更 | 当前范围 | 实际证据 | 结论 |
|---|---|---|---|---|
| Root D-008 / R3：持续按真实反馈修正协议与 Skills；退出挂起；长期目的仍 active | D-001 只授权比较与建议。D-005 裁决撤除问询停机契约，并曾要求 Codex 与 Grok 逐版实测。D-006 书面把同一目标扩为 A、B 的修订、验证、审计和发布，把 B 改为全部宿主都不再承担固定逐版实测，接受较晚发现回归的风险，#48 排除 | S0～S3 已验收。S4、S5 在 meta 中标为完成。S6 进行中。S7 待执行。status 仍为 active | 规范、契约、工作流和测试与 D-006 的撤除及保留项一致。未把测试通过写成已发布，未关闭 #47/#48，未改 Root 或 VP 状态 | 本 scope 对齐。这是 R3 的一次已授权反馈闭环，不承担 Root 长期演进的全部结果。未发现验收被过程里程碑替代 |

本结论不覆盖目标整体关门，也不覆盖 S7。

## 信息项

| ID | 核对 |
|---|---|
| I-001～I-005 | 研究与定界阶段已记 verified。I-003、I-004 的研究结论不证明工程运行效果或净节约，本次未拿来关闭 S6 |
| I-006 | 仍为 collecting，最晚 S6，挡住发布前。本意见认为候选检查证据已经回答「无运行档案的确定性发行验证、负例和安装源是否成立」。编排器可按本文件把该切片标为 verified。这不证明正式发行成功 |
| I-007 | collecting，最晚 S7。tag、Release、消费安装和 #47 都还没有，继续挡住关门 |

无共享资料固定引用。未把资料目录或历史 runtime 文件当作新事实。

## Findings

### F-001 · 本地隔离标签和容器日志没有入库

- 级别：recommended
- 严重度：low
- 证据：E-009 引用临时 annotated `v0.17.0`（`6c814e67`，未推送）。该对象不在本仓库，`git ls-remote` 也没有 `refs/tags/v0.17.0`。四宿主从 v0.16.0 升级到 0.17.0，以及本地镜像 `gg021-mcp:0.17.0` 的 stdio 输出，只有执行叙述，没有随附日志。
- 影响：不阻断本 scope。当前 HEAD 的双平台 rehearsal 已经跑过同一套内部检查，安装源覆盖本轮复跑通过。S7 若要复述那两次手工运行，应补原始日志。
- 复审触发：创建正式 annotated tag 之前。

### F-002 · goal-tree 叙事停在工程扩围

- 级别：recommended
- 严重度：low
- 证据：`goal-tree.md` 状态行仍为 active，与 `00-meta.md` 一致。顶部最近叙述是 2026-12-17 的 S4～S7 扩围，没有 S5 完成和 S6 进行中。
- 影响：不改变 status，不阻断候选判断。进度列保持「—」，本次没有把百分比当完成证据。
- 复审触发：下一次编排器同步树表时。

## 必改项汇总

无开放 required。

## 与既有意见的异同

A-001～A-005 各自限于研究阶段，开放 required 为 0，与本 scope 无冲突。A-006 self/pass 与本意见同向：候选成立，I-006 的独立意见当时未完成，I-007 与发布未被推定。本意见不改写 A-006。

## 结论与建议

verdict：**pass**。S5 修订和 S6 候选的授权、实现与当前可复跑证据一致。不得据此合并 main、打 tag、发布或关门。

建议 `/govern`：响应 A-007；把 I-006 限定为「候选检查已由 A-007 支持」，I-007 保持 collecting；F-001、F-002 可随 S7 准备一并处理。S6 退出还要等本意见被响应且开放必改仍为 0。

## 声明

本意见不修改 status、检查点、progress 或 goal-tree。响应与放行由 `/govern` 处理。L0 入口分离，不是第三方鉴证。
