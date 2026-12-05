# Professional Engineering Skill

A portable, harness-neutral engineering workflow for AI coding agents. It is built for work where
a wrong change is expensive: small tasks, explicit contracts, evidence-backed gates, durable state,
private-by-default integration, and strict separation of commit, merge, release and deployment.

**Current version: `1.2.0`** — see [VERSION](VERSION) and [CHANGELOG](CHANGELOG.md).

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
- **Integration discipline**: one coherent task/PR at a time, green CI, merge, then update the main
  state with the merge commit and exact next action.
- **Separate gates**: a commit is not a merge; a merge is not a release; a release is not a
  deployment.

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

## How to use it

Load the skill in the agent before an engineering task. It is guidance, not a CLI. It is designed
to compose with Spec Kit, Codebase Memory, Ponytail, and UI/UX skills where available; it degrades
explicitly when a required tool is unavailable.

The full ceremony is for greenfield, multi-session, financial/security-sensitive or otherwise
high-risk work. For a small fix, use proportional depth: inspect, test, change, verify, commit.

## Versioning

This skill follows Semantic Versioning. The current release is `1.2.0`; see
[CHANGELOG.md](CHANGELOG.md). The `1.2.0` release adds the delivery-workflow reference and makes
the Phase 0 -> task loop -> evidence/state -> PR/CI -> merge record explicit.

## License

MIT — see [LICENSE](LICENSE).
