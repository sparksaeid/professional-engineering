# Release and operations

A commit, a merged PR, a release tag, a deployment and a publication are five different events. Each has its own preconditions and evidence.

## 1. Versioning

SemVer 2.0.0. Keep one **unreleased target version** per project; group coherent commits under it. Do not bump per commit. Tags are immutable; fix forward with a new version. Keep `VERSION`/manifest, changelog, README badges/text, state file and git tag consistent.

## 2. Changelog

Keep a Changelog style: `Added / Changed / Deprecated / Removed / Fixed / Security`, newest first, dated, with migration notes for anything that can break users or operators. Entries are written for the reader, not copied from commit messages.

## 3. Release qualification (complete, for every actual release)

- [ ] All required CI checks green on the exact release commit (record run id).
- [ ] Full test suites including integration, migration up/down, security, accessibility and performance budgets as applicable.
- [ ] Traceability complete: every MUST requirement maps to a task and a passing test.
- [ ] No open `OPEN` item blocks a claimed feature; open questions are resolved or accepted by the owner.
- [ ] Secret scan and dependency audit clean (tree and history); license check done.
- [ ] Release status consistent across state file, board, README, changelog, VERSION and the planned tag (`scripts/check_state.py`).
- [ ] Independent verification recorded where required (parity, security, financial/live behavior).
- [ ] Upgrade path tested from the previous release, including data migration and rollback.
- [ ] Docs updated: README, runbooks, API docs, changelog.
- [ ] Release notes drafted; known limitations listed honestly.

Only then create the tag and release artifacts. A pre-1.0 patch needs the same applicable qualification.

## 4. Deployment (separate, explicitly authorized)

- Requires authorization for the target environment, a rollback plan, a backup/restore point, least-privilege secrets, and an isolated footprint (compose project, ports, domain, volumes).
- Prefer repeatable deploys: one command, pinned image digests, migrations run automatically with a pre-check, health checks gate traffic.
- Roll out gradually where possible (canary, feature flag, maintenance window); verify with smoke tests and dashboards afterwards and record the result.
- **Shared hosts**: never edit another product's containers, volumes, reverse-proxy blocks, systemd units or data. Verify isolation with configuration review and a dry run. Never restart or prune a shared service to make a test pass.
- Read-only inspection first; additive, isolated changes after.

## 5. Environments and configuration

Separate dev, staging and production configuration and secrets. Staging mirrors production topology closely enough to rehearse deploys and migrations. Configuration differences are documented, not tribal.

## 6. Migrations and data safety

Expand/contract for schema changes; backfills are idempotent and resumable; destructive migrations need a verified backup and an explicit go. Every migration has a tested downgrade or a documented forward-fix plan.

## 7. Backups and recovery

- Automated, encrypted, off-host backups with retention; separate credentials from the primary.
- **A backup is not proven until restored.** Schedule restore drills; record date, duration, data checked, and issues. State RPO/RTO targets and whether they were met.
- Recovery runbooks are written and tested before they are needed.

## 8. Runbooks (store in `docs/runbooks/`)

Deploy; rollback; incident response; secret/key rotation; backup/restore; maintenance mode and kill switch; dependency/security patching; on-call triage for each alert. Each has an owner, prerequisites, steps, verification and escalation.

## 9. Operations and SLOs

Define a few service-level objectives (availability, latency, job success), monitor them, alert on burn, and review after incidents. Track operating costs of external services and capacity limits; expose them to the owner.

## 10. Maintenance

Regular dependency updates with test gates; security advisories triaged within a stated time; deprecation policy with notice periods and migration guides; periodic review of feature flags and removal of dead ones.

## 11. Post-release

Verify in production with smoke checks, watch error rates and key metrics for a defined window, record outcomes in `docs/verification/`, and update `state.json` (`release_status`, `deployment_status`) only with evidence.
