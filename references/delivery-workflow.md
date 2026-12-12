# Spec-driven delivery workflow

Use this workflow for greenfield products, multi-session work, or changes where a wrong result is
expensive. Scale it down for a small fix; never skip inspection, tests, or evidence for a risky
change. Artifact names are examples: adapt them to the repository instead of copying ceremony the
team cannot maintain.

## Phase 0: contract before code

1. **Archive the source.** Keep the SRS/spec verbatim in the repository, record its hash, and point
   specifications at it. The source is evidence, not a file to silently rewrite.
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
5. **Add durable state.** `specs/state.json` records phase, active feature, next action, release
   and deploy flags, environment, owner decisions, PR/CI references and evidence links. Update it
   at every meaningful merge. `docs/verification/p<phase>.md` records commands, results,
   limitations and evidence; a checked task without evidence is not done.
6. **Generate traceability.** `specs/traceability.md` maps every requirement to its spec, task and
   test. A script extracts requirement definitions from specs and task blocks and fails on missing
   or stale mappings. Run it in pre-commit and CI. Add a route-table IDOR gate when the project
   exposes user-scoped resources: every parameterized route needs a cross-tenant case.
7. **Record uncertainty and decisions.** Put ambiguities and safe defaults in
   `docs/open-questions.md`; put accepted technical decisions in `docs/adr/`. Do not invent facts
   silently.
8. **Publish canonical agent instructions.** `AGENTS.md` (or the repository's equivalent) is the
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

## Evidence-first parity work (black-box references)

Use when replicating a reference product whose behavior must be observed (legacy app, vendor
plugin, trading EA, closed binary). The failure mode this prevents: an agent guesses textbook
implementations, writes tests against its own guesses, marks everything done, and tags a release
while its own status documents quietly disagree.

- **Freeze the environment first:** build/version, screen/DPI/window layout, profile/template,
  inputs preset (hashed), market/system state. Record it in every capture manifest; a change
  aborts comparability.
- **Capture before coding:** for each control/tool, baseline capture -> one action -> capture ->
  undo -> capture. Include failure modes (rejected orders, network down, empty data, closed
  market) as first-class evidence; clones must reproduce failures and messages, not only happy
  paths.
- **Keep machine-readable fixtures:** object/state dumps (names, types, coordinates, colors,
  texts, tooltips), input data series, and screenshots. Convert dumps to golden fixtures the
  implementation is diffed against within recorded tolerances.
- **One variable at a time, verified:** after each synthetic/UI action, confirm the intended
  state change from an independent observation (dump diff, screenshot, log line) before the next
  action. If the effect is absent, retry with longer holds/waits and re-verify; never assume a
  click worked. Verify the foreground window/process before every batch — clicks into the wrong
  window are a real hazard.
- **Anti-fabrication:** if the evidence does not determine a rule, it is `OPEN`. Implementing the
  standard/textbook version of an unobserved feature and calling it parity is fabrication, even
  if your own tests pass.
- **No self-certification:** parity/release acceptance needs a fixture diff or a verifier who is
  not the implementer. Self-authored tests prove internal consistency only.
- **Live/financial safety:** explicit control allowlist, owner presence/authorization per
  session, smallest test sizes, cleanup after every test (cancel/close everything you opened),
  and count verification (positions/orders/files) before and after. External activity on shared
  accounts pauses automation; never touch other owners' objects (e.g. magic 0) to make a test
  pass.
- **Redact before sharing:** raw dumps can contain account ids, ticket history and
  license-adjacent text. Strip those rows/fields, skip screenshots with private text, and
  grep-verify the shared copy before sending it to any external model or service.
- **Keyboard/layout hazard:** synthetic typing follows the active keyboard layout and can garble
  identifiers (observed: a Persian layout corrupting a preset filename). Prefer clipboard paste;
  verify typed values by screenshot/read-back before applying.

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
screens. Review `/design` (or equivalent) in light/dark and both locales, capture screenshots and
fix the anti-slop checklist first. A feature screen built before this gate is rework, not speed.

## Release and deployment

- Keep one unreleased target version; group coherent commits under it. Tag only after the complete
  release qualification passes. A tag is not a deployment.
- Deployment is a separate, explicitly authorized step with a rollback and restore plan, backups,
  least-privilege secrets and an isolated compose/project/port/domain footprint.
- On a shared host, never edit another product's containers, volumes, Caddy block, systemd units or
  data. Verify isolation with config and a dry run.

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
- Parity anti-patterns: tagging a release while status documents disagree; claiming parity from
  self-written tests; shipping the textbook version of an unobserved feature; clicking through an
  unverified foreground window; synthetic typing under a non-English keyboard layout without
  read-back; leaving test orders/positions/files behind after a live test; sharing raw dumps
  without redaction.
