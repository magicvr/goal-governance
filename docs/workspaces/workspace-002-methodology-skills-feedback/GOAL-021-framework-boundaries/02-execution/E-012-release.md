---
id: E-012
goal: GOAL-021-framework-boundaries
doc: execution
title: v0.17.0 正式发行及下载验收
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
---

# v0.17.0 正式发行及下载验收

[PR #49](https://github.com/magicvr/goal-governance/pull/49) 最终提交 e6114119691083b32029d4aa73a6b1c91a8b6ee5 通过[双平台 CI](https://github.com/magicvr/goal-governance/actions/runs/50100815960)，合并至 main 76a6dd47efaae2da79f3825de02a4c191e0abff0，树均为 6632658d1f4402c3133fb47d0b25b287a7385de3。[main CI](https://github.com/magicvr/goal-governance/actions/runs/50101524664) 两项成功。确认工作树干净、原标签不存在后发布 annotated v0.17.0，远端 tag object f3ceae659cef832251dd92fe32d22fd8c9981aa3 指向该合并提交。dev 本地快进到相同提交后追加收据。

[标签任务](https://github.com/magicvr/goal-governance/actions/runs/50102072163) 的 pack 与 gated publish 均 success。下载 artifact 17140225784 的 7 项文件，按标签源码核对。Environment release 对应 deployment 8638581432。以下均用 2026-12-17 UTC 时间，上海已为 12 月 18 日。

- 16:32:22 waiting，读取 pending 确有 reviewer magicvr 和 5 分钟 timer。16:32:35 queued，16:32:41 in_progress，16:33:52 success。审批接口两项均为 magicvr / skipped，comment 为空。没有 approved 记录，实际等待短于 5 分钟。编排侧未发审批、绕过或改配置请求。此记录证明 GitHub 已放行，无法据此断言具体人工操作或计时完成。
- strict 结果 release-candidate，checksPassed 为 true。工作流对下载包校验后推送 GHCR。[正式 Release](https://github.com/magicvr/goal-governance/releases/tag/v0.17.0) 于 16:33:43 发布。重新下载 9 项资产，逐一核对 API 大小和 SHA-256。双 ZIP、sidecar、bootstrap 与预发布 7 项一致。用标签导出的校验器比对源码、清单和摘要，Core 30 文件逐字节包含于 Skills 89 文件。两份报告同指该提交、标签、矩阵与协议 0.1.0，标签对象与 release-evidence 一致，工作树 clean，报告 v2 的 installation-sources 就绪。
- 隔离目录中用 PowerShell 7 和下载的 bootstrap、ZIP 全新安装。另以 v0.16.0 正式包安装，运行已装更新器 dry-run 与实际升级。初次脚本只执行升级，全新安装单独复跑。两路径均核对四家 16 入口、指南和原则中 AD 保留、UI-01 移除，用户 AGENTS 文字和项目配置保留。
- 拉取 ghcr.io/magicvr/goal-governance-mcp-server:0.17.0，摘要 sha256:9a1290681125063214fa104639fa3f47dff92d9ed0fb0d2884b346446a43d487 与构建日志一致。stdio 初始化返回 0.17.0，tools/list 八工具，govern 调用成功，指引含 P-004 和 AD，无 UI-01。
- [#47 已反馈并关闭](https://github.com/magicvr/goal-governance/issues/47#issuecomment-7812960230)，回读 CLOSED / COMPLETED。#48 未操作。未对各宿主 AI 行为作实测承诺。

下载复核摘要与程序输出摘录如下，省略本机临时路径。

```text
bootstrap-README.md sha256:ab88167fac705ac5d9ea4508eb76fc729de99058bad240ea2944f80037305dd7
compatibility-report.json sha256:630e74fe203854efe06a9f5f1e21401476431473ef363fc4dbcb6aef59216705
goal-governance-core-v0.17.0.zip sha256:fe74298bdc7d4f9daecadfa4244c55cfe5089d662fd9ebed6f1f58a75addf3d9
goal-governance-core-v0.17.0.zip.sha256 sha256:759bb5d99f245a246a3983ea919d669c2e1cde0e461f9412c71118137fb7e067
goal-governance-skills-v0.17.0.zip sha256:26063dba4f161e3920b34b982e8ff1113c282d8a5168eeded429c44cdc3459f8
goal-governance-skills-v0.17.0.zip.sha256 sha256:7e6025c19411696bbe3b7a9a769fbf94e5c633df6a5bdc3814d101aa51ef412a
install-online.ps1 sha256:89428b67eb17e80f2501a24ea14de51769c8f2860af0536a475dc0eee0ad6ef3
install-online.sh sha256:86f041cfba2ce83a20a516523388bdaa7b5f252e29d0ada75363851999c93127
release-evidence.json sha256:444151578e1c2036bcfc89d2ae9179f140e9967c353137903e5e45234430d03b
clean verified 16 entries and AGENTS/config
upgrade verified 16 entries and AGENTS/config
{'name': 'goal-governance-mcp', 'version': '0.17.0'} ['vision', 'vision-audit', 'govern', 'audit', 'install', 'upgrade', 'uninstall', 'doctor'] ok
```
