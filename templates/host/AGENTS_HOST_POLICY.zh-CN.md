<!-- ai-bridge-kit:host-policy:start -->
# AI Bridge Kit 宿主放行说明

精确的 `allow` / `prompt` 决策只由 `templates/host/rules/ai-bridge-global.rules` 维护。本段说明宿主入口的行为边界，不复制规则文件，也不扩大用户在当前任务给出的授权。

## Git 与 Reviewed Mode

继续使用用户已经选定的分支。普通提交不改变分支拓扑；建分支、改远端、首次发布、强推、rebase、删除分支或 tag 仍按各自授权边界执行。只有 `ai-bridge` 中已经证明仓库、分支、目标、传输和动态安全条件的受控入口，才可获得对应低摩擦放行。

## 生产插件重放

需要 fresh Codex runtime 验证已安装生产插件时，使用 `ai-bridge plugin-replay`。输入只来自目标仓库或固定 trusted inbox，输出只落到机器本地 replay 目录；该入口不授予发布、外发、危险 Git、部署或任务范围扩张。

## 只读诊断

Slurm、当前用户进程、tmux 和配置远端同步只使用 `.rules` 已明确覆盖的直接只读形态。需要动态检查所有权、工作树、task identity 或最终副作用时，使用能验证这些条件的受控入口；工作流专属入口留在所属项目。

## Remote SSH 与生产隧道

Remote SSH 带宽、重连或 app-server 问题先区分客户端、Codex identity、Apps/catalog 与传输层。生产隧道保持只读，除非当前任务明确授权具体服务器侧变更；需要中断时只处理受影响的本地 Remote SSH 会话。

## 等待和用户输入

通用的提问、等待、授权、完成与中文汇报规则由 AIC 通用正文负责。本段只声明 Default-mode question card 不能承担必须阻塞的 `HUMAN_ONLY` gate；真正需要用户决定时使用一次普通问题并把控制交还用户。

## 合成所有权

本文件只提供 Bridge 宿主段。AIC 的单一离线合成入口把 AIC 通用正文、本段和目标机器段组装为最终 `AGENTS.md`；Bridge 安装器不再拼接或覆盖最终文件。
<!-- ai-bridge-kit:host-policy:end -->
