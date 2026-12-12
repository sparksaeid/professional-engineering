# Security and privacy

Apply proportionally: a static site needs little of this; anything with accounts, money, personal data, or third-party credentials needs all of it. Security requirements are written as testable `SEC-*` requirements and traced like any other.

## 1. Lightweight threat model (T2/T3)

Before building a feature that handles credentials, money, personal data or privileged actions, spend ~30 minutes: list assets, actors (including abusive users and compromised dependencies), entry points, trust boundaries, and top abuse cases. Record the result in the feature plan; each abuse case maps to a control and a test.

## 2. Identity, authentication, authorization

- Verify third-party signed identity payloads (OAuth tokens, signed web-app launch data, webhooks) **server-side** with constant-time comparison and a freshness window. Never trust client-supplied user ids.
- Short-lived access tokens; refresh by re-verification; revoke on logout, account removal, or suspicion.
- Authorization is enforced in one place (policy layer/dependency), default deny. Roles are explicit.
- **Tenant isolation**: scope every query by owner; a route-table test attempts cross-tenant access on every parameterized route.
- Admin surfaces are separate, audited, and cannot reveal stored secrets.

## 3. Secrets and credentials

- Real secrets live only in ignored env/secret files with strict permissions or a secret manager. `.env.example` has fake values. Never print, log, echo or paste secrets in chat or reports; tests use fake tokens.
- Store third-party user credentials with **envelope encryption**: per-record data key (AES-256-GCM or equivalent), wrapped by a key-encryption key held outside the database; document rotation; decrypt only in the process that needs it and keep plaintext in memory briefly. Never invent cryptography; use maintained libraries.
- Pass secrets to subprocesses via private channels (file with 0600, inherited fd, env of that process), never command-line arguments.
- Prefer least privilege credentials (read-only variants) by default; escalate access only through an explicit, audited, user-consented step.
- Device/browser logins and provider consoles are owner actions; never ask for or store the owner's passwords.

## 4. Data protection and privacy

- Collect the minimum; define retention per data class; implement export and deletion. Deletion removes credentials and upstream connections immediately.
- Personal data is excluded from logs, analytics and error reports by a central scrubber that has its own tests.
- Encrypt in transit (HTTPS everywhere, HSTS) and at rest where the platform supports it; back up encrypted.
- Do not ship real user data to dev/test; use synthetic fixtures. Redact before sharing evidence with external services.

## 5. Application hardening

- Validate input at the boundary (schemas), encode output, parameterize queries, limit sizes and rates, set timeouts.
- Security headers and CSP, strict CORS (allow-list), secure cookies if used, CSRF protection where cookies authenticate.
- Rate limit and lock out brute-force on credential validation and expensive operations; add abuse quotas.
- Safe file handling (type, size, path traversal), SSRF protection for server-side fetches (allow-list, block internal ranges).
- Do not run user-supplied code; if plugin code exists, it is authored by trusted maintainers, hash-verified on load, and runs with least privilege.

## 6. Supply chain and runtime

- Pin dependencies with lockfiles; automated advisory scanning (`pip-audit`, `npm audit` or equivalents); review new dependencies (maintenance, license, size).
- Minimal, pinned container images; non-root; read-only filesystems where practical; no secrets baked into images.
- Pre-commit and CI secret scanning on tree **and** history. `.gitignore` is not a history cleaner; if a secret leaks, rotate first, then clean history.
- CI workflows: least-privilege tokens, pinned third-party actions, no secrets exposed to untrusted PRs.

## 7. Logging, monitoring, response

- Audit log for login, credential changes, privilege changes, destructive and administrative actions.
- Alert on abnormal auth failures, error spikes, queue stalls, unexpected outbound traffic.
- Incident runbook: contain (kill switch, revoke tokens), preserve evidence, rotate secrets, notify affected users where required, write a postmortem with action items.

## 8. Regulated or high-stakes domains

Financial, health, children's, or other regulated products need disclosures, consent records (versioned, with timestamp and text hash), clear non-advice statements, and region/user-level ability to disable risky features. State plainly that licensing and legal compliance are the owner's responsibility; do not give legal conclusions. Default risky capabilities (live trading, payments, destructive actions) to the safest mode and require explicit, audited enablement with confirmation gestures appropriate to the risk.

## 9. Publication and release checks

Before any authorized publication: scan tracked and untracked files, generated artifacts, build output, and git history for secrets, personal data, internal hostnames, and license-incompatible content. Confirm license and attribution. Public visibility needs explicit owner authorization.

## Security review checklist

- [ ] Threat model notes exist for the feature.
- [ ] Authn/authz and tenant isolation tests pass.
- [ ] No secrets or personal data in logs, errors, artifacts (scrubber tests).
- [ ] Credentials encrypted; rotation documented.
- [ ] Inputs validated, rate limits and quotas set.
- [ ] Dependencies scanned; images non-root and pinned.
- [ ] Audit log covers privileged actions.
- [ ] Data export/deletion works and is tested.
