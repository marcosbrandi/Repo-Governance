# Decision 0008 — Optional, Non-Binding Engineering Recommendations

**Status:** Proposed; pending review and acceptance.  
**Date:** 2026-12-29  
**Scope:** Repo-Governance and projects that may independently choose to adopt a future published baseline.

## Context

Repo-Governance v1.5.0 intentionally defines itself as process-only. Project-specific architecture, technical standards, implementation, acceptance criteria, and delivery priorities remain owned by each project.

The active ecosystem has nevertheless identified recurring engineering concerns that may benefit from a common reference. Avoidable N+1 I/O is one such concern: similar failure modes can occur in UI request fan-out, API handlers, ORM behavior, database access, and external integrations, while the concrete implementation remains stack- and project-specific.

Keeping every technical recommendation exclusively in project repositories can lead to repeated rediscovery and inconsistent explanations. Turning recommendations into mandatory shared rules, however, would exceed the current process-only scope and weaken project autonomy.

## Proposed decision

Amend the Repo-Governance scope to permit a small catalogue of **optional, non-binding engineering recommendations** for concerns demonstrated to recur across active ecosystem projects.

The recommendations:
1. Are advisory guidance, not mandatory requirements or conformance criteria.
2. Do not define project architecture, technology choices, implementation tasks, priorities, or acceptance criteria.
3. Do not override a project's explicit technical decisions or local standards.
4. May be adopted, adapted, deferred, or rejected independently by each project.
5. Must explain rationale, applicability, trade-offs, exceptions, and validation guidance.
6. Should be added only when a recurring cross-project need is evidenced; project-specific practices remain in their owning repositories.
7. Must be versioned and referenced by exact governance commit SHA when a project chooses to adopt them.

## Initial proposed recommendation

Add [Recommended Practice: Avoiding N+1 I/O](../engineering/RECOMMENDED-NPLUS1-AVOIDANCE.md).

It recommends batch/collection-level operations and set-based data access where appropriate, bounded I/O counts as collection sizes grow, inspection across UI/API/application/persistence/integration layers, and separate validation of HTTP requests and database commands.

It explicitly does not prohibit loops, mandate an ORM or API design, or treat parallel per-item calls as batching. It also distinguishes static inspection from test and runtime measurement evidence.

## Alternatives considered

### Keep Repo-Governance strictly process-only

This preserves the current scope exactly, but leaves recurring engineering recommendations to be duplicated or independently rediscovered in each project. This remains a valid alternative if the owner prefers not to expand the repository's remit.

### Make N+1 avoidance a mandatory shared technical standard

This could create stronger consistency, but would impose a technical requirement through a repository whose projects retain independent technical ownership. It is not proposed.

### Add a small advisory recommendation catalogue

This offers a shared reference while leaving adoption and implementation decisions with each project. This is the proposed option.

## Consequences

If accepted and merged:
- Repo-Governance's scope will include both shared processes and optional engineering recommendations.
- The current v1.5.0 published baseline remains unchanged; the amendment enters a future published baseline according to the existing release process.
- Existing projects do not automatically adopt the recommendation or any new baseline.
- Each project decides whether and when to reference the recommendation in a project-owned PR.
- No project backlog, codebase, CI configuration, or technical implementation is changed by this decision alone.

If rejected, the repository remains process-only and the N+1 recommendation should remain project-owned rather than being presented as shared governance.

## Review questions

- Is a limited catalogue of optional, non-binding engineering recommendations an acceptable extension to the process-only scope?
- Is N+1 I/O sufficiently recurring across projects to justify the first recommendation?
- Does the wording preserve project autonomy and avoid turning advisory guidance into an implicit conformance requirement?

## Acceptance

This decision becomes accepted only after explicit review and merge into `master`. A later published governance baseline may include it after the repository's normal exact-SHA validation and release process. Adoption by each project remains separate.
