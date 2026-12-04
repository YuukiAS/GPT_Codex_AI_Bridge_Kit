# AIC AGENTS composition handoff

Bridge owns the bilingual host section and the single `.rules` file. It does not own the AIC common body or machine facts and no longer writes final `AGENTS.md`.

The AIC manifest selects `AGENTS_HOST_POLICY.zh-CN.md` or `AGENTS_HOST_POLICY.en.md` at installation time, records this repository's full commit and the selected file identity, and composes it with exactly one machine section.

Bridge must also add invocation R4/R8 host instrumentation that writes `ai-bridge-kit/instructions-receipt-v1` plus a bound `codex-instructions-load` host record for each normal-entry fresh thread. The receipt binds target, target path, entrypoint, session ID, session start/observation time, AIC manifest identity, and the actual loaded instructions content identity. The tested model cannot write this receipt area. Disk readback and model self-report are not receipts.

Until that hook and its independent tests exist, merged T02/T03 remain `HARNESS_ERROR`; AIC's simulated receipt-consumer tests do not prove a real Codex thread loaded the candidate.
