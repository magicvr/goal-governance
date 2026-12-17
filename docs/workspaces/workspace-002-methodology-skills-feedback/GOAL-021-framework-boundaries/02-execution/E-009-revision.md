---
id: E-009
goal: GOAL-021-framework-boundaries
doc: execution
title: S5 实施和 S6 工程验证
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
---

# S5 实施和 S6 工程验证

b0fbadc 固定 D-006、研究验收与方案。f7de0e2 和 aced72f 完成 A、B 和追加讨论链接适配。三方原稿、分题交付与历史实测目录相对 44b5597 无差异。

A 从 P-004、执行模板、手维提示词、16 个安装入口、本仓副本、MCP 指引删除交互控制。保留基于真实指令的授权、信息、审计和必要裁决。B 让矩阵 v2 描述四家安装支持，报告 v2 实查入口、协议与摘要。两通道以 L1/L2 为发行依据，pack 和 publish 解除真实宿主记录依赖，专项记录防伪校验保留。工作流在 GHCR 与 Release 发布前验证下载包与源码。历史 v1 不作新候选证明。

- 44 对镜像、文档 76、Skills 112 通过。旧 L3 固定断言两处已同步。新增资产校验实包通过，摘要错误、bootstrap 被改、重算摘要后多余成员均被拒。临时 Windows PowerShell 解压旧包遇到 Expand-Archive 重载问题。
- 本地 Docker 构建 gg021-mcp:0.17.0，stdio initialize 返回 0.17.0，工具目录四治理入口及生命周期完整，govern 指引含 P-004/AD，无 UI-01。
- 初次排除整个工作区导致历史测试说明夹具缺失。aced72f 将依赖旧 Grok 实测报告的三个测试原样独立保存，单独回查三项通过。以 aced72f 的跟踪内容排除 docs/releases/runtime、docs/workspaces，临时仓库本地 annotated v0.17.0（6c814e67，未推送），release_evidence.py --mode release --run-checks 严格执行结果如下。

release status: release-candidate

checks passed: True

skills-contract-tests 0 ['Ran 112 tests in 8.848s', 'OK']

standalone-bootstrap-tests 0 ['Ran 5 tests in 0.650s', 'OK']

154 script tests, Windows skipped 4 (bash and symlink)

隔离验证仅证明无记录候选可通过，不代替 S7 正式发行。
- 以 v0.16.0 标签源码打包，分别通过 PowerShell 7 引导及手工解包后 Windows PowerShell 包内安装，运行已安装更新器 dry-run 和实际更新至 0.17.0。四家 16 入口与生效指南无旧 UI，AGENTS 用户文字与配置保留。回滚备份保留旧文本。
