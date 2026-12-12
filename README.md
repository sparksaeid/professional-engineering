# Professional Engineering Skill

A portable, harness-neutral engineering workflow for AI coding agents. It is built for work where
a wrong change is expensive: small tasks, explicit contracts, evidence-backed gates, durable state,
private-by-default integration, and strict separation of commit, merge, release and deployment.

**Current version: `1.4.0`** — see [VERSION](VERSION) and [CHANGELOG](CHANGELOG.md).

## What this skill emphasizes

- **Proportional depth**: a small fix stays small; a greenfield or high-risk project gets the full
  Spec Kit delivery loop.
- **Spec-driven delivery**: SRS/source -> constitution -> small feature specs/plans/tasks ->
  traceability -> state and verification evidence.
- **Graph-first discovery**: use Codebase Memory for structure, check freshness and coverage, and
  stop explicitly when a mandatory tool is unavailable.
- **Smallest complete change**: apply the Ponytail principle; no speculative abstraction or
  unrelated cleanup.
- **Durable state**: keep `state.json`, task status, evidence, ADRs and open questions in the
  repository instead of relying on chat history.
- **Remote-first**: create the private repository, push the Phase 0 workspace and enable CI before
  product code; protect `main` with required checks.
- **One workspace for every harness**: the repository root is the canonical checkout for OpenCode,
  Codex, Claude, Cursor and any model. Do not create per-harness worktrees, clones or nested repos;
  install the skill in the harness, not in the project.
- **Integration discipline**: `main` is integration; use short-lived task branches, PRs and green
  CI. One coherent task/PR at a time, then update the main state with the merge commit and exact
  next action. No force-push; multi-agent work uses non-overlapping branch/file ownership.
- **Separate gates**: a commit is not a merge; a merge is not a release; a release is not a
  deployment.
- **Evidence-first parity**: for black-box references, observe first under a frozen environment,
  isolate one variable at a time, and accept only machine diffs against pre-captured fixtures —
  never guessed "standard" definitions, self-certified gates, or contradictory release status.

## Contents

- [`SKILL.md`](SKILL.md) — the skill entry point loaded by the harness.
- [`references/delivery-workflow.md`](references/delivery-workflow.md) — the full Phase 0 and
  per-task delivery loop, quality gates, security/secret rules, design gate and release guidance.
- [`references/adoption.md`](references/adoption.md) — how to audit and adopt these practices in an
  existing repository without a sweeping rewrite.
- [`agents/openai.yaml`](agents/openai.yaml) — a thin Codex adapter (display name and default
  prompt); the canonical policy stays in `SKILL.md`.

## Installation

Copy the `professional-engineering` directory into the skills directory used by your harness.

### OpenCode

```powershell
$dest = "$HOME\.config\opencode\skills\professional-engineering"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item .\* $dest -Recurse -Force
```

### Codex

```powershell
$dest = "$HOME\.codex\skills\professional-engineering"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item .\* $dest -Recurse -Force
```

### Claude

```powershell
$dest = "$HOME\.claude\skills\professional-engineering"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item .\* $dest -Recurse -Force
```

### Cursor

```powershell
$dest = "$HOME\.cursor\skills\professional-engineering"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item .\* $dest -Recurse -Force
```

Restart the harness or start a new session after installing so it reloads the skill metadata.
Install the skill **outside** the project. Do not copy the project into a per-harness directory.

## Remote-first and multi-harness

- In Phase 0, create the private GitHub repository, push `main`, enable CI and protect `main` with
  required checks before product code.
- Keep one canonical checkout at the repository root for every harness and model. The harness
  installation is not a project workspace.
- Use short-lived branches and PRs; `main` stays runnable and is never force-pushed.
- With multiple agents, assign one writer per task/branch and keep files non-overlapping. Worktrees
  are only for explicit, owner-approved parallel isolation, never per harness/model.
- Canonical instructions live in the repository (`AGENTS.md` or equivalent); harness files are thin
  adapters.

## How to use it

Load the skill in the agent before an engineering task. It is guidance, not a CLI. It is designed
to compose with Spec Kit, Codebase Memory, Ponytail, and UI/UX skills where available; it degrades
explicitly when a required tool is unavailable.

The full ceremony is for greenfield, multi-session, financial/security-sensitive or otherwise
high-risk work. For a small fix, use proportional depth: inspect, test, change, verify, commit.

## Versioning

This skill follows Semantic Versioning. The current release is `1.4.0`; see
[CHANGELOG.md](CHANGELOG.md). `1.4.0` adds evidence-first parity gates (golden fixtures, no
self-certification, anti-fabrication, GUI/live automation safety, evidence redaction).
`1.3.0` adds the remote-first, one-workspace and multi-agent policy.
`1.2.0` added the delivery-workflow reference and made the Phase 0 -> task loop -> evidence/state
-> PR/CI -> merge record explicit.

## License

MIT — see [LICENSE](LICENSE).
