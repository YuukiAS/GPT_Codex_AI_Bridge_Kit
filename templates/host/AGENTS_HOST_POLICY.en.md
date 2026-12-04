<!-- ai-bridge-kit:host-policy:start -->
# AI Bridge Kit Host Policy Notes

Exact `allow` and `prompt` decisions live only in `templates/host/rules/ai-bridge-global.rules`. This section explains host-entry boundaries; it does not copy the rules file or enlarge the authority granted by the user for the current task.

## Git and Reviewed Mode

Continue on the branch already selected by the user. Ordinary commits do not change branch topology. Branch creation, remote changes, first publication, force push, rebase, and branch or tag deletion keep their own authorization boundaries. Only bounded `ai-bridge` entries that prove repository, branch, destination, transport, and dynamic safety conditions may receive corresponding low-friction approval.

## Production plugin replay

Use `ai-bridge plugin-replay` when an installed production plugin needs a fresh Codex runtime. Inputs come only from the target repository or fixed trusted inbox, and outputs remain in the machine-local replay directory. This entry grants no publication, external transfer, dangerous Git, deployment, or task-scope expansion.

## Read-only diagnostics

Use only the direct Slurm, current-user process, tmux, and configured-remote forms explicitly covered by `.rules`. When ownership, worktree, task identity, or final side effects require dynamic checks, use a bounded entry that verifies them. Workflow-specific entries remain with their projects.

## Remote SSH and production tunnels

For Remote SSH bandwidth, reconnect, or app-server failures, separate client state, Codex identity, Apps/catalog behavior, and transport evidence. Production tunnels remain read-only unless the current task authorizes the exact server-side change. If interruption is authorized, affect only the local Remote SSH session involved.

## Waiting and user input

AIC owns general question, waiting, authorization, completion, and narrative-language rules. This section only states that a Default-mode question card cannot carry a required `HUMAN_ONLY` gate; ask once in ordinary text and return control to the user when a real decision is needed.

## Composition ownership

This file provides only the Bridge host section. AIC's single offline composer assembles the AIC common body, this section, and the target machine section into final `AGENTS.md`. The Bridge installer no longer merges or overwrites that final file.
<!-- ai-bridge-kit:host-policy:end -->
