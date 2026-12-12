# Constitution — <project>

Non-negotiable. Changes require an ADR and owner approval. Version: 1.0 · Ratified: YYYY-MM-DD

1. **Correctness before convenience**: money/data logic is test-first, deterministic, uses exact arithmetic.
2. **One code path** for simulated and real execution wherever both exist.
3. **Security by default**: least privilege, secrets never in code/logs, tenant isolation enforced and tested, safest mode is the default.
4. **Contract before code**: spec/plan/ADR are updated before behavior or interfaces change.
5. **Small units**: tasks ~1 hour / <= 5 files; files < 300 lines; functions ~40 lines.
6. **Evidence**: no task, gate, release or deployment is claimed without recorded evidence; no self-certification.
7. **Separate gates**: commit, merge, release, deployment, publication are distinct and authorized separately.
8. **Quality bar**: lint, types, tests, i18n parity, accessibility, budgets pass in CI before merge.
9. **English** for code, comments, docs, commits; user-facing text localized per spec.
10. **No over-engineering**: extension seams only where the spec demands them.
11. **Definition of done**: acceptance met · tests pass · gates pass · docs/ADR updated · traceability and state updated · Conventional Commit.
