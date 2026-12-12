# Requirements and SRS

Use when the owner wants a requirements document, when an SRS is incomplete or ambiguous, or before converting an SRS into Spec Kit artifacts. The SRS is the roadmap for everything downstream; time spent here is the cheapest quality investment.

## 1. Clarify before writing

- Read everything the owner gave you; extract decisions, constraints, non-goals, quality bars, target users, platforms, languages.
- Ask only **blocking** questions, in **one batch** (numbered, short, each with your recommended default). Do not drip questions across many turns.
- Offer your own ideas that improve the product (safety nets, missing roles, operational needs) as clearly labelled suggestions the owner can accept or drop.
- When the owner answers, update a **decisions table** (ID, decision, status: confirmed/assumed). Mark anything you assumed as `ASSUMED` and list a safe default in the open-questions table.
- Flag contradictions you notice in the requirements (e.g., a read-only credential cannot place trades) and propose a resolution instead of silently choosing.
- Flag legal/regulatory exposure (financial advice, personal data, health, children) once, plainly, and assign review to the owner. Do not provide legal conclusions.

## 2. SRS skeleton (see `../templates/srs-skeleton.md`)

0. How an agent must use the document (rules, tools, stop conditions)
1. Vision, goals, non-goals
2. Decisions and assumptions
3. Users and roles
4. Architecture overview (diagram, boundaries, data flow)
5. Technology stack (fixed choices and the rule for changing them)
6. Repository layout
7. Domain model (entities, relationships, tenancy)
8. Functional requirements, grouped by capability, each with an ID
9. Domain-specific contracts (plugin SDK, protocols, algorithms)
10. Non-functional requirements (performance, reliability, scalability, observability, quality)
11. Security and privacy requirements
12. UI/UX specification (identity, tokens, screens, states, motion, a11y, i18n)
13. API and integration summary
14. Testing strategy
15. Phased roadmap (each phase ends in a demonstrable increment)
16. Spec Kit conversion instructions and traceability rules
17. Definition of done
18. Open questions with safe defaults

## 3. Writing good requirements

- **Atomic**: one testable statement per ID (`FR-041`). **Testable**: someone could write a pass/fail check. **Unambiguous**: replace "fast", "user-friendly", "robust" with numbers, budgets, or concrete behavior.
- Use MUST / SHOULD / MAY (RFC 2119) deliberately; MUST items block release.
- ID families: `FR` functional, `NFR` non-functional, `SEC` security/privacy, `UX` experience, `OPS` operations, `DATA` data. IDs are stable; never reuse or renumber. Retire with a note.
- Each feature gets acceptance scenarios (Given/When/Then), success criteria, out-of-scope, assumptions.
- Specify **states and failures**, not just the happy path: empty, loading, error, offline, permission denied, rate-limited, partial failure.
- Define limits and defaults explicitly (quotas, timeouts, retention, page sizes).
- Put numbers where they matter: performance budgets, retry counts, token values, thresholds.
- Name every interface and extension point the architecture must preserve, and say which are only seams (documented, not built).

## 4. Writing for a weaker executor

Follow [weak-model-execution.md](weak-model-execution.md): concrete values over adjectives, small independent sections, explicit ordering, examples, "agent must finalize -> record an ADR" where you deliberately leave a technical choice, and explicit prohibition of guessing (record `OPEN` items instead).

## 5. Review the SRS before handing it over

- [ ] Every goal has at least one requirement; every requirement traces to a goal or constraint.
- [ ] No unresolved contradictions; decisions table matches the body.
- [ ] No vague words without a number or definition (scan: "fast", "easy", "modern", "etc.", "and so on", "appropriate").
- [ ] Roles, tenancy and data ownership are explicit for every entity.
- [ ] Security/privacy requirements cover secrets, authz, logging, retention, deletion.
- [ ] UI spec includes concrete tokens (colors, type scale, spacing, motion) when UI quality matters.
- [ ] Phases are ordered so the earliest phase yields something demonstrable.
- [ ] Open questions list a safe default for each item.
- [ ] Out-of-scope list prevents scope creep.

## 6. Converting to Spec Kit (Phase 0)

1. Copy the approved SRS verbatim to `docs/source/` and record its SHA-256 in `specs/state.json`.
2. Constitution: non-negotiable principles from the SRS (security, data correctness, quality gates, versioning, DoD). One canonical file; generate any mirror with a checked script.
3. One feature folder per capability or phase: `specs/NNN-name/{spec,plan,tasks}.md`, each short (target < 150 lines; split otherwise). Copy requirement IDs into `spec.md`; `plan.md` holds HOW (interfaces, data, file list); `tasks.md` holds ordered tiny tasks (see `../templates/tasks.md`).
4. Unclear items become `[NEEDS CLARIFICATION]` markers and rows in `docs/open-questions.md`, not invented facts.
5. Generate `specs/traceability.md` with `../scripts/check_traceability.py`; every requirement must reach a task and a test.
6. Run Spec Kit `clarify` and `analyze` on each feature before `implement`.
7. Commit Phase 0 green, push to the private remote, enable CI, then start the first task.
