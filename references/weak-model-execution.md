# Executing with weaker or cheaper models

A strong model may author the specs while a weaker model implements them. The specs, repository and tooling must then carry the intelligence: the executor should be able to succeed by following explicit steps and being checked by scripts, not by judgment calls.

## 1. If you are writing specs for a weaker executor

- **Small and scoped**: one concern per file (target < 150 lines); one task = roughly one hour, <= 5 files, one commit. Split anything larger.
- **Concrete**: exact names, paths, interfaces, values (hex colors, sizes, timeouts, limits) instead of adjectives. Include a short example of expected input/output for non-obvious logic.
- **Ordered**: dependencies stated; the first tasks produce something runnable; the riskiest assumptions are tested early (a spike task with an ADR as output).
- **Closed or explicitly open**: every ambiguity either gets a safe default or an "agent must finalize -> record an ADR" instruction with the decision criteria.
- **Checkable**: every task has an acceptance criterion and a command that verifies it; prefer scripts (lint, traceability, state check) over prose judgment.
- **Defensive**: list forbidden actions (force-push, global installs, publishing, touching other projects), stop conditions, and what to do when blocked (write to `docs/open-questions.md`, continue with the default, or stop).
- **Self-contained**: do not assume the executor remembers earlier chat; the repository is the memory (`AGENTS.md`, `specs/state.json`, verification records).

## 2. If you are the weaker executing agent

1. At the start of every task re-read `AGENTS.md`, `specs/state.json`, the active task, its spec and plan. Do not work from memory of earlier turns.
2. Work on **one task**. If the task seems too big or ambiguous, stop and split or record the question; do not widen scope.
3. Do not invent facts, APIs, library behavior, credentials or requirements. Verify against installed versions and docs in the repo; if unknown, mark `OPEN` and apply the documented safe default.
4. Write the failing test first where the task requires it; then the smallest change that passes.
5. Run the exact gate commands listed in `AGENTS.md`; paste real output into the verification record; never claim a gate you did not run.
6. Do not certify your own gates. If the task requires independent verification (parity, security, release), request it by recording the need and stopping.
7. Update the task, traceability, state and next action before ending. Leave the tree clean or document the WIP.
8. Escalate instead of improvising on: security/crypto design, data migrations, money logic changes, conflicting requirements, repeated gate failures, anything outside the task's files.

## 3. Context hygiene

- Keep working context small: open only the files named by the task plus what discovery shows are callers/tests.
- After finishing a task, summarize into `state.json`/verification, not into chat. A new session must be able to continue from the repository alone.
- Prefer generated indices (code graph, traceability tables) over pasting large files.

## 4. Harness prompts (adapt)

**Start/resume task:** "Read AGENTS.md and specs/state.json. Continue with the first unchecked task. Follow the task loop. Stop on any stop-condition and report."

**Review (different model or fresh session):** "You did not write this change. Review the diff against the task's acceptance criteria and the constitution. List defects, missing tests, scope creep and unverified claims. Do not fix; report."

## 5. Quality control for weak executors

- Use a stronger or different model (or the owner) for: spec review, ADR approval, security-sensitive diffs, parity/release gates, and design-gate screenshot review.
- Sample tasks for review: the first task of each phase, anything touching money/security/data, and any task that needed more than one retry.
- Track repeated failure patterns; promote them into `AGENTS.md` rules or scripted checks so they stop recurring.

## 6. Stop conditions (report, do not push on)

Mandatory tool unavailable; constitution or ADR contradiction; untestable acceptance criterion; possible secret or personal-data exposure; irreversible action without authorization; same gate failing three times without a clear cause; requirement conflict you cannot resolve with a documented default.
