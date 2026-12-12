# Architecture and design

Default to the simplest structure that satisfies the requirements and keeps the stated extension points open. Over-engineering is a defect; so is a design that cannot absorb a requirement the owner has already announced.

## Structure

- **Modular monolith first.** One repository, clear package boundaries, one deployable per runtime role (api, worker, bot). Split into services only for a demonstrated scaling, isolation or team-ownership reason, recorded in an ADR.
- **Pure core, impure edges (ports and adapters).** Domain/engine logic is deterministic and free of I/O, clocks, randomness and globals; it receives dependencies through interfaces. Adapters implement interfaces for databases, brokers, third-party APIs, queues, clocks.
- **Enforce boundaries mechanically**: import-lint rules (for example "core must not import apps"), architecture tests, and CI failure on violations.
- **One code path for simulated and real execution** (backtest, paper, live; staging, production) so tests of the simulated path mean something.
- **Extension points only where required**: plugin registries, schema-driven forms, adapter interfaces. Everything else stays concrete.

## Data

- Primary keys: UUID (v7 preferred). Timestamps stored in UTC with timezone-aware types; localize at the edge.
- Money and quantities: `Decimal` or integer minor units; never binary floats for balances, prices charged, or P&L.
- Tenant scoping: every user-owned row carries an owner/tenant key; every query goes through a scoped repository; tests prove isolation.
- Soft delete where users can recover or auditing needs it; hard-delete paths exist for privacy erasure.
- Migrations: forward and backward tested; expand/contract for zero-downtime changes; never edit applied migrations.
- Large time series: partition or use files (for example Parquet) behind a repository interface.
- Retention is a requirement: define it per data class and implement purge jobs.

## APIs

- Version from day one (`/api/v1`). Typed request/response schemas, generated OpenAPI.
- Consistent error envelope with stable machine codes, human message, request id.
- Idempotency keys for POSTs that create jobs, orders or payments. Cursor pagination. Rate limits per user and per IP, stricter on auth and expensive operations.
- Real-time channels (WebSocket/SSE): authenticated, heartbeats, client auto-reconnect with resume, bounded backpressure.

## Asynchronous work

- Jobs are idempotent, retried with exponential backoff and jitter, have timeouts, and expose progress and cancellation where users wait.
- Persist enough state to resume after a crash. Use an outbox or equivalent when a DB write and a message must succeed together.
- Reconcile with external systems periodically; assume the external truth can differ from your record.

## Configuration and flags

- Typed settings from environment/secret files; a documented `.env.example`; fail fast on invalid configuration.
- Feature flags have an owner, a default, a removal plan, and a test for both states. Safety-critical switches (kill switch, maintenance mode) are admin-controllable and audited.

## Reliability

- Timeouts on every network call; retries only for idempotent operations; circuit breakers around flaky dependencies; graceful shutdown and startup health checks.
- Define degraded behavior explicitly (what happens when a dependency is down) and test it.
- Capacity limits are explicit configuration with measured defaults, with a friendly refusal path when full.

## Observability

- Structured JSON logs with request/trace/job ids; a log scrubber for secrets and personal data. Metrics for queue depth, latency, error rate, saturation. `/healthz` (liveness) and `/readyz` (dependencies). Alerting thresholds documented in runbooks.
- Audit log for security-relevant and administrative actions with actor and redacted diff.

## Decisions

- Record each significant, hard-to-reverse choice as an ADR (`../templates/adr.md`): context, options, decision, consequences. Supersede rather than edit.
- Prefer boring, maintained technology; each new dependency needs a reason, a license check, and an owner.

## Design review checklist

- [ ] Boundaries and dependency directions drawn and enforced.
- [ ] Failure of each dependency considered; degraded behavior defined.
- [ ] Data ownership, tenancy, retention, and deletion defined.
- [ ] Idempotency and concurrency on every write path.
- [ ] Observability and operability (logs, metrics, runbook) planned with the feature, not after.
- [ ] Simplest option chosen; extension seams limited to stated requirements.
