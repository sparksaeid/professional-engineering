# Professional Engineering Skill

A portable, harness-neutral engineering workflow for AI coding agents. It scales ceremony to risk,
turns requirements into small verifiable tasks, and backs every claim with evidence: small tasks,
explicit contracts, test-first critical paths, durable repository state, private-by-default
integration, and strict separation of commit, merge, release and deployment.

**Current version: `2.0.0`** — see [VERSION](VERSION) and [CHANGELOG](CHANGELOG.md).

## What it gives an agent

- **Tiers T0-T3**: a typo stays a typo; a financial or greenfield product gets the full delivery loop.
- **SRS to Spec Kit**: clarify -> write/review an SRS -> constitution -> small feature specs/plans/tasks ->
  traceability -> state and verification evidence.
- **Focused references** loaded only when needed: requirements, architecture, testing, security/privacy,
  UI/UX design gate, weak-model execution, release/operations, parity work, adoption.
- **Templates** for `AGENTS.md`, constitution, spec, plan, tasks, ADR, open questions, verification, PRs, state.
- **Executable checks** instead of promises: traceability, state/release consistency, skill linting.
- **Graph-first discovery**, **smallest complete change** (Ponytail), **remote-first** private repository,
  one canonical checkout for every harness, and no self-certified gates.

## Layout

```
professional-engineering/
├─ SKILL.md                      entry point (tiers, core loop, reference map, defaults)
├─ references/                   focused guidance (see the map in SKILL.md)
├─ templates/                    copy-and-fill project files
├─ scripts/                      check_traceability.py · check_state.py · validate_skill.py
├─ agents/openai.yaml            thin Codex adapter
├─ VERSION · CHANGELOG.md · LICENSE
```

## Installation

Copy the `professional-engineering` directory into your harness's skills directory (outside any project).

**Linux / macOS**

```bash
dest="$HOME/.claude/skills/professional-engineering"   # or ~/.codex/skills, ~/.config/opencode/skills, ~/.cursor/skills
mkdir -p "$dest" && cp -R ./* "$dest"/
```

**Windows (PowerShell)**

```powershell
$dest = "$HOME\.claude\skills\professional-engineering"   # or .codex, .config\opencode, .cursor
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item .\* $dest -Recurse -Force
```

Restart the harness or start a new session so it reloads the skill metadata. Never copy the project
into a per-harness directory; the skill lives in the harness, the project has one canonical checkout.

## Using it

1. Load the skill before an engineering task; the agent states the tier and follows it.
2. For a new project: write or review the SRS (`references/requirements-and-srs.md`), then run Phase 0
   (`references/delivery-workflow.md`) using the files in `templates/`.
3. Add the checks to CI (copy into the project's `scripts/`):

```bash
python scripts/check_traceability.py --check
python scripts/check_state.py
```

4. Override any owner default in your project's `AGENTS.md`; precedence is user instructions >
   repository `AGENTS.md` > this skill.

The skill is guidance, not a CLI, and cannot enforce itself across harnesses; use CI and the scripts for
enforcement. It composes with Spec Kit, Codebase Memory, Ponytail and UI/UX skills where available and
degrades explicitly when a required tool is missing.

## Verify the skill itself

```bash
python scripts/validate_skill.py
```

## Versioning

Semantic Versioning. `2.0.0` restructures the skill into tiers, focused references, templates and
scripts (all 1.x rules preserved); `1.4.0` added evidence-first parity gates; `1.3.0` remote-first and
one-workspace policy; `1.2.0` the delivery workflow; `1.1.0` owner project defaults.

## License

MIT — see [LICENSE](LICENSE).
