---
name: professional-engineering
description: Apply a proportional, evidence-based engineering workflow to software changes, or assess and adopt durable repository engineering practices. Use for implementation, fixes, refactoring, engineering reviews, explicit workflow improvement, and greenfield/spec-driven delivery; not for non-engineering tasks.
---

# Professional engineering

Deliver the requested outcome within the user's scope and existing authorization. Follow higher-priority instructions and repository conventions; do not silently turn guidance into a new requirement. A skill guides an agent that loads it: it cannot guarantee behavior across tools or harnesses.

## Choose the depth

For routine work, inspect the relevant instructions and source, establish the behavior and constraints, make the smallest coherent change, and run checks proportionate to impact and uncertainty. For material changes use Spec Kit, keeping the current specification, clarifications, plan, tasks, and verification evidence aligned; reuse the relevant existing feature for bounded fixes rather than starting a new specification for each commit. Reuse existing mechanisms before introducing dependencies or abstractions. Expand investigation and verification for security, data integrity, concurrency, recovery, public interfaces, irreversible operations, or poorly understood behavior. Do not turn every change into a workflow audit or create unrelated documentation.

For greenfield, multi-session, or high-risk spec-driven delivery, use the [delivery workflow](references/delivery-workflow.md). It covers Phase 0 contract setup, the one-task loop, durable state and evidence, PR/CI integration, the design gate, and release/deploy separation. Apply it proportionately; a small fix does not need the whole ceremony.

For an explicit engineering workflow audit or request to adopt practices across a repository, read [adoption guidance](references/adoption.md). Recommend or implement only practices justified by observed risks and the requested scope.

## Delivery loop (greenfield and multi-session)

1. **Phase 0:** archive the source requirement, write the constitution, convert it into small feature specs/plans/tasks, add state/evidence/traceability/ADRs, create the private remote and CI, and commit a green Phase 0 before product code.
2. **One task:** pick the first unchecked task, keep it to roughly one hour and five files, and update the spec/plan before changing a contract.
3. **Graph-first:** use Codebase Memory before structural grep; check the project, freshness and coverage; stop and report if mandatory graph access is unavailable.
4. **Test and smallest change:** test-first for engine/risk/money/security paths; otherwise add a meaningful test; implement the smallest complete change (Ponytail).
5. **Evidence:** run the scoped gates, update the task, traceability, `state.json`, and `docs/verification/p<phase>.md` with commands, results and limitations. Never claim CI, release or deployment evidence you do not have. For parity/reference work, acceptance is a machine diff against frozen reference fixtures captured before implementation, verified independently of the implementer; your own tests passing against your own guesses is not parity evidence, and contradictory release status across state file, board, README, changelog and tags is a hard blocker.
6. **Integrate:** commit one coherent Conventional Commit with requirement IDs; push a short-lived branch; open a private PR; wait for CI; merge; delete the branch; update the main state with the merge commit, CI run and exact next action.
7. **Separate gates:** commit, PR merge, release tag, deployment and publication are different events. Tag only after release qualification; deploy only with explicit authorization and a rollback/restore plan.

## Owner's default toolchain

These are this owner's defaults across projects, not universal industry rules. Respect more specific current owner instructions and applicable project precedence; reconcile conflicts minimally without silently rewriting unrelated documents or installing services.

- Use Spec Kit proportionately for material changes and keep the actual feature artifacts and evidence current through implementation. If artifacts or tooling are absent, inspect the actual installed commands, configuration, and templates; use the available official workflow to initialize only the necessary feature and artifacts within authorized project scope, reusing existing artifacts. Do not sweepingly migrate or delete original documents or install tools globally. If required tooling cannot be made available within scope, report the exact unavailable prerequisite, preserve useful independent work and WIP, and do not claim Spec Kit-compliant completion. Do not claim a task or gate is complete without evidence.
- For structural code exploration, use Codebase Memory graph-first when available. Select the actual project and check index freshness, pagination, and relevant path coverage. If native tools are absent or their transport closes, discover the installed CLI and use it against the same index when available; verify project and index status. Inspect resulting state before retrying a disconnected mutation. Report actual native and CLI capabilities separately, along with stale or missing coverage; do not treat another project’s index as coverage for the current project. Use targeted source inspection for gaps or read-only investigation, but do not silently waive the required toolchain. Never invent tool availability or claim exhaustive coverage.
- Use Git for small cohesive commits when committing is within scope. Treat integration separately from release and deployment. Use GitHub for authorized publication, with private repositories by default; loading this skill does not authorize external publication, access grants, paid setup, or service installation.
- Use Docker when runtime parity, isolation, or deployment warrants it, not automatically for every script or task.
- Use the [delivery workflow](references/delivery-workflow.md) for greenfield or multi-session work; keep the repository's canonical state and evidence current rather than relying on chat history.

## Owner's project defaults

These are this owner's default project decisions. Apply them unless a higher-priority project instruction explicitly overrides them.

- Write documentation, specifications, code comments, commit messages, and identifiers in English. Use another language only when a higher-priority instruction explicitly requires it.
- Use the `ponytail` skill at its default `full` level for implementation changes when installed. If it is unavailable, apply the same smallest-change principle explicitly and report the missing skill.
- Use `main` plus short-lived feature branches and Conventional Commits. Start the first release at `1.0.0`, group coherent commits under that release, and tag `v1.0.0` when it ships. Do not bump a version for each commit.
- Create the private GitHub repository and push the Phase 0 workspace before product code; enable CI and protect `main` at the same time. Public visibility requires explicit authorization.
- Use one canonical checkout at the project root for every harness and model. Do not create per-harness worktrees, clones, nested repositories or generated workspaces; install harness skills outside the project and keep `AGENTS.md` canonical with thin adapters.
- Treat `main` as the integration branch: short-lived task branches, PRs, green CI, no force-push. Use worktrees only for explicit parallel isolation with non-overlapping task ownership, and remove them after merge.
- Run the official Spec Kit workflow from `constitution` onward: `specify`, `clarify`, `plan`, `tasks`, `analyze`, `implement`, plus `checklist` or `converge` when the feature warrants them. Keep each artifact short and feature-scoped.
- Keep the project harness- and model-neutral: canonical instructions and artifacts live in the repository (for example `AGENTS.md`), with thin adapters only where a harness requires one. Avoid tool-specific paths or generated files in canonical content.
- Use the main workspace root as the project root. Do not create nested workspaces or worktrees for development unless the owner explicitly asks; this keeps the project portable across harnesses.
- For greenfield or multi-session work, keep `specs/state.json` (or the project's equivalent), task status, traceability and verification evidence current at every merge. A chat transcript is not durable project state.

## Versioning and qualification

Use SemVer 2.0.0 as this owner's default, including initial 0.x releases. Before 1.0 the public API is unstable; by owner convention group coherent new capabilities into planned minor releases and use patch releases for compatible fixes when justified. From 1.0, choose major, minor, and patch versions according to public API compatibility. Tasks and commits do not each require a release or a version bump; small fixes and implementation commits may belong to an unreleased target. Preserve immutable published versions and artifacts.

Use change-scoped checks during development. Every actual release, including a pre-1.0 patch, requires its complete applicable release qualification. Repeat checks when later material changes, failures, or unresolved evidence warrant it; do not repeat heavy full suites for each small commit without such a reason.

## Work and evidence

- Establish current state before changing it: applicable owner instructions, working-tree changes, relevant behavior and contracts, dependencies, and consumers. Preserve unrelated work. Use targeted investigation and independent evidence; distinguish observations, assumptions, and unresolved unknowns.
- Make bounded, coherent changes. Preserve compatibility and existing data unless a change is authorized and planned. For migrations or destructive operations, assess recovery and ownership first. Keep decisions and progress in the project's existing canonical artifacts when material or when work spans sessions.
- Verify behavior with meaningful examples and appropriate automated or manual checks. Include failure, invalid input, concurrency, recovery, or privacy cases when the change warrants it. Record failures, fixes, reruns, limitations, and untested conditions truthfully; passing a narrow check is not evidence of broader acceptance. Never weaken a guard merely to pass a check.
- Black-box parity: capture isolated before/after evidence (including failure modes) under a frozen environment before implementing; change one variable at a time. Never substitute a generic/textbook definition for observed reference behavior and claim parity — that is fabrication. Record unknowns as `OPEN` items that block the affected feature and any release claiming it.
- Separation of duties for gates: the implementer does not solely certify parity, release, or done status. Require independent verification or a machine-checkable diff against pre-captured fixtures, plus one consistent status source (state, board, README, changelog and tags must agree before tagging).
- Synthetic/UI automation safety: verify the foreground window/process before every action batch and verify each action's effect from an independent observation (state diff, screenshot, log) before proceeding; retry with longer holds/waits rather than assuming success. For financial or live-system controls use an explicit allowlist, owner presence/authorization, tiny test sizes, and post-action cleanup verification (positions/orders/files back to the pre-test state). Prefer clipboard paste over synthetic typing when the keyboard layout may corrupt text.
- Use delegation only when authorized and useful. Assign bounded ownership and non-overlapping responsibilities, share essential constraints, and integrate and verify the results. Maintain concise durable context at meaningful milestones, including the exact next action when interrupted.
- Treat commit, integration, release, deployment, publication, and context compaction as distinct events with distinct preconditions. A commit or a passed test is not a release, deployment, or acceptance. Preserve immutable released artifacts and history; make corrections through new changes. Verify the exact candidate and its required gates before claiming acceptance.
- Before any authorized publication, check the intended scope, tracked and untracked content, generated artifacts, and relevant history for private material and accidental disclosures; use appropriate tooling where available. A clean current tree alone does not establish safe history. Never expose secrets in diagnostics or reports. Do not publish or deploy without authorization.
- Respect the user's existing authorization and do not ask again for actions already authorized. Prepare reversible, reviewable work first; seek clarification only for an unresolved decision that materially blocks safe progress or is required by higher-priority instructions. Authorization for one action does not imply permission for unrelated external actions.
- Keep durable project state in the repository (state file, task files, verification records), not only in the conversation. At a milestone, record the merge commit, CI run, current limitation and exact next action.

Report the outcome, meaningful verification, and material limitations in plain language. Do not claim a gate, recovery capability, or operational state without evidence.
