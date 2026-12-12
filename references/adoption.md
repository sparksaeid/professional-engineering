# Workflow audit and adoption

First establish the user's goal, scope, and authorization. Inspect the repository's canonical instructions, current delivery workflow, existing checks, and representative recent changes. Identify concrete risks and gaps; distinguish an absent mechanism from one that exists but is not used. Report evidence and uncertainty. Do not perform a sweeping rewrite merely to match an idealized process.

Prioritize a small set of practices by impact, likelihood, cost, and the team's ability to maintain them. For an audit, provide actionable findings and do not implement unless authorized. For adoption, implement agreed or clearly requested practices in the existing canonical repository entry point (for example, AGENTS.md where used), with short adapters for other harnesses only where needed. Avoid competing authorities and duplicated policy. Explain precedence and keep instructions tool-neutral where possible. A skill alone is not durable cross-harness enforcement.

Use executable checks where they materially reduce an identified risk and can run in the actual delivery path. Prefer extending maintained checks over adding a parallel framework. Make failures actionable and test the checks with both a violation and a valid case. State what remains advisory, what is enforced, and where enforcement runs; local checks can be bypassed and are not a substitute for server-side controls when those are needed.

Address only applicable concerns: change scope and evidence; review and integration; release provenance and immutable artifacts; publication privacy including history; dependency ownership and update security; data ownership, backups and tested restoration; recovery from partial failures; and operational authorization. Identify who owns each adopted recurring obligation and how it is verified, or mark ownership and evidence as unresolved. Never assume that a backup exists, is restorable, or is sufficient based on configuration alone.

Apply the owner's default toolchain in the main skill while adapting to the actual repository and available capabilities. Adopt existing project artifacts and terminology. Add documentation, templates, tools, or process gates only when their benefit justifies maintenance. Distinguish routine work from higher-risk work, and distinguish committing, integrating, releasing, deploying, publishing, and context management. Preserve existing owner authorization and established policies; do not create a standing approval requirement for already authorized actions.

When auditing parity/replication work (clones, reimplementations, black-box replacements),
specifically check for: self-certified gates (implementer also acting as verifier), release status
that disagrees across state/board/README/changelog/tags, and textbook/standard implementations
presented as observed parity. Each is a release-blocking finding until pre-captured fixtures or an
independent verifier exist (see the evidence-first parity section in the delivery workflow).

For a greenfield or spec-driven project, use [the delivery workflow](delivery-workflow.md) as the
adoption target: Phase 0 contract, small tasks, durable state/evidence, traceability, PR/CI
integration and separate release/deployment gates. Adopt the remote/workspace policy early: one
private remote, one canonical checkout for all harnesses/models, `main` as integration, and no
per-harness worktrees. Adapt names and enforcement to the repository; do not copy ceremony the
team cannot maintain.
