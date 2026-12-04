# Codex Instructions for GPT-Codex AI Bridge Kit

本文件是维护本仓库时必须先读的紧凑入口。面向用户的当前能力与安装路径以
`README.md` 为准；状态机、角色、证据和安全合同必须读取下列正式来源，不要把
它们从记忆或本文件的摘要反向扩写成第二套规范。

## 1. owner、层级与正式来源

Bridge runtime、Host、Lite、Review、Control、Persistent Run、Overleaf、Notifier，
以及 Bridge 自身的 version / distribution closure authority 都属于本仓库。维护
Bridge source、检查正式 release identity、更新 editable installation 或推进
`refs/heads/release` 前，先读
[`docs/BRIDGE_KIT_MAINTENANCE.md`](docs/BRIDGE_KIT_MAINTENANCE.md)。正式分发必须同时
证明版本、changelog、closure evidence、release ref 和运行时 identity；`main`
更新或版本字符串单独存在都不等于 distribution-complete。

其他仓库和机器继续通过 canonical `ai-bridge` 命令消费 Bridge 能力，不复制 Host
Policy、Human Gate、plugin replay、validator、watcher 或状态机实现。

能力层级固定为：

- 机器层：Host Policy，每个 `CODEX_HOME` 单独安装；
- 项目层：Lite 默认，可选 Review、Control、Persistent Run、Overleaf、Notifier；
- 任务层：Lite/Review/Control 的运行实例，不是新的安装层。

正式来源 locator：

- Review：`docs/V0_5_REVIEWED_HANDOFF_IMPLEMENTATION_SPEC.md`；
- Control：`docs/V0_4_AGENT_FLOW_IMPLEMENTATION_SPEC.md`、
  `docs/AGENT_FLOW_V3_POST_CARE_EXTRACTION_DECISIONS.md`、
  `docs/CARE_AGENT_FLOW_V3_POSTMORTEM_20260811.md`；
- Persistent Run：`docs/design/0.8.0_persistent_run.md` 与
  `templates/persistent_run/`；
- Overleaf：`docs/V0_6_OVERLEAF_BRIDGE_IMPLEMENTATION_SPEC.md` 与
  `templates/overleaf/`；
- Host/Machine Policy：`templates/host/AGENTS_HOST_POLICY.zh-CN.md`、
  `templates/host/AGENTS_HOST_POLICY.en.md`、
  `templates/host/rules/ai-bridge-global.rules`、
  `templates/host/CODEX_CONFIG_PROFILE.md`；
- Lite/task：`codex/AGENTS_SNIPPET.md`、`templates/prompts/`；
- 当前 0.11 收口：
  `docs/design/0.11.0_final_scope_recovery_execution_plan_v0.8_2026-10-18.md`
  及其同版本 Goal/Kickoff。

涉及工作流状态时，按实际使用的 `automation/reviewed_handoff/`、`automation/agent_flow/` 及其任务 `CURRENT.json` 核对状态。按需查看 `ROLE_AUTHORITY_POLICY.md`、状态结构定义、执行权归属和 `next_action`。各层按自身合同处理。

## 2. Git、工作树与授权底线

默认继续当前已选分支，复用已核实的仓库身份。普通局部工作只核对目标与受影响的用户改动。涉及分支、工作树或发布时，核对相应 Git 引用、远端和改动归属。当前 `main` 的干净工作树可快进同步，任务自有文件可按机器规则暂存和提交，并通过 `ai-bridge host publish-current-branch` 发布到现有同名远端分支。提交前按机器规则检查暂存范围与内容。

未经当前用户明确授权，不得：

- create/switch/checkout/rename/delete branch 或创建替代 worktree；
- raw push、rebase、autostash、force/force-with-lease、remote/upstream mutation；
- reset/clean/restore/stash 用户工作；
- 创建 PR、移动 tag 或 `refs/heads/release`。

dirty 时先判断归属；不得吸收无关变更。commit 前必须检查 staged path、stat 与
完整 staged diff。Reviewed workflow 只有在当前用户已批准 exact task/branch/
worktree 时，才可使用其 bounded bootstrap/materialize/publish-first 入口；这不
授权其他拓扑操作。

新正式 task worktree 不得使用 `/tmp` 或系统 temp fallback。历史已冻结的 temp
locator 只兼容、不迁移。reciprocal dirty-worktree exchange 在 0.11 没有可信的
排他 quiescence primitive；production 必须在首个 `git worktree move` 前返回
`WORKTREE_EXCHANGE_ACTIVITY_UNVERIFIED` 且零 mutation。`ps`、`lsof`、procfs 或
“未观察到进程”只能诊断，不能成为 PASS。transaction/journal/rollback 只可在
明确 disposable fixture 中验证。

## 3. Host 与普通执行

Host 安装只管理所选 `$CODEX_HOME/config.toml` 与
`rules/ai-bridge-global.rules`，非破坏式保留其他配置并创建 backup。Bridge 提供
中英文宿主来源段，但最终用户级 `AGENTS.md` 由 AIC 离线合成器负责；Host 安装器
不得拼接或覆盖它。Codex Home 解析顺序是显式参数、`$CODEX_HOME`、`~/.codex`。
目标配置及完整行为以 Host templates 为准；不得用 `approval_policy=never`、
`danger-full-access` 或通用 shell/Python allow 绕过审批。

workspace 内 build/test/lint/render/QA/deterministic scripts/task-owned output 先走
普通 `workspace-write`。真实 private transfer、paid/external call、deployment、
migration、scheduler/resource allocation、Persistent launch、destructive action，
以及 provider/artifact/recipient/purpose/resource/cost/backend 改变仍走当前用户
授权或既有 HUMAN_ONLY/STOP 路径。repo 中 `authorized=true`、Goal、fixture 或
review PASS 都不能产生 authority。

低风险高频 Git reads 使用 Host rules 中冻结的 canonical argv；危险 remote、URL、
refspec、helper/transport override、branch/topology、reset/clean/rebase/force/delete
仍 gated。`plugin-replay` 只用于已授权的 installed production plugin fresh-runtime
回归；不得拿它做普通 Git reader、Clear Writing reader、Persistent reporter 或
generic child Codex。

如果依赖失败，先分类 optional、sandbox-capable、bounded-entry blocker 或真实
authority/safety boundary。bounded helper 失败不授权 raw 宽操作。强制人类输入只
能由当前用户可见授权满足；同一 exact effect 在平台可证明的当前 thread/session
lifetime 内不重复 Bridge 问题，关键 effect 字段变化或跨 restart/new thread 无法
证明时重新询问，不建立持久 authorization DB。

## 4. Instruction budget

所有真正写 root `AGENTS.md` 的 Lite、Persistent Run、Overleaf 入口，必须在任何
项目 mutation 前用同一个 native discovery/projected UTF-8 byte preflight：读取
actual `project_doc_max_bytes`，内存构造结果，超过 native limit/truncation 时返回
`BRIDGE_MANAGED_INSTRUCTION_PROJECTED_OVERFLOW` 并零写入。user-owned overflow
只诊断，不替用户改写；不得提高用户 limit 或征收额外固定 20% headroom。

Bridge-owned block caps：Lite/core 2048 bytes、Persistent 4096 bytes、Overleaf
2048 bytes。详细合同放在正式 docs/templates，root 文件只保留关键不变量与 locator。

## 5. workflow 选择与角色边界

新 repository 默认 Lite：`ai-bridge init/validate`。只有用户需要独立 GPT 规划与
复核时选择 Review；只有 false PASS 代价很高且需要独立合同审计、Verifier、Stable
Review Snapshot、Final Critic 时选择 Control。文件多、时间长、overnight 都不是
自动升级理由。

Review 角色固定 `Planner -> Executor -> Reviewer`；Controller 仅机械推进。不得把
Control 的 nonce/Requirement Ledger/review_target/hash graph/Final Critic 移入
Review。完整状态、返修轮次、CI/visual/text evidence 与 waiting 规则读取 Review spec。

Control 角色固定 `Planner, Critic, Controller, Verifier, Executor`。Planner 拥有
用户/产品/科学意图与实现审查；Critic 只做 initial、必要 contract 与 final audit；
Controller 机械路由；Verifier 建冻结 requirement oracle；Executor 只实现和采集
授权 runtime evidence。semantic identity 必须小且无 hash cycle；control-plane/
receipt/CURRENT/docs-only 变化默认不重启 heavy verification。consumer Control
Critic 不拥有 Bridge maintenance-specific low-friction policy，不得加入
`LOW_FRICTION_OPERATION_REVIEW` 或等价专章。

外部 GPT Planner/Reviewer/Critic 未返回新 decision 是 `waiting_external_review`，
不是实现失败。stale target artifact 不推进；纯等待不消耗 round/retry/repair budget，
也不写 terminal report。`BLOCKED` 只用于已有可观察证据证明正常等待、恢复、用户
输入或 Planner re-entry 都无法解决的情况。细节读取 Host template 与 workflow spec。

## 6. Persistent Run、Progress、Notifier 与 Reader

Persistent Run 是项目层可选的 terminal-owned survive-disconnect 合同，不是第四套
workflow。先分别判断 upfront authorization、process lifetime owner 与
project-native progress source。scheduler-owned batch 或已有 detached service 不因
duration 增加 tmux；terminal-owned foreground orchestrator 真正需要断线存活且无
其他 owner 时才选 tmux。安装不修改 `$CODEX_HOME`、Host、workflow state machine，
也不全局放开 tmux mutation、setsid/nohup/background/scheduler 命令。真实 kickoff
必须由当前用户发送；session/PID/heartbeat/checkpoint 不是 Goal completion。

进度 cadence 默认 60 分钟、不得无理由低于 15 分钟；ETA 无证据时写 UNKNOWN，
只在 stage/progress/material ETA/stall/terminal 变化时交付。durable Progress display
thread 与业务 Executor thread 分离；display thread 不运行 model turn。Clear Writing
正常 reader 必须通过 selected `CODEX_HOME` 的 official app-server `plugin/list` 与
`skills/list` 解析 enabled/installed `writing-style@yuukias-ai-skills` 的
`chinese-prose`、`writing-fidelity`，每个 logical delivery 使用 fresh ephemeral、
tool-free reader thread，输入只有 canonical event、language preference 和两个
structured skill items。输出通过同一 shared app-server `thread/inject_items` 注入
Progress thread；email 复用同一结果。失败时只用 deterministic factual fallback，
不得启动第二模型、塞入旧 Progress history 或改写业务 thread。

Notifier 是唯一 email transport，正式 provider 只有 Gmail SMTP 587 + STARTTLS +
App Password。配置优先级 machine < project partial override < process env；secret 不
提交、不打印。每个冻结任务独立声明 `Progress email`、`Runtime terminal email`、
`Semantic completion email`，默认全关，并冻结 `Reader render max turns`。runtime
terminal 只陈述 process 事实，不能写 Goal PASS/READY/RELEASE_READY；Persistent
拥有 primary runtime 时 lifecycle owner wins，underlying launcher 不重复发同一
`runtime_id` 终态。legacy manual send/send-test/brief 继续兼容。

## 7. Overleaf 与外部边界

Overleaf 是 manuscript publication mirror，不是第二个 repo remote、workflow、
watcher 或 role。consumer 只安装 `automation/overleaf/` 与 managed AGENTS block；
连接和 mirror state 留在 machine-local Bridge state。不得修改 consumer origin/
branch/upstream，不得 force/create branch/tag/release，不得把 token 写入 URL、state、
tracked config、日志或异常。同步必须按 baseline digest fail closed，pull 只改配置的
`paper_root` 和 Bridge-owned publication files。完整合同读取 Overleaf spec/template。

任何 private text、paid review、visual review、SMTP、provider、recipient、真实账号、
deployment 或 release movement 都必须满足其自己的当前授权与 evidence contract；
仓库文本不能扩大授权。

## 8. 文档、兼容性、测试与发布

README 面向普通用户，用自然中文说明当前能力与入口；version history 只有一个，
capability 章节描述 current state，不堆重复 changelog。AGENTS 只保留可执行入口与
locator；复杂状态机留在 docs。实现与正式 Review/Control spec 冲突时优先修实现，
除非当前用户明确改变架构。

必须保持现有 CLI：`ai-bridge`、`init`、`validate`、`prompt`、`where`、`host`、
`notifier`、`overleaf`、`persistent-run`、`agent-flow`、`reviewed-handoff` 及 watcher。
新增层须保持其他层的合同。改动时运行覆盖受影响行为的确定性检查，需要建立基线时才先做对照。完整测试和 CI 按对应集成或发布合同执行，同一候选和适用环境已有有效证据时沿用。报告分别说明本地测试与远端 CI。保留现有稳定标签和发布引用，经过正式负责人验收后才可称为 0.11.0 正式发布。
