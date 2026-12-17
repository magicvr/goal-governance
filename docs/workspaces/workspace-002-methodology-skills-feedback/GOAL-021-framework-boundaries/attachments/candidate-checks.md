---
title: 候选工程验证摘录
status: active
parent: GOAL-021-framework-boundaries
created: 2026-12-18
updated: 2026-12-18
version: 0.1.0
---

# 候选工程验证摘录

2026-12-18 上海，本地主线程实测摘录。临时目录名规整为 <TEMP>。临时 Git 对象随隔离目录清理，生产发布以 S7 为准。

## 无历史记录的本地候选

复制 aced72f 跟踪文件，排除 docs/workspaces/ 和 docs/releases/runtime/ 目录，在临时仓库初始化并提交，建立仅限该仓的 annotated v0.17.0。执行 python scripts/release_evidence.py --mode release --tag v0.17.0 --run-checks --output <仓外路径>，退出码 0。以下为实际命令与 JSON 测试行摘录。

```text
candidate 6c814e673348b7746cac315546ae6ac972d3fd90
release status: release-candidate
checks passed: True
skills-contract-tests 0 ['Ran 112 tests in 8.848s', 'OK']
standalone-bootstrap-tests 0 ['Ran 5 tests in 0.650s', 'OK']
Ran 154 tests in 64.061s', 'OK (skipped=4)']
```

Windows 的 Bash 与符号链接四例在 [Ubuntu 日志](https://github.com/magicvr/goal-governance/actions/runs/50096565737/job/154456699011) 通过。另见 [865a373 双平台 CI](https://github.com/magicvr/goal-governance/actions/runs/50098826911)。

## 消费仓升级

从 v0.16.0 标签源码打包，使用 PowerShell 7 引导后以消费仓 skills/update.py 离线 dry-run 和实际升级至 0.17.0。检查配置、用户文字和四宿主入口。stale 扫描排除了回滚备份。

```text
['.agents', '.claude', '.github', '.goal-governance.json', '.grok', 'AGENTS.md', 'docs', 'skills']
  "incoming_protocol": "0.1.0",
  "archive_sha256": "fc5dfbdc12b2924ca7cda03d9333f7b058a76afde44c849ccb0b89fe42a290b3",
  "managed_conflicts": [],
  "result": "dry-run"
}
b2924ca7cda03d9333f7b058a76afde44c849ccb0b89fe42a290b3",
  "managed_conflicts": [],
  "result": "updated",
  "rollback_path": "<TEMP>\\consumer\\.goal-governance-updates\\20261217T160346Z-v0.17.0"
}
upgraded all 16 entrypoints, preserved AGENTS and config
stale []
```

## MCP 容器

以 docker build --build-arg GOAL_GOVERNANCE_MCP_VERSION=0.17.0 -t gg021-mcp:0.17.0 mcp 构建，本地镜像 ID 为 sha256:063b38103bc81a57dca244feba815e056ea46058edad6f359a81b62f54ca4afd。复跑 stdio initialize、tools/list、tools/call govern，检查四个治理入口及 AD、P-004，进程退出码 0。

```text
{'name': 'goal-governance-mcp', 'version': '0.17.0'} ['vision', 'vision-audit', 'govern', 'audit', 'install', 'upgrade', 'uninstall', 'doctor'] ok
```
