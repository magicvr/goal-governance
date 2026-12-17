---
title: B · 正式发行只验证 Codex CLI 与 Grok Build CLI 的真实运行
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-17
updated: 2026-12-17
version: 0.1.0
---

# B · 正式发行只验证 Codex CLI 与 Grok Build CLI 的真实运行

[正式裁决 D-005](../01-decision/D-005-design.md) · [研究索引](README.md) · 基线 dev@e0e2d08。下表描述目标行为。当前发行链尚未切换。

| 宿主 | 安装、分发、适配、必要静态检查 | Skills 正式发行实测 | MCP 宿主实测 |
|---|---|---|---|
| Codex CLI | 保留 | 四治理入口 | 必验 |
| Grok Build CLI | 保留 | 四治理入口 | 必验 |
| Claude Code | 保留 | 不做 | 不做 |
| GitHub Copilot | 保留 | 不做 | 不做 |

四入口为 govern、audit、vision、vision-audit。按现有探针粒度，候选覆盖为八个 Skills 组合加两个 MCP 目录探针。MCP Server 协议、进程、容器及镜像验收另计。通用发行保护和正式独立审计不随宿主范围收缩。不得将本裁决外推为删除审计 provider 或取消两家安装支持。

## 从现状切换

1. **先确定可核对的证据单元。** [消费契约](../../../../contracts/skills-consumer-contract.json)和[矩阵](../../../../contracts/skills-consumer-compatibility-matrix.json)目前列 Claude、Grok、Copilot，合计 12 个入口。Codex 的安装支持和目录探针不能充抵四入口。建议明确分发集合与发行实测集合，统一宿主标识和通道对应关系。先核查现有 schema 的表达能力，再决定最小字段调整。保留消费安装与生产证据的区分。
2. **打通 Codex 四入口。** 在后续获准的隔离夹具上核对真实加载、适用权限、准许写集和实际结果。audit 与 vision-audit 分别核对目标报告及索引、愿景报告及索引和越界写入。区分探针成功与被审对象的 verdict。历史 [host-probes.py](../../GOAL-020-goal-drift-detection/attachments/host-probes.py) 425～431 行有 Codex 用途限制，不宜原样复用或改写历史样本。
3. **同步切换生产门禁与公开说明。** [兼容报告](../../../../../scripts/compatibility_report.py) 校验集合并遍历全部入口，单改 declared 仍可能阻断。建议从契约明确必验集合，独立核对矩阵、报告及证据完整性，防止删除行后自行缩小分母。同步 [采集检查](../../../../../scripts/capture_runtime_evidence.py)、[发行脚本](../../../../../scripts/release_evidence.py)、[工作流](../../../../../.github/workflows/skills-pack-release.yml) 的候选目录和 [固定集合测试](../../../../../scripts/tests/test_release_evidence.py)。核对契约镜像、双平台安装升级、包内容、README 与 [Skills 说明](../../../../../skills/README.md)。不能在其他作业中隐性依赖 Claude 或 Copilot 的运行账号。
4. **以最终候选验收。** 对选用证据继续核实宿主、入口、通道、版本、协议、行为来源摘要、原始输出和断言。候选标签、镜像、资产摘要及发布保护继续适用。当前证据与带版本的历史参考分开。若主力缺证，保留失败和缺口，不降为只测 Grok，不恢复两家旧义务，不用重算旧哈希代替真实运行。

## 需要覆盖的正反例

| 后续工程样例 | 验收预期 |
|---|---|
| 仅有两家主力运行环境，八个 Skills 组合与两个 MCP 探针都有效，四家静态检查通过 | 宿主覆盖满足。通用质量及发行完整性仍独立判定 |
| 删除一个主力入口、重复另一个凑数、八入口齐全但少一份 MCP、以目录结果代替入口 | 各自能定位缺失组合并拒绝放行 |
| 主力结果失败、仅 exit 0、来源过期、报告与当前树不符、用代贴冒充原生写入 | 不能计入通过。记录实际失败、阻塞或证据不足 |
| 修改共用提示词或 Copilot 专属发现路径，Claude 和 Copilot 无账号 | 仍检查产物和路径，披露未实测。无强制补验、周期抽验或特殊审批。静态检查失败仍须处理 |
| 已有可信的错误写入或发现失败 | 保留事实并按普通缺陷及风险门禁处理。未测、环境阻塞、实际缺陷、真实通过分别表达，不以未测掩盖已知失败 |

## 证据限度与成本

[GOAL-020 样例](../../GOAL-020-goal-drift-detection/attachments/semantic-results.md) 的五个入选 Codex audit 案例中三例直接写盘，两例代贴。九份含重试的观察命令使用 danger-full-access，无法证明隔离能力。流未报告实际模型时应区分请求值与观测值，[schema](../../../../contracts/runtime-evidence.schema.json) 允许 model 为 null。后续仍须核查受控权限、四入口原生写入能力、采集稳定性与缺失证据处理。

[1 号 §3](c1/reply-1.md) 强调准确承诺。[2 号 B.2～4](c2/reply-1.md) 保留异构适配回归、缺配额及已知失败的反例。[助手首稿](r/first.md) 的触发补验建议已在[回应](r/reply-1.md)撤回。按正式裁决，专属改动也不构成补验条件。静态检查无法发现全部真实加载及语义回归，消费方仍可能先发现问题。

[选用记录](../../GOAL-020-goal-drift-detection/attachments/s3-selected-runtime-evidence.json) 中被移出的成功进程累计约 844.3 秒加 232.7 秒。新增 Codex 四入口、人工作业、重试和遗漏回归代价未测。16 → 10 是覆盖单元变化，无法据此承诺节省比例。旧 16 份证据均引用 principles.md，若 A 改变该文件摘要，引用它的旧证据会失效。证据有效性按最终源码复核。
