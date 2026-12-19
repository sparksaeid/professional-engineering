# Non-stop development (optional, opt-in)

A continuation mode for long-running, already-authorized engineering work. It keeps an agent
moving through the project's durable task queue across merge and turn boundaries instead of
stopping after every green PR. It is **off by default** and changes nothing unless explicitly
enabled.

## Enablement: explicit opt-in only

- **Default off.** In normal mode, finish the current requested task or PR, report verified
  evidence/limitations and the exact next action, then stop. Do not start the next task, create
  automations, or schedule wake-ups on your own.
- Enable only when either:
  1. **The current user explicitly asks** for non-stop/autonomous continuation (for example:
     "continue non-stop", "keep chaining PRs until done", "continue until release"); or
  2. **The repository's canonical project instructions explicitly opt in**, for example an
     `AGENTS.md` statement or `"execution": {"non_stop": true}` in `specs/state.json`
     (`check_state.py` validates this optional boolean).
- An unfinished task list, a non-empty `next_action`, prior-session chatter, an existing
  automation, or loading this skill is **not** opt-in. Do not infer consent from a backlog.
- A current user instruction to disable or limit the mode overrides project opt-in. The user can
  bound it by task/PR count, scope, time, or stop conditions.
- If not enabled: do not create or modify automation/background wake-ups and do not continue past
  the requested task boundary.

## What changes when enabled

- Continue through the authorized queue instead of stopping after a green PR while eligible,
  authorized work remains. Treat project rules, user limits and safety gates as unchanged.
- After each merge/checkpoint: pull `main`, verify required gates, update `specs/state.json`
  (`next_action`), select the next authorized task from the canonical spec/plan/tasks, open the
  next short-lived branch/PR, and repeat. Do not ask again for already-authorized steps.
- Keep each change coherent and small; preserve tiering, test-first rules, traceability,
  independent verification, review and release/deploy separation. Non-stop does not waive
  approvals, redaction, allowlists or evidence.
- Keep long tests, scans or CI waits in background jobs when useful, and do non-overlapping
  authorized work while they run. Do not busy-wait, poll rapidly or fabricate progress.
- If a milestone or blocker needs human visibility, report it concisely in chat and leave the
  durable state + exact next action in the repository.

## Wake-up and turn boundaries

- Use **automation/background wake-up only**: a harness-native one-shot scheduled prompt or a
  background job/agent completion notification tied to a concrete event (CI result, long test,
  market/session open, timed external gate).
- **Do not use `/loop`, recurring self-prompt loops, or timer polling** as this method. Do not
  create wake-ups just to stay busy; every wake-up must have a concrete trigger and a cleanup.
- Before ending a turn on a wait: record the exact `next_action`, current branch/PR and verified
  state; schedule a bounded one-shot wake-up only if the mode is enabled, the harness supports
  it and it is useful. If no wake-up mechanism is available, stop and report the blocker.
- On wake-up, re-read `AGENTS.md`/project instructions, `specs/state.json`, task/plan and
  `git status`/log; re-check that preconditions still hold. Do not assume an earlier turn's
  context or stale gate results; clean up the trigger after it fires.

## Stop and pause conditions (always apply)

Pause/stop and record the blocker + next action instead of forcing another PR or wake-up when:

- an external/owner authorization, approval, credential, independent verifier, review or
  owner-present live/session gate is missing;
- a mandatory tool or service is unavailable, or the same gate fails three times without a clear
  cause; the constitution/ADR contradicts the task; an acceptance criterion is untestable; or
  requirements conflict;
- secrets, private data or live/financial safety would be exposed or touched outside the
  authorized allowlist; an irreversible/destructive action lacks authorization;
- scope is complete or no eligible authorized work remains. Do not create churn, speculative
  tasks or extra PRs to keep a chain alive.

Release tags, deployments and publications remain separate gates: non-stop may prepare the
release candidate and chain authorized PRs, but never tags/deploys/publishes without the required
evidence and authorization.

## Durable continuity ledger

Keep continuation in repository state, not chat memory:

- `specs/state.json`: current phase/feature, `next_action`, branch, merge/CI/evidence links and
  `execution.non_stop` opt-in flag.
- `specs/<feature>/tasks.md` + spec/plan: next authorized task and acceptance/test.
- `docs/verification/`: commands, results, limitations, wake-up ids and exact blockers.
- Update state/evidence after every merge and before any scheduled wait; clear one-shot
  automations when finished. A new agent session should be able to resume from the repository
  alone.
