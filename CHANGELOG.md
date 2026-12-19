# Changelog

All notable changes to this skill are documented here. This project follows Semantic Versioning 2.0.0.

## [2.1.0] - 2026-12-19

### Added

- Optional, opt-in **non-stop development mode** (`references/non-stop-development.md`):
  continue chaining authorized tasks/PRs across merges and turn boundaries using durable
  `specs/state.json` next actions, background work and concrete one-shot wake-ups.
- Explicit enablement rules: off by default; enabled only by the current user's explicit request
  or a project opt-in (`execution.non_stop: true` in `specs/state.json` / canonical AGENTS).
  Merely having unfinished tasks, `next_action`, prior chat or an existing automation is not
  opt-in.
- Wake-up rule: automation/background wake-up only (one-shot scheduled prompt or completion
  notification); `/loop`, recurring self-prompt loops and timer polling are not part of this
  method.
- `templates/state.json` includes `execution.non_stop: false` (optional boolean validated by
  `scripts/check_state.py`); `templates/AGENTS.md`, `references/delivery-workflow.md`,
  `SKILL.md` and `agents/openai.yaml` document/link the opt-in and default stop boundary.
- `scripts/validate_skill.py` requires the new reference and checks its opt-in/wake-up guard text.

### Changed

- Default behavior stays single-task/PR scope: finish, report evidence/limitations and next
  action, then stop. Non-stop continuation changes behavior only when explicitly enabled.
- Release tags, deployments and publications remain separate gates even in non-stop mode; the
  mode never waives safety, privacy, independent verification or authorization rules.

## [2.0.0] - 2026-12-12

### Why a major release

The skill's operating contract changed: `SKILL.md` no longer carries every rule inline. It now asks the
agent to classify work into tiers and load focused references, and Phase 0 now expects concrete
artifacts (templates and checks). Agents and repositories that relied on 1.x layout (parity rules
inside `delivery-workflow.md`, no tiering, no templates) must re-read the new structure. All 1.x rules
are preserved; see "Migration".

### Added

- **Tiers (T0-T3)** replacing "choose the depth": explicit ceremony per risk level with escalation signals.
- `references/requirements-and-srs.md`: clarification protocol (one batch of blocking questions with
  safe defaults), SRS structure, requirement quality rules, review checklist, Spec Kit conversion.
- `references/architecture-and-design.md`: modular monolith, ports and adapters, data/API/jobs/config/
  reliability/observability principles, ADR discipline, design review checklist.
- `references/testing-and-quality-gates.md`: risk-to-evidence table, test-first domains, CI honesty,
  gate matrix per stack, evidence record.
- `references/security-privacy.md`: lightweight threat model, identity and tenant isolation, secrets and
  envelope encryption, privacy, hardening, supply chain, regulated-domain handling, publication scans.
- `references/ui-ux-design-gate.md`: identity and token decisions in the spec, component/state discipline,
  motion, accessibility, i18n/RTL, performance budgets, design gate, anti-slop checklist.
- `references/weak-model-execution.md`: how to write specs for weaker executors and how weaker agents
  should execute, context hygiene, harness prompts, review and escalation, stop conditions.
- `references/release-and-operations.md`: release qualification checklist, deployment authorization,
  migrations, backups and restore drills, runbooks, SLOs, maintenance, post-release verification.
- `templates/`: `AGENTS.md`, constitution, spec, plan, tasks, ADR, open questions, verification record,
  PR template, `state.json`, SRS skeleton.
- `scripts/`: `check_traceability.py` (requirement -> task -> test, generates `specs/traceability.md`),
  `check_state.py` (state schema, source hash, release/VERSION/CHANGELOG/tag consistency),
  `validate_skill.py` (lints this skill).
- Handoff/resume protocol, stop conditions, hotfix and mid-flight requirement-change rules in the
  delivery workflow.
- `.gitattributes` (LF line endings) and Linux/macOS install instructions.

### Changed

- Parity rules moved verbatim in substance to `references/evidence-first-parity.md` and gained an
  acceptance checklist; `SKILL.md` keeps the anti-fabrication and separation-of-duties rules inline.
- Delivery workflow Phase 0 gains step 0 (settle and approve requirements) and references templates/scripts.
- Owner defaults are labelled overridable by `AGENTS.md` so public adopters can adapt them.
- Skill files now use LF line endings (1.x used CRLF).

### Migration from 1.x

- No 1.x rule was removed. If you cited `delivery-workflow.md` for parity rules, use
  `evidence-first-parity.md`.
- For existing T3 projects: copy `scripts/check_traceability.py` and `scripts/check_state.py`, add them to CI,
  and adopt the task/state formats in `templates/` (tasks need `**Requirements**` and `**Status**` lines).

## [1.4.0] - 2026-12-12

### Added

- Evidence-first parity workflow for black-box references (`references/delivery-workflow.md`):
  frozen-environment isolated captures (before/after plus failure modes), golden fixtures, and
  machine-diff acceptance instead of self-authored tests as parity proof.
- Anti-fabrication rule: implementing a textbook/standard version of a reference feature and
  claiming parity is fabrication; unknowns stay `OPEN` and block the affected feature and any
  release claiming it.
- No self-certification: parity and release gates require verification independent of the
  implementer (fixture diff or separate verifier), and release status must be consistent across
  state, board, README, changelog and tags — contradiction is a hard blocker.
- GUI/synthetic-automation safety: verify the foreground window before action batches, verify
  each action's effect by independent observation, prefer clipboard paste over synthetic typing
  under non-English keyboard layouts, allowlist financial/live controls, and verify cleanup
  counts after live tests.
- Evidence redaction before sharing: strip account/secret-adjacent rows from raw dumps and
  verify the redacted copy before external use.
- `references/adoption.md`: audit questions for self-certified gates, contradictory release
  status, and guessed-standard implementations presented as parity.

### Notes

- Backward-compatible with 1.3.0. These gates come from a failed clean-room clone whose agent
  self-certified guessed implementations as a complete `1.0.0` release while its own status
  documents disagreed; the rules above exist so that failure mode cannot pass silently again.

## [1.3.0] - 2026-12-05

### Added

- Remote-first Phase 0: create the private GitHub repository, push the scaffold and CI, protect
  `main` with required checks, and record the remote/branch before product code.
- One canonical checkout/workspace at the repository root for every harness and model; no
  per-harness worktrees, clones, nested repositories or generated workspaces.
- `main` as the integration branch with short-lived task branches, PRs, green CI and no
  force-push; multi-agent branch/file ownership and an explicit worktree policy.
- README and adoption guidance for the remote-first and multi-harness rules.

### Notes

- Backward-compatible with 1.2.0. Private-by-default and explicit owner authorization for public
  visibility, access grants and service installation are unchanged.

## [1.2.0] - 2026-12-05

### Added

- `references/delivery-workflow.md`: the proven Phase 0 -> one-task loop -> durable state/evidence
  -> PR/CI/merge -> release/deploy separation workflow for greenfield and multi-session projects.
- `SKILL.md`: a concise delivery loop, an owner default for greenfield/multi-session work, durable
  repository state guidance, and a pointer to the new reference.
- `references/adoption.md`: adopts the delivery workflow as the target when a greenfield or
  spec-driven project is asked to adopt durable practices.

### Notes

- Backward-compatible: small fixes still use proportional depth and do not need the full ceremony.
- The workflow encodes lessons from a real Spec Kit delivery: small tasks, graph-first discovery,
  evidence-backed gates, a generated constitution mirror, requirement traceability, private PRs,
  and explicit separation of commit, merge, release and deployment.

## [1.1.0] - 2026-12-03

### Added

- Owner project defaults: English documentation and comments; Ponytail `full`; `main` plus short-lived feature branches with Conventional Commits; first release `1.0.0` and `v1.0.0` tag; Spec Kit from `constitution`; harness- and model-neutral project instructions; main workspace root as project root.

### Notes

- The pre-existing unversioned content is treated as the `1.0.0` baseline. This is a backward-compatible addition, so the version is `1.1.0`.
- The version is also recorded in `VERSION`; `SKILL.md` frontmatter stays limited to standard fields for cross-harness compatibility.
