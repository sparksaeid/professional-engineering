# Spec-driven delivery workflow

Use this workflow for **Tier 3** work (greenfield products, multi-session work, or changes where a
wrong result is expensive; see the tier table in `SKILL.md`). Tier 2 work uses the same loop with
one feature's spec/plan/tasks and no project-wide Phase 0. Scale it down for a small fix; never
skip inspection, tests, or evidence for a risky change. Artifact names are examples: adapt them to
the repository instead of copying ceremony the team cannot maintain. Ready-made starting files live
in `../templates/` and mechanical checks in `../scripts/`.

## Phase 0: contract before code

0. **Settle the requirements first.** If no reviewed SRS exists, write or clarify one using
   [requirements-and-srs.md](requirements-and-srs.md); the owner approves it before conversion.
   Resolve blocking ambiguities in one batch of questions; record safe defaults for the rest.
1. **Archive the source.** Keep the SRS/spec verbatim in the repository (`docs/source/`), record its
   SHA-256, and point specifications at it. The source is evidence, not a file to silently rewrite.
   Later changes go through a new dated SRS revision plus an ADR, not a silent edit.
2. **Write a short constitution.** Capture non-negotiable principles, security/privacy, financial
   or data correctness, quality gates, versioning and the definition of done. If Spec Kit reads a
   mirror path (for example `.specify/memory/constitution.md`), keep one editable canonical file
   and generate the mirror with a checked script; never hand-edit both.
3. **Map features, not one giant spec.** Create `specs/NNN-name/{spec,plan,tasks}.md`: WHAT/WHY,
   HOW, and ordered work. Keep each file small and one concern per file. Copy requirement IDs
   (`FR-*`, `NFR-*`, `SEC-*`, `UX-*`) into specs; add acceptance scenarios, success criteria,
   out-of-scope and assumptions.
4. **Make tasks small.** Each task has an ID, goal, at most about five files, acceptance criteria,
   a test, requirement IDs, dependencies and optional `[P]`. Target roughly one hour; split larger
   work. One task at a time.
5. **Add durable state.** `specs/state.json` (validate with `scripts/check_state.py`) records phase, active feature, next action, release
   and deploy flags, environment, owner decisions, PR/CI references and evidence links. Update it
   at every meaningful merge. `docs/verification/p<phase>.md` records commands, results,
   limitations and evidence; a checked task without evidence is not done.
6. **Generate traceability.** `specs/traceability.md` maps every requirement to its spec, task and
   test. A script extracts requirement definitions from specs and task blocks and fails on missing
   or stale mappings (`scripts/check_traceability.py`). Run it in pre-commit and CI. Add a route-table IDOR gate when the project
   exposes user-scoped resources: every parameterized route needs a cross-tenant case.
7. **Record uncertainty and decisions.** Put ambiguities and safe defaults in
   `docs/open-questions.md`; put accepted technical decisions in `docs/adr/`. Do not invent facts
   silently.
8. **Publish canonical agent instructions** (start from `templates/AGENTS.md`). `AGENTS.md` (or the repository's equivalent) is the
   harness-neutral entry point: read order, build order, commands, quality gates, forbidden
   actions, security rules. Harness-specific adapters stay thin and non-authoritative.
9. **Bootstrap delivery, remote first.** Add CI, pre-commit, secret scanning, dependency audits,
   local services, lockfiles and the smallest useful Docker/runtime setup. Create the **private**
   GitHub repository now, push `main`, enable CI and protect `main` with required checks. Record
   the remote URL, default branch and active workspace in `state.json`. Commit and verify Phase 0
   before product code. The first product commit starts only after this gate.

## One remote, one workspace, many agents

- **Remote first.** Create the private repository in Phase 0, push the scaffold and CI, protect
  `main` with required checks, and record the remote URL/default branch in `state.json`. Do not
  wait until the product is "ready" to connect the remote.
- **One canonical checkout.** The project root is the repository root. Use the same checkout for
  every harness and model. Do not create per-harness worktrees, clones, nested repositories or
  generated workspaces; a harness's skill installation lives in the harness config, not in the
  project.
- **`main` is integration.** Work on short-lived task branches and merge through PRs with green CI.
  Do not force-push `main`; keep it runnable. Feature work does not land as direct `main` commits.
- **Multi-agent ownership.** Assign each active task/branch to one writer at a time and keep files
  non-overlapping. Record the active branch/task in the project state. Never edit another agent's
  worktree or branch; integrate through the remote and PR, then update `state.json`.
- **Worktrees only for explicit isolation.** A worktree is justified for owner-approved parallel
  work with disjoint tasks, not because a different harness or model is used. Remove it after
  merge and keep `main` as the canonical workspace.
- **Thin harness adapters.** Canonical instructions live in `AGENTS.md` (or equivalent) in the
  repository. Harness-specific files are adapters only; they do not carry policy, secrets or a
  second copy of the workflow.
- **Visibility is owner-authorized.** Private is the default. Public visibility, access grants,
  paid setup and service installation require explicit authorization.

## The task loop

0. Start from a clean, up-to-date `main`; create a short-lived branch named for the task or
   coherent feature (`001-feature-name`, `T-001-03-auth`).
1. Read the active task, spec, plan, constitution and relevant ADRs; check `git status` and the
   exact next action.
2. **Graph-first discovery.** Select the real Codebase Memory project, check index freshness and
   relevant path coverage, then search symbols, trace callers/callees and read focused snippets.
   If mandatory graph access is unavailable, stop and report the blocker; do not silently develop
   with grep only. Use grep/source for literals, configs and flagged coverage gaps.
3. **Scope.** List callers, tests, fixtures, config, migrations, data and users affected. Identify
   security, privacy, data-loss, concurrency, recovery and irreversible-operation risks.
4. **Test first** for engine, risk, money, security, data-integrity, concurrency and recovery
   paths. Otherwise add the smallest test that would fail for the bug. Reproduce before fixing.
5. **Change the contract first** if behavior or a public interface changes: update spec/plan/ADR,
   then code. Implement the smallest complete change (Ponytail); no speculative abstraction,
   dependency or unrelated cleanup. Preserve compatibility and existing data unless planned.
6. **Run change-scoped gates:** format, lint, types, unit tests, relevant integration/security
   tests, migrations up/down, spec/traceability/constitution checks, secret scan and CI-workflow
   validation. Run the full release qualification only for a release candidate or when impact
   warrants it.
7. **Update artifacts:** tick the task, record evidence and limitations, regenerate traceability,
   update `state.json`, ADR/open questions and changelog when material.
8. **Commit** one coherent Conventional Commit with requirement IDs and an honest body. Do not
   mix unrelated changes.
9. **Push and open a private PR** by default. Put summary, verification, limitations and requirement
   IDs in the body. Wait for CI, fix failures, then merge and delete the branch.
10. **Close the loop on main:** record the merge commit, CI run and exact next action in
    `state.json`/evidence; push and watch the main CI. Report what was verified and what was not.
    By default stop here. Only when non-stop mode is explicitly opted in (see
    [non-stop-development.md](non-stop-development.md)) continue to the next authorized task/PR.
11. If interrupted, leave the repository in a resumable state: clean tree or clearly described
    WIP, current task, evidence and next action.

## Task block template

```markdown
### T-001-03 - Short imperative title
- **Status**: planned | in progress | done YYYY-MM-DD
- **Goal**: one observable outcome.
- **Files**: <= 5 paths.
- **Acceptance**: testable behavior.
- **Test**: test file or command.
- **Requirements**: FR-002, SEC-001.
- **Depends**: T-001-02 or none.
- **Parallel**: [P] when safe.
```

## State skeleton

```json
{
  "phase": 1,
  "current_feature": "001-foundations",
  "phase_status": "in_progress",
  "release": "1.0.0",
  "release_status": "unreleased",
  "deployment_status": "not_deployed",
  "next_action": "Continue T-001-03 on branch 001-foundations-auth.",
  "repository": {
    "remote": "origin",
    "url": "https://github.com/owner/repo",
    "default_branch": "main"
  },
  "branch": "001-foundations-auth",
  "execution": { "non_stop": false },
  "owner_decisions": {},
  "environment": {},
  "evidence": {}
}
```

## Quality gates that proved useful

- Python: `ruff check`, `ruff format --check`, `mypy`, `pytest`, integration tests against a
  disposable Postgres/Redis service, `pip-audit`, migration `upgrade`/`downgrade`/`check`.
- JavaScript/TypeScript: `eslint`, `tsc --noEmit`, unit/component tests, production build, bundle
  budget, Playwright smoke flows at mobile widths in both directions.
- Workflow/repository: `actionlint` on CI YAML, gitleaks on tree and history, pre-commit secret
  scanning, `pre-commit run --all-files`, constitution-mirror sync, traceability check, i18n key
  parity, no secrets in logs/artifacts.
- Keep CI honest: the same command runs locally and in CI; integration services are real
  disposable containers; external providers are faked. A local pass is not CI evidence, and CI is
  not deployment evidence.
- Release-status consistency: state file, board, README, changelog and git tag must agree
  (candidate vs released); any contradiction blocks tagging.
- Fixture parity diff: implementation output vs frozen reference fixtures (object counts, types,
  coordinates, labels, colors) within recorded tolerances. Self-authored expectations are unit
  tests, not parity evidence.
- Evidence redaction scan before external sharing: no account ids, tickets, secrets or license
  data in the shared copy (grep-verified).

## Security, secrets and destructive actions

- Keep real secrets only in ignored `.env`/secret files with strict permissions. Generate strong
  values; never print or echo a real token in logs, reports or chat. Tests use fake tokens.
- Scan the tree and history before publication. `.gitignore` is not a history cleaner.
- Device/browser login belongs to the owner; do not ask for or store credentials. OAuth device
  flows and provider consoles are owner actions.
- Before deleting or rewriting anything external (repository, database, volume, deployment),
  verify the exact target and owner intent, assess recovery/backup, and state the irreversible
  consequence. Do not touch shared/other-project resources.
- Read-only production inspection first; additive, isolated changes. Never restart or prune a
  shared service to make a local test pass.

## Design gate

For user-facing products, build tokens, primitives, states, motion and accessibility before feature
screens. Review `/design` (or equivalent) in light/dark and every locale, capture screenshots and
fix the anti-slop checklist first. A feature screen built before this gate is rework, not speed.
Details: [ui-ux-design-gate.md](ui-ux-design-gate.md).

## Handoff, resume and stop conditions

- Every task ends in a resumable state: clean tree or clearly described WIP, `state.json` updated
  with the exact next action, evidence recorded.
- Non-stop continuation is off by default. If (and only if) explicitly enabled by the current
  user request or project opt-in, follow [non-stop-development.md](non-stop-development.md):
  chain authorized tasks/PRs, use automation/background wake-up only (never `/loop`), update
  `state.json` after every merge and stop at external/safety gates.
- On resume, read in this order: `AGENTS.md`, `specs/state.json`, the active task and its spec/plan,
  the last verification record, then `git status`/`git log -5`. Do not rely on chat memory.
- Stop and report (do not improvise) when: a mandatory tool is unavailable; the task contradicts the
  constitution or an ADR; an acceptance criterion is untestable as written; a secret or personal
  data would be exposed; an irreversible action lacks authorization; the same gate fails three times
  for unclear reasons.
- For weaker executor models follow [weak-model-execution.md](weak-model-execution.md).

## Hotfixes and mid-flight changes

- A production defect: reproduce, regression test, minimal fix on a short-lived branch, full
  qualification of the patch candidate, patch release, then deployment under its own authorization.
- A requirement change mid-phase: update the SRS revision and affected spec/plan/tasks first,
  record an ADR if a decision changes, regenerate traceability, then continue. Never let code lead
  the contract.

## Release and deployment

- Keep one unreleased target version; group coherent commits under it. Tag only after the complete
  release qualification passes. A tag is not a deployment.
- Deployment is a separate, explicitly authorized step with a rollback and restore plan, backups,
  least-privilege secrets and an isolated compose/project/port/domain footprint.
- On a shared host, never edit another product's containers, volumes, Caddy block, systemd units or
  data. Verify isolation with config and a dry run.

## Parity and replication work

For clones, reimplementations and black-box replacements follow
[evidence-first-parity.md](evidence-first-parity.md); its gates are mandatory for that work.

## Scaling and anti-patterns

- Small fix: skip Phase 0 ceremony; still inspect, test, commit and verify. Do not create a new
  specification for every typo.
- Bug fix: reproduce, write a regression test, fix the root cause once in shared code.
- Legacy repository: adopt incrementally at the existing canonical entry point; do not rewrite
  unrelated documents or install global tooling.
- Anti-patterns: giant files/PRs, tasks without tests, claiming CI/deploy, committing secrets,
  feature UI before the design gate, skipping graph discovery when it is mandatory, hiding
  limitations, mixing release/deploy/commit, treating chat history as project state, creating a
  worktree per harness/model, nested repositories, multiple canonical checkouts, force-pushing
  `main`, direct feature commits on `main`, and two agents editing the same branch/worktree.
- Process anti-patterns: converting an unreviewed SRS; letting code lead the contract; one task
  touching many concerns; checking a task without evidence; certifying your own gate; green local
  run presented as CI evidence; undocumented decisions; secrets or personal data in logs.
- Parity anti-patterns are listed in [evidence-first-parity.md](evidence-first-parity.md).
