---
id: A-010
goal: GOAL-021-framework-boundaries
doc: audit
source: independent
date: 2026-12-18
scope: S7 正式发行、消费核验与关门准备
verdict: pass
title: S7 正式发行独立审计
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
auditor: Grok Build / grok-4.7 / xhigh
---

# S7 正式发行独立审计

配置来源为仓库根 `.goal-governance.json` 的 `independent_audit`（grok / grok-4.7 / xhigh）。本意见覆盖 D-006 / D-007 的 S7：正式发行、下载与镜像身份、#47，以及据此能否进入关门。S0～S3 按 D-006 的书面验收保留，不重开。S5～S6 以 A-007 与 A-008 为准，不重复判定候选。

## 范围与区间

当前工作区 `workspace-002-methodology-skills-feedback`，目标 `GOAL-021-framework-boundaries`，父级为同区 Root。对照 D-001、D-005、D-006、D-007、E-012 与 A-009。发行对象是 annotated `v0.17.0`；台账在该标签之后的收据提交 `b0ce7ee`，该提交只改本目标决策索引、执行索引、E-012、审计索引和 A-009。保证等级 L0。

## 成果（有证据）

| 主张 | 本审计核对 |
|---|---|
| PR、双平台 CI、main、annotated tag | [PR #49](https://github.com/magicvr/goal-governance/pull/49) 已合并。head `e6114119691083b32029d4aa73a6b1c91a8b6ee5`，merge `76a6dd47efaae2da79f3825de02a4c191e0abff0`，树 `6632658d1f4402c3133fb47d0b25b287a7385de3`。run `50100815960` 与 main run `50101524664` 的 `contract-and-report`、`windows-install-surface` 均为 success。annotated tag object `f3ceae659cef832251dd92fe32d22fd8c9981aa3` 指向该 merge；`git ls-remote` 与本地一致 |
| 受保护发行 | tag run `50102072163` 的 pack 与 Publish GitHub Release (gated) 均为 success。deployment `8638581432` 的 environment 为 `release`，sha 为上述 merge。审批接口两条均为 magicvr / `skipped`、comment 为空；环境 `can_admins_bypass` 为 true。工作流在标签上仍有 `environment: release`。这与 E-012、A-009 的披露一致，不能当成一次已记录的人工批准点击 |
| 九项资产与确定性发行证据 | Release `v0.17.0` 非 draft、非 prerelease，九项资产的 GitHub digest 与 E-012 的 SHA-256 一致。本审计重新下载 `release-evidence.json` 与 `compatibility-report.json`，本地 SHA-256 分别为 `444151578e1c2036bcfc89d2ae9179f140e9967c353137903e5e45234430d03b`、`630e74fe203854efe06a9f5f1e21401476431473ef363fc4dbcb6aef59216705`。证据写明 `checksPassed=true`、`releaseStatus=release-candidate`、协议 `0.1.0`、commit 与 tag object 同上，工作树 clean |
| B 的发行依据 | 发行报告覆盖 claude、grok、copilot、codex 四家各 4 个入口，状态均为 `source-checked`，`uncovered` 为空，mirror passed。矩阵两个 delivery channel 的 `evidenceLevels` 只有 L1、L2。标签上的 pack 工作流不含 `capture_runtime_evidence`。未把历史 `docs/releases/runtime/` 读成 v0.17.0 的实测 |
| A 的现行表面 | 在 `v0.17.0` 的 `docs/architecture`、`skills`、`mcp`、`docs/templates`、`docs/contracts`、`docs/vision`、`AGENTS.md`、`CHANGELOG.md`、`.github` 中检索 `UI-01`～`UI-06`，无匹配。P-004、AD 与「MCP 不代宿主执行」仍在 principles |
| 镜像身份 | 匿名拉取 `ghcr.io/magicvr/goal-governance-mcp-server:0.17.0` 的 manifest，`Docker-Content-Digest` 为 `sha256:9a1290681125063214fa104639fa3f47dff92d9ed0fb0d2884b346446a43d487`，与 E-012 一致。本审计没有重跑容器 stdio |
| #47 / #48 | #47 为 CLOSED / COMPLETED，评论 `7812960230` 指向 PR #49 与 v0.17.0，并写明未逐一实测各宿主 AI 行为。#48 仍为 OPEN |

隔离安装与升级只见 E-012 的结果摘录。本审计用资产摘要和镜像摘要核对了发行身份，没有重跑那两次本地安装。

## 对照成功标准

S7 退出条件中的 PR、双平台 CI、main、annotated tag、走 `release` 环境的发行、九项资产、镜像摘要和 #47 关闭，均有上表可重复核对的证据。审批原值是 skipped，台账没有把它写成人工点击。关门仍要等本意见被 `/govern` 响应；本意见不改 `status`。Root R3 与 VP-002 的长期退出不由本目标代替。

## 目标漂移对照

| 父级 | 原始承诺与授权变更 | 当前范围 | 实际证据 | 结论 |
|---|---|---|---|---|
| Root D-008 / R3：按真实反馈持续修正协议与 Skills；退出挂起，Root 与 VP-002 保持 active。VP-002 意图是同一愿景下的可安装、可审计修正，不要求永远修完 | D-001 只授权比较与建议。D-005 撤除问询停机契约，并曾要求 Codex 与 Grok 逐版实测。D-006 书面把同一目标扩为 A、B 的修订、验证、审计和发布，取消全部宿主的固定逐版实测，接受较晚发现回归，排除 #48 | S0～S6 已标完成。S7 进行中。status 仍为 active。无 progress 百分比 | v0.17.0 的现行表面已去掉 UI 契约，发行报告只覆盖安装源，九项资产与镜像摘要可核对，#47 已关，#48 未动 | 本 scope 对齐。这是 R3 的一次已授权反馈闭环，不承担 Root 长期演进。父级子目标表仍用研究标题，权威范围在 D-006，不改变本目标交付 |

本结论覆盖本目标的 S7 与关门准备，不宣布 Root 或 VP 可关门。

## 信息项

| ID | 核对 |
|---|---|
| I-001～I-006 | 研究、定界和候选阶段已记 verified。I-003、I-004 仍只证明研究结论；I-006 只覆盖工程候选。本次不用它们代替 S7 |
| I-007 | 最晚阶段为 S7，影响关门。工作流、九资产、镜像摘要和 #47 已由上表复核，可以维持 verified。skipped 已按原值保留。本地安装摘录未在本审计重跑，不把 I-007 降回 open |

无共享资料固定引用。资产与镜像通过 Release 和 GHCR 的公开标识核对，没有把资料目录当成证据。

## Findings

无。

## 必改项汇总

无开放 required。无 recommended。

## 与既有意见的异同

A-001～A-005 限于研究阶段，开放 required 为 0。A-006 与 A-007 判定候选成立，并明确不放行 tag、Release 或关门；A-008 响应了 A-007 的两项 recommended。A-009 对同一 S7 事实给出 self/pass，并写明退出仍需独立意见。本意见与 A-009 同向，不改写其原文。无 verdict 冲突，无必改互否。

## 结论与建议

verdict：**pass**。S7 的授权变更、正式发行身份、确定性验证和 #47 关闭可以核对。开放必改为零。

建议 `/govern`：响应 A-010。若接受本意见，可将 S7 标为完成，并按关门协议处理本目标；Root R3 与 VP-002 保持 active，#48 不纳入。

## 声明

本意见不修改 status、检查点、progress 或 goal-tree。响应与放行由 `/govern` 处理。L0 入口分离，不是第三方鉴证。
