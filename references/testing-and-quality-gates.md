# Testing and quality gates

Tests exist to reduce specific risks. Choose them by risk, not by ritual; record what each gate proves and what it does not.

## Choosing tests by risk

| Risk | Preferred evidence |
|------|--------------------|
| Pure logic (calculation, rules, parsing) | unit tests with edge cases; property-based tests for invariants |
| Money, risk limits, security decisions | test-first; boundary and failure cases; property tests; independent review |
| Behavior that must equal a reference | golden fixtures / parity diff (see evidence-first-parity.md) |
| Same logic in two modes (simulated vs real) | replay/parity test asserting identical outputs on identical inputs |
| Adapters to external systems | contract tests against a fake and a recorded fixture; failure-mode cases (timeout, auth error, partial data) |
| Persistence and migrations | integration tests on a real disposable database; migration up/down/check |
| Authorization and tenancy | per-route cross-tenant (IDOR) tests, generated from the route table where possible |
| Concurrency and idempotency | repeated/parallel invocation tests; crash-and-resume tests |
| User interface | component tests, visual snapshots for the design system, end-to-end smoke at mobile widths, every locale and text direction |
| Performance budgets | benchmark with a recorded threshold; bundle-size budget in CI |
| Accessibility | automated checks plus manual keyboard/screen-reader pass for key flows |

## Principles

- **Test first** where a wrong answer is costly; otherwise add the smallest meaningful test with the change. For a bug, write the failing regression test before the fix.
- **Assert behavior, not implementation.** Avoid tests that restate the code.
- **Deterministic**: seed randomness, inject clocks, avoid sleeps; quarantine and fix flaky tests within a stated time, never ignore them.
- **Real disposable services** (database, cache, queue) in integration tests; external providers are faked.
- **Coverage is a signal, not a goal.** Require high coverage on critical packages (for example >= 90 % on engine/risk), a sensible floor elsewhere, and look at uncovered branches.
- **Mutation testing** (optional) on critical logic to verify tests detect change.
- **Self-authored expectations are not parity evidence.** They prove internal consistency only.
- Never weaken, skip or delete a failing guard to get green; fix the cause or record an explicit, owner-approved exception with an expiry.

## Gate matrix (adapt to the stack)

- **Python**: `ruff check`, `ruff format --check`, `mypy --strict`, `pytest`, disposable Postgres/Redis integration, `pip-audit`, migration `upgrade`/`downgrade`/`check`.
- **JavaScript/TypeScript**: `eslint`, `tsc --noEmit`, unit/component tests, production build, bundle budget, Playwright smoke flows at mobile widths in LTR and RTL.
- **Repository/workflow**: `actionlint`, secret scan on tree and history, `pre-commit run --all-files`, constitution-mirror sync, traceability check, state/release consistency check, i18n key parity, no secrets in logs or artifacts.
- **Containers/IaC**: build with a pinned base, non-root user, vulnerability scan, compose/config validation, dry-run for deployment changes.

## CI honesty

- The same commands run locally and in CI (one entry point such as `make check` or a task runner).
- A local pass is not CI evidence; CI is not deployment evidence. Record the run id/link when claiming either.
- Required checks protect `main`; bypass requires an owner-approved, recorded exception.
- Slow suites are split (fast on every push, heavy on PR/nightly/release) with the split documented, not silently dropped.

## Evidence record

For each task or phase, `docs/verification/` lists: commands run, results, environment, what was not tested, known limitations, and links to CI runs/artifacts. A checked task without evidence is not done.
