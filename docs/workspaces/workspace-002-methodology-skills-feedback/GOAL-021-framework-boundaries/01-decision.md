---
id: GOAL-021-framework-boundaries
doc: decision
title: 决策索引 · GOAL-021
status: active
parent: GOAL-001-methodology-skills-feedback-evolution
created: 2026-12-17
updated: 2026-12-18
version: 0.1.7
---

# 决策索引 · GOAL-021

| 编号 | 日期 | 状态 | 记录 |
|---|---|---|---|
| D-001 | 2026-12-17 | accepted | [立项授权与协作边界](01-decision/D-001-scope.md) |
| D-002 | 2026-12-17 | accepted | [S0 验收与 S1 授权](01-decision/D-002-s1.md) |
| D-003 | 2026-12-17 | accepted | [验收 S1，进入 S2](01-decision/D-003-s2.md) |
| D-004 | 2026-12-17 | accepted | [作者反馈效力与讨论收束](01-decision/D-004-direction.md) |
| D-005 | 2026-12-17 | accepted | [作者正式裁决与 S3 授权](01-decision/D-005-design.md) |
| D-006 | 2026-12-17 | accepted | [验收 S0～S3，变更 B 与工程授权](01-decision/D-006-engineering.md) |
| D-007 | 2026-12-17 | accepted | [A、B 的工程方案与验收安排](01-decision/D-007-plan.md) |
| D-008 | 2026-12-18 | accepted | [依 D-006 验收交付并结项](01-decision/D-008-close.md) |

## 信息需求与阶段门禁

| ID | 级别 | 问题 | 影响门禁 | 最晚阶段 | 收集动作 | 状态 | 复核 | 证据或结论 |
|---|---|---|---|---|---|---|---|---|
| I-001 | required | 作者是否通知本人开始 | 各自开研 | S1 前 | 核对作者原话及权限 | verified | 授权变化时 | D-002 作者明确放行三人各自研究两题 |
| I-002 | required | 三份独立稿是否齐全 | 交换讨论 | S2 前 | 核对来源、版本、两题覆盖 | verified | 稿件版本变化时 | A-003 核对三稿，D-003 放行讨论 |
| I-003 | required | A 各方案留下何种保护及缺口 | A 结论 | S3 交付前 | 对照规则、场景和运行记录，标明证据上限 | verified | 新反例时 | 助手回应 A，职责及保护缺口已对照，未验证运行效果 |
| I-004 | required | B 各承诺对应哪些证据与维护负担 | B 结论 | S3 交付前 | 逐宿主核对契约、测试、发行实例及成本依据 | verified | 实施前复核 | 助手回应 B，承诺和证据负担已核对，未证明实际就绪或净节约 |
| I-005 | required | 授权和追加材料是否齐全 | 范围冻结 | S4 | 核对两会话原始消息与本仓基线 | verified | 授权变化 | D-006、追加纪要 |
| I-006 | required | A、B 实际退出证据是否充分 | 发布前 | S6 | D-007 正反验证及 cross | verified | 候选变化 | E-009、A-006～008，仅工程候选 |
| I-007 | required | 正式发行与消费是否成功 | 关门 | S7 | 查工作流、资产、安装、镜像及 #47 | verified | 资产或回执变化时 | [E-012](02-execution/E-012-release.md) 工作流成功、九资产、安装升级、GHCR、#47。审批字段原值 skipped，未认定人工点击 |

I-003、I-004 由研究产生。缺少数据时说明可判定范围和补证条件，禁止把估算当实测。
