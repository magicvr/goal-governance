---
id: E-014
goal: GOAL-022-open-issue-continuity
doc: execution
title: E-014 · 正式发行、消费验证与 Issue 回执
status: active
parent: GOAL-022-open-issue-continuity
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
---

# E-014 · 正式发行、消费验证与 Issue 回执

[v0.18.0](https://github.com/magicvr/goal-governance/releases/tag/v0.18.0) 于 2026-12-18 04:19:27 上海时间正式发布。承接 [E-013](E-013-pack.md)，[发行工作流](https://github.com/magicvr/goal-governance/actions/runs/50148091251) 两个任务均成功。

**维护者操作放行。** 作者在本次会话书面确认「维护者明确为维护者操作放行」。GitHub deployment 8644377350 在 12 月 18 日上海时间 04:17:18 waiting，04:18:25 queued，04:18:28 in_progress，04:19:35 success。审批 API 两条均为 magicvr / skipped。操作主体据作者确认，具体按钮和计时完成情况不从回执推断。

- 重新下载正式 9 项资产，逐项核对 API 大小与 SHA-256。两包、两份摘要及三份引导文件与已按标签源码验证的 pack 逐字节一致。Core 30 个文件均在 Skills 89 个文件中逐字节匹配，未含生产议题。正式证据为 release-candidate，checksPassed 为真，四组检查成功，工作树 clean。两报告与 E-013 的提交、标签一致，证据标签对象匹配。矩阵与契约 SHA-256 对应标签源码，候选 v0.18.0、协议 0.1.0，installation-sources 已就绪，uncovered 空。
- 两个隔离 Git 仓均预置项目规则、配置、两条议题（含单向引用及本地扩展字段）和二进制附件。用 PowerShell 7 和正式引导及 ZIP 全新安装，另一仓用 v0.17.0 正式引导及包安装后通过已有 update.ps1 以 v0.18.0 正式包 dry-run 再升级。逐仓核实四宿主 16 个入口、指南锚点及目标模板。AGENTS 自有文字保留，配置和议题文件摘要不变。
- 拉取 ghcr.io/magicvr/goal-governance-mcp-server:0.18.0，摘要 sha256:8f3a88a23b44506fe8c84c8f9cb8b64ad2e79336b0dd0818b88f5bd269489f22 与构建日志一致。只读挂载新装仓，stdio 初始化为 0.18.0，八工具，govern 携 task 返回完整指南加载指引。
- 验证完成后按 R-5 [公开回复](https://github.com/magicvr/goal-governance/issues/48#issuecomment-7819621663)，核正文及链接后以 completed 关闭 #48，回读 CLOSED / COMPLETED。

正式下载 SHA-256 及安装检查输出如下。

```text
bootstrap-README.md 0d9a9ca853e2b7b1b5a9d426561b8adbdbf5846814aa29fa004d1b27f4e5052e
compatibility-report.json c7815b362390b27a363638e4bdeeadc8d786c92588b38c4ef3d8bd615d558742
goal-governance-core-v0.18.0.zip 662be25298e36725ff226b0a4860054a57c75df16ec93dae5fb5124c37619863
goal-governance-core-v0.18.0.zip.sha256 cce481c9d0065839fde93cb05ec7d4e061cbf8367f7aee7bce344deaf6bf150c
goal-governance-skills-v0.18.0.zip 203a9ce7587126473e81c480dae726877063a6c2189e9c69110c504dfe5be84b
goal-governance-skills-v0.18.0.zip.sha256 73b188f53d05754daa11757eb444f0953dbf989c615acf70a8bbbe2347509f42
install-online.ps1 89428b67eb17e80f2501a24ea14de51769c8f2860af0536a475dc0eee0ad6ef3
install-online.sh 86f041cfba2ce83a20a516523388bdaa7b5f252e29d0ada75363851999c93127
release-evidence.json 61f831eabe8884a77c9cf7d10a982fe02d372de4e66f996ed70327fafd0e0e80
installed fresh 0.18.0
fresh config, AGENTS, issues, 16 entries, guide, template ok
upgrade config, AGENTS, issues, 16 entries, guide, template ok
```
