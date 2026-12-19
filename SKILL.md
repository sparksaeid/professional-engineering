---
name: professional-engineering
description: Apply a proportional, evidence-based engineering workflow to software work. Tier the change, then implement, fix, refactor, review, or run greenfield/spec-driven delivery (SRS to Spec Kit, small test-first tasks, security, UX design gate, durable state, separate commit/merge/release/deploy gates). Also for workflow audits and adoption. Optional non-stop continuation is off unless explicitly opted in by the user or project. Not for non-engineering tasks.
---

# Professional engineering

Deliver the requested outcome within the user's scope and existing authorization. Precedence: current user instructions > the repository's canonical instructions (`AGENTS.md` or equivalent) > this skill. Do not silently turn guidance into a new requirement. A skill guides an agent that loads it; it cannot guarantee behavior across tools or harnesses, so prefer executable checks (see `scripts/`) over promises.

## 1. Pick the tier first

Classify the change before acting; state the tier in one line. Escalate one tier when any risk signal appears: money, security/auth, personal data, concurrency, irreversible or destructive operations, public interfaces, migrations, or poorly understood behavior.

| Tier | Typical work | Required |
|------|--------------|----------|
| **T0 Trivial** | typo, comment, text/config tweak | inspect, change, quick check, commit |
| **T1 Routine** | bug fix, small feature inside existing structure | reproduce or test first, smallest change, scoped gates, evidence in commit/PR |
| **T2 Material** | new feature, public interface, schema/migration, cross-module refactor | Spec Kit feature artifacts (spec, plan, tasks), ADR for decisions, scoped + integration gates, contract updated before code |
| **T3 High-risk / greenfield / multi-session** | new product, financial/security/data-critical work, parity clones, long-running delivery | full [delivery workflow](references/delivery-workflow.md): Phase 0, durable state, traceability, independent verification, release qualification |

A small fix never needs the T3 ceremony; never skip inspection, tests, or evidence for risky work.

## 2. Core loop (all tiers, scaled)

1. **Establish state**: owner instructions, working tree, relevant source and contracts, dependencies, consumers. Preserve unrelated work. Separate observations, assumptions, unknowns.
2. **Discover graph-first** (T2+): use Codebase Memory before structural grep; verify project, freshness and coverage; if mandatory graph access is unavailable, stop and report.
3. **Define done**: observable acceptance criteria and the test that proves them. Change the contract (spec/plan/ADR) before code when behavior or an interface changes.
4. **Test first** for engine, risk, money, security, data-integrity, concurrency and recovery paths; otherwise add the smallest meaningful test. Reproduce a bug before fixing it.
5. **Smallest complete change** (Ponytail). Reuse existing mechanisms; no speculative abstraction, dependency or unrelated cleanup.
6. **Run scoped gates** ([testing and gates](references/testing-and-quality-gates.md)); record commands, results, limitations. Never weaken a guard to pass a check.
7. **Integrate**: one coherent Conventional Commit with requirement IDs, short-lived branch, PR, green CI, merge, update durable state.
8. **Keep gates separate**: commit, merge, release tag, deployment and publication are different events with different preconditions.
9. **Optional non-stop continuation (off by default):** only when explicitly opted in by the current user request or explicit project opt-in, continue to the next authorized task/PR after merge/checkpoint and use `automation/background wake-up` for concrete waits. Otherwise stop after the requested task/PR and report the exact next action. Never use `/loop` or self-start wake-ups without that opt-in. See [non-stop-development.md](references/non-stop-development.md).

## 3. Reference map (read only what the task needs)

| When | Read |
|------|------|
| Greenfield, multi-session, high-risk delivery; Phase 0; task loop; state; PR/CI | [delivery-workflow.md](references/delivery-workflow.md) |
| Writing, reviewing or clarifying an SRS/requirements; converting it to Spec Kit | [requirements-and-srs.md](references/requirements-and-srs.md) |
| Structure, boundaries, APIs, config, jobs, observability, reliability, ADRs | [architecture-and-design.md](references/architecture-and-design.md) |
| Choosing tests and gates, CI honesty, test-first domains | [testing-and-quality-gates.md](references/testing-and-quality-gates.md) |
| Auth, secrets, tenant isolation, crypto, logging, supply chain, privacy, publication scans | [security-privacy.md](references/security-privacy.md) |
| User-facing UI/UX, design tokens, motion, accessibility, i18n/RTL, design gate | [ui-ux-design-gate.md](references/ui-ux-design-gate.md) |
| A weaker or cheaper model will execute the specs, or you are writing specs for one | [weak-model-execution.md](references/weak-model-execution.md) |
| Releases, versions, changelog, deployment, rollback, backups, runbooks | [release-and-operations.md](references/release-and-operations.md) |
| Replicating or replacing a black-box reference (clones, vendor plugins, EAs) | [evidence-first-parity.md](references/evidence-first-parity.md) |
| Auditing or adopting practices in an existing repository | [adoption.md](references/adoption.md) |
| Starting a project or feature | files in [templates/](templates/) |
| Enforcing rules mechanically | [scripts/](scripts/) (`check_traceability.py`, `check_state.py`, `validate_skill.py`) |
| Explicitly enabled non-stop continuation across tasks/PRs, wake-ups and stop rules | [non-stop-development.md](references/non-stop-development.md) |

## 4. Owner's default toolchain

These are this owner's defaults across projects, not universal industry rules. Respect more specific current owner instructions and project precedence; reconcile conflicts minimally without silently rewriting unrelated documents or installing services. Public adopters: override any default in your `AGENTS.md`.

- Use Spec Kit proportionately for material changes and keep the real feature artifacts and evidence current through implementation. If artifacts or tooling are absent, inspect the installed commands, configuration and templates; use the official workflow to initialize only the necessary feature within authorized scope, reusing existing artifacts. Do not sweepingly migrate or delete original documents or install tools globally. If required tooling cannot be made available, report the exact unavailable prerequisite, preserve useful independent work and WIP, and do not claim Spec Kit-compliant completion. Do not claim a task or gate complete without evidence.
- For structural code exploration use Codebase Memory graph-first when available. Select the actual project and check index freshness, pagination and relevant path coverage. If native tools are absent or their transport closes, discover the installed CLI and use it against the same index; verify project and index status. Inspect resulting state before retrying a disconnected mutation. Report native and CLI capabilities separately, along with stale or missing coverage; another project's index is not coverage for this one. Use targeted source inspection for gaps, but never silently waive the required toolchain, invent tool availability, or claim exhaustive coverage.
- Use Git for small cohesive commits when committing is in scope. Use GitHub for authorized publication, private by default; loading this skill does not authorize external publication, access grants, paid setup or service installation.
- Use Docker when runtime parity, isolation or deployment warrants it, not for every script.

## 5. Owner's project defaults

Apply unless a higher-priority project instruction overrides them.

- Write documentation, specifications, code comments, commit messages and identifiers in English; user-facing UI text follows the product's locale requirements.
- Use the `ponytail` skill at `full` level for implementation changes when installed; otherwise apply the same smallest-change principle explicitly and report the missing skill.
- `main` plus short-lived feature branches; Conventional Commits. The first release is `1.0.0`; group coherent commits under it and tag `v1.0.0` when it ships. No version bump per commit.
- Create the private GitHub repository, push the Phase 0 workspace, enable CI and protect `main` before product code. Public visibility needs explicit authorization.
- One canonical checkout at the project root for every harness and model. No per-harness worktrees, clones, nested repositories or generated workspaces; install harness skills outside the project; keep `AGENTS.md` canonical with thin adapters. Worktrees only for explicit parallel isolation with non-overlapping ownership, removed after merge.
- Run the official Spec Kit workflow from `constitution` onward: `specify`, `clarify`, `plan`, `tasks`, `analyze`, `implement`, plus `checklist` or `converge` when warranted. Keep each artifact short and feature-scoped.
- Keep the project harness- and model-neutral: canonical instructions and artifacts in the repository, thin adapters only where required, no tool-specific paths in canonical content.
- For T3 work keep `specs/state.json`, task status, traceability and verification evidence current at every merge. A chat transcript is not durable project state.

## 6. Versioning and qualification

SemVer 2.0.0 including 0.x. Before 1.0 the API is unstable; by owner convention group new capabilities into planned minors and use patches for compatible fixes. From 1.0 choose major/minor/patch by public API compatibility. Tasks and commits do not each need a release. Preserve immutable published versions and artifacts. Use change-scoped checks during development; every actual release, including a pre-1.0 patch, requires its complete applicable qualification ([release-and-operations.md](references/release-and-operations.md)). Repeat checks when later changes, failures or unresolved evidence warrant it.

## 7. Work and evidence rules

- Make bounded, coherent changes; preserve compatibility and data unless a change is authorized and planned. For migrations or destructive operations assess recovery and ownership first.
- Verify with meaningful examples and automated or manual checks; include failure, invalid-input, concurrency, recovery and privacy cases when the change warrants it. Record failures, fixes, reruns, limitations and untested conditions truthfully; a narrow pass is not broad acceptance.
- **Anti-fabrication**: if evidence does not determine behavior, mark it `OPEN` and block the affected feature and any release claiming it; do not substitute a textbook definition for observed behavior.
- **Separation of duties**: the implementer does not solely certify parity, release or done status. Require an independent verifier or a machine-checkable diff against pre-captured fixtures, and one consistent status source (state, board, README, changelog, tags must agree before tagging; contradiction is a hard blocker).
- **Synthetic/UI automation safety**: verify the foreground window/process before every action batch and each action's effect by independent observation before continuing; prefer clipboard paste over synthetic typing under non-Latin keyboard layouts and read values back. For financial or live-system controls use an explicit allowlist, owner presence, tiny test sizes and post-action cleanup verification.
- Delegate only when authorized and useful, with bounded non-overlapping ownership; integrate and verify the results. Keep concise durable context at milestones, including the exact next action when interrupted.
- Before any authorized publication check scope, tracked and untracked files, generated artifacts and history for private material; a clean current tree does not prove clean history. Never expose secrets in diagnostics or reports. Do not publish or deploy without authorization.
- Respect existing authorization; do not re-ask for authorized actions. Prepare reversible, reviewable work first; ask only when an unresolved decision materially blocks safe progress. Authorization for one action does not extend to unrelated external actions.
- Do not claim CI, release, deployment, recovery capability or operational state without evidence.

## 8. Reporting

Report the outcome, the tier used, meaningful verification (commands and results), and material limitations in plain language, plus the exact next action when work remains.
