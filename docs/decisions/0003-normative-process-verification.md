# Decision 0003 — Verify Existing Normative Processes Before Recreating Them

- **Date:** 2026-12-23
- **Status:** Accepted effective upon merge into `master`
- **Decision owner:** Repo-Governance repository owner
- **Origin:** [Normative process verification proposal](https://github.com/marcosbrandi/Repo-Governance/pull/9)

## Context

A process may already be defined in shared governance or adopted locally even when it is not immediately recalled during a conversation or task. Confusing a missing recollection, an inaccessible tool operation, or incomplete local automation with the absence of a normative process can lead to duplicate rules, incorrect status reports, and avoidable changes.

## Decision

Before claiming that a process is undefined, proposing a potentially overlapping process, reporting adoption or implementation, or taking a consequential action governed by an existing rule, verify the applicable normative source and local evidence using the shared [Normative Process Verification](../governance/PROCESS-VERIFICATION.md) procedure.

Keep definition, adoption, implementation, execution capability, and completion as separate states. Use the exact governance revision adopted by a project when assessing its obligations. Treat conversation history as a discovery aid, not as a replacement for authoritative repository evidence.

When execution is blocked by a tool, permission, or environment limitation, preserve the existing process, report the concrete blocker, and investigate an authorized execution path. Do not infer that the process is missing or replace it with an improvised rule.

## Rationale

Verifying the applicable source before making claims prevents repeated decisions and protects the integrity of previously approved governance. Separating normative status from operational capability also makes limitations and follow-up work precise without weakening established requirements.

## Scope and exclusions

This is a shared process for repositories that explicitly adopt the applicable governance revision. It governs how existing rules and decisions are verified; it does not centralize project management, replace project-specific policies, or prescribe project technical implementation.

## Consequences

- Shared governance documents must remain discoverable and linked from the governance navigation.
- Adopting projects should use their pinned governance SHA and maintain a clear local adoption reference.
- Material conclusions should cite the source and evidence inspected.
- Unavailable evidence must be reported as unknown or unverifiable, not as proof of absence.
- Existing specific processes remain authoritative for their subject matter.

## Review conditions

Revisit this decision if adoption reveals ambiguity in the source hierarchy, the verification sequence creates disproportionate overhead, or a recurring evidence gap is demonstrated.
