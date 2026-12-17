---
id: E-009
goal: GOAL-022-open-issue-continuity
doc: execution
title: E-009 · 工程候选与发行前验证
status: active
parent: GOAL-022-open-issue-continuity
created: 2026-12-18
updated: 2026-12-18
version: 0.1.1
---

# E-009 · 工程候选与发行前验证

工程候选 `b8ffa356318f13bfb1c0e8653979690bd004d17a`，实施授权检查点 58856d7。以 [D-005](../01-decision/D-005-implementation.md) 为范围。[指南 §4a](../../../../architecture/governance-guide.md)、[目录布局](../../../../architecture/directory-layout.md)和[目标模板](../../../../templates/goal-folder/00-meta.md)及对应三份镜像、[两包共有排除规则](../../../../../scripts/pack_skills_release.py)与[专项回归](../../../../../scripts/tests/test_issue_storage.py)共八个工程文件。草案与顾问原稿保留。

## 可复核结果

- E-1、E-4。Windows 下实际运行安装器，默认 docs 与自定义 governance 均未预建 issues。重复安装、离线升级、注入安装失败的回滚、MCP 安装升级及卸载均保留目标、扩展字段、CRLF 和二进制附件。核对省略、单条与多条引用。未引入议题迁移。新版与原有机读契约均为 0.1.0，未启用协议升级开关。项目文件归项目维护，未增加通用写回器。
- E-2。核对 stage 映射不取项目议题，在临时包目录注入 docs/issues 文件，Skills 与 Core ZIP 均不含该路径，均含议题约定。镜像检查 44 对一致。
- E-3、E-5。直接从指南提取单项路径表达式和示例检查年月、短名、路径前缀、绝对路径、穿越、片段、网址、数组、空值及尾逗号。双根临时文件中甲指向乙。符号链接及无权访问在指南明确拒绝边界，未实现或宣称宿主运行时拦截。沿用现有完整指南加载路径，未更改 wrapper、MCP 入口或新增扫描。
- E-6。真实消费仓长期多跳效果仍待使用反馈。上述验证为临时仓与文档契约检查。

## 复核命令

在工程候选工作树执行 `python scripts/stage_skills_mirrors.py --check`、`python -m unittest discover -s docs/tests`（76 项通过，已有双通道测试出现未关闭流 ResourceWarning）与 `git diff --check`。兼容性检查为 ready-for-release-evidence。下列演练复跑 Skills、独立安装引导、scripts 三组测试（依次为112 项通过，5 项通过，157 项中通过 153 项，跳过 4 项。跳过项不计作通过）及空白检查。临时输出置于仓外。演练对应提交工程文件前的同一工作树内容，不作已发行凭据。

```text
python scripts/compatibility_report.py --require-ready --output <temp>/compat.json
python scripts/release_evidence.py --mode rehearsal --run-checks --compatibility-report <temp>/compat.json --output <temp>/evidence.json
```
