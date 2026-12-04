# Bridge Kit Maintenance

本文件是 GPT-Codex AI Bridge Kit 自身的 source、version、distribution、正式
`release` channel 和当前机器 runtime identity 维护合同。它不授权任意 Git
写入、发布、部署、远端 ref 变更或生产环境修改；每次实际副作用仍须服从当前
用户授权、仓库分支策略和 Host Policy。

## 1. 责任边界

本仓库负责：

- Bridge runtime、Host、Lite、Review、Control、Persistent Run 的 source；
- canonical `ai-bridge` CLI、模板、validator 和 managed consumer refresh；
- Bridge package version、changelog、正式 release identity 和 distribution closure；
- 已有 editable package / entry point 的刷新与运行身份核对；
- 在正式 release closure 获得明确授权后，以 fast-forward-only 方式推进
  `refs/heads/release`。

不要在其他仓库重写 Host Policy 生成、Human Gate transport、plugin replay、
Bridge validator、daemon、watcher 或第二套状态机。Consumer repo 只调用 canonical
`ai-bridge` 命令并保留相应验证证据。

## 2. 先发现真实身份

维护或更新前至少核对：

1. repository origin 确实是 `YuukiAS/GPT_Codex_AI_Bridge_Kit`；
2. 当前 checkout、dirty ownership 和 `main` identity；
3. 当前远端 `refs/heads/release`；
4. `pyproject.toml` 与 `ai_bridge_kit/__init__.py` 的 canonical version；
5. 根 `CHANGELOG.md`；
6. 能把某个 version 绑定到 exact commit 的正式 closure evidence；
7. `command -v ai-bridge`、`ai-bridge --version` 和 `ai-bridge where` 所指向的
   executable、import source、version 与 source root。

不得从最新 `main`、最高版本字符串、单个 changelog heading、TODO、commit
message 或模型推断出最新正式 release。

## 3. 正式 release 状态

先识别“最新可证明已正式闭环的 release commit/version”，再比较当前
`refs/heads/release`：

- `ALIGNED`：release ref 正好等于最新可证明正式 release；
- `LAGGING`：release ref 是该 commit 的祖先。正式分发仍未闭环，不得把旧 ref
  报成最新 release；
- `AHEAD/INCONSISTENT`：release ref 更靠前、无祖先关系、metadata 不一致，或目标
  不能 fast-forward。停止推进；
- `FORMAL_RELEASE_NOT_PROVABLE`：版本、changelog 或 closure evidence 不足。停止
  release advancement，也不得把较新的 `main` 当成正式 release。

日常 `update Bridge Kit` 只能消费这个分类；没有 formal release 授权时，必须对
远端 `release` ref 保持只读。

## 4. 日常机器更新

当已有 formal release 为 `ALIGNED` 时，日常更新可以在 ancestry 和 dirty
ownership 允许的前提下：

1. 把 canonical local checkout fast-forward 到已发布的 exact release commit；
2. 从该 source 刷新既有 editable package / entry point；
3. 重新核对 executable、import source、package version、source root 和 release
   commit；
4. 只在 release impact 明确要求时，通过 canonical `ai-bridge` 命令刷新 Host 或
   project consumer，并运行对应 validate/status。

不得为了“更新”自动切 branch、reset/clean 用户工作、force push、改 remote，或把
`main` candidate 安装成 formal release。

## 5. 正式分发闭环

推进 `refs/heads/release` 前必须同时满足：

1. repo/origin identity 已核对；
2. target 是 exact、已正式闭环的 Bridge release commit；
3. `pyproject.toml`、`ai_bridge_kit/__init__.py`、root changelog 和 closure evidence
   对同一 version/commit 一致；
4. required tests、review、安装/升级 smoke 和 runtime identity checks 已由同一
   final candidate 通过；
5. 当前 `release` ref 可以 fast-forward 到 target；
6. 当前用户明确授权本次 formal distribution effect；
7. push 只影响 `refs/heads/release`，不使用 force；
8. push 后重新 fetch/read，证明远端 ref 等于 intended target。

更晚的 docs、TODO 或 evidence-only `main` commit 不自动进入 `release`。任何
non-fast-forward、metadata drift、origin ambiguity、dirty overlap 或 evidence gap
都 fail closed。

## 6. Canonical CLI delegation

Bridge consumer mutation 继续使用安装版 CLI：

```text
ai-bridge host install/status/validate
ai-bridge init/validate
ai-bridge reviewed-handoff ...
ai-bridge persistent-run ...
ai-bridge plugin-replay ...
```

记录 exact command、target、Bridge version/source identity 和 validation result。
Bounded helper 失败不授权改用更宽的 raw Git、shell、process、scheduler 或 transport
操作。

## 7. 完成口径

分别报告：

- source candidate 是否完成；
- formal release 是否可证明；
- `release` ref 是否 `ALIGNED`；
- local editable/runtime identity 是否已刷新并核对；
- Host / project consumers 是否实际更新和验证；
- 哪些写入、push、安装或 smoke 没有执行。

source/test PASS、`main` 上出现新版本、`release` ref 已移动、editable install 已刷新，
这些都只能证明各自步骤。只有任务要求的正式分发与 consumer 验证全部成立，才能写
`distribution-complete`。
