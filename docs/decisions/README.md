# Governance Decisions

This directory records durable decisions about the scope, ownership, and evolution of shared governance.

## Recording a decision

A decision record should include:
- Context and problem.
- Decision and rationale.
- Scope and affected repositories.
- Alternatives considered when useful.
- Consequences, adoption impact, and review conditions.
- Date and status.

Use a focused Markdown file with a stable identifier, for example `0001-process-only-governance.md`. Do not use this directory for project-specific product or technical decisions.

## Current baseline

- [Decision 0001 — Shared roadmap maintenance process](0001-shared-roadmap-maintenance.md): accepted in the initial normative baseline.
- [Decision 0002 — Governance versioning and publication](0002-versioning-and-publication.md): accepted with the versioning policy.
- [Decision 0003 — Normative process verification](0003-normative-process-verification.md): accepted; verify existing rules and evidence before reporting absence, overlap, or operational status.
- [Decision 0004 — Roadmap-to-codebase reconciliation](0004-roadmap-codebase-reconciliation.md): accepted; roadmap completion and progress claims must be verified against the actual project codebase and reflected accurately in the README.
- [Decision 0005 — Shared Project Documentation Standard](0005-project-documentation-standard.md): accepted; establishes common document responsibilities and equal-weight roadmap progress calculation. Publication and project adoption remain separate steps.
- [Decision 0006 — Alternative execution environments](0006-alternative-execution-environments.md): accepted and included in the published v1.4.0 baseline; assess and attempt authorized alternatives before treating missing local tools or dependencies as a blocker.
- [Decision 0007 — GitHub workflow event identity](0007-github-workflow-event-identity.md): accepted in `master` through PR #24; inspect effective event actor and payload fields, not integration metadata alone, and verify the exact run before declaring trigger limitations.
- [Proposed Decision 0008 — Optional engineering recommendations](0008-recommended-engineering-guidance.md): proposes a narrowly scoped, non-binding engineering recommendation layer while preserving project ownership of technical decisions.
