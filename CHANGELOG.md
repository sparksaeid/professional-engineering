# Changelog

All notable changes to this skill are documented here. This project follows Semantic Versioning 2.0.0.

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
