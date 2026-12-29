# Engineering Recommendations

**Status:** Proposed scope amendment; not part of the published v1.5.0 baseline.

This directory contains optional, non-binding engineering recommendations proposed for recurring concerns shared across active ecosystem projects.

These documents are advisory:
- They do not create mandatory conformance requirements.
- They do not override a project's architecture, technical decisions, or acceptance criteria.
- Each project decides independently whether to adopt, adapt, defer, or reject a recommendation.
- A project that adopts a recommendation should record its local interpretation and any justified deviations in its own authoritative documentation.

## Proposed recommendations

- [Avoiding N+1 I/O](RECOMMENDED-NPLUS1-AVOIDANCE.md): keep database-command and HTTP-request counts bounded as related collection sizes grow.

The proposed scope amendment and its rationale are recorded in [Decision 0008](../decisions/0008-recommended-engineering-guidance.md). Until the change is accepted and merged, these documents remain proposals only.
