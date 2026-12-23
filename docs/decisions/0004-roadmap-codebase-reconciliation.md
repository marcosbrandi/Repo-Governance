# Decision 0004 — Roadmap-to-Codebase Reconciliation

- **Date:** 2026-12-23
- **Status:** Proposed
- **Decision owner:** Repo-Governance repository owner
- **Intended publication:** v1.2.0 (MINOR), subject to merge and release
- **Origin:** roadmap/README review across the active Rockpedia ecosystem

## Context

A detailed roadmap and README can agree with each other while both describe an outdated or incomplete implementation state. A completed checklist item, a phase percentage or a README capability statement must be supported by the actual codebase and appropriate validation evidence. Multi-branch repositories also require explicit identification of the branch that owns implementation.

## Decision

Add a mandatory shared reconciliation step to the roadmap-maintenance process. Before declaring roadmap work complete or changing progress estimates, each adopting repository must inspect its authoritative implementation ref and exact SHA, map completion claims to relevant code/configuration/tests and validation evidence, and synchronize the README summary with the verified detailed roadmap.

The README is a concise projection of the detailed roadmap, but both must be checked against the codebase. Percentages require a documented, reproducible calculation method; otherwise they must be omitted.

The complete procedure and evidence examples are defined in [Roadmap-to-Codebase Reconciliation](../governance/ROADMAP-CODEBASE-RECONCILIATION.md).

## Scope

This requirement applies to all active repositories in the Rockpedia ecosystem, including Repo-Governance itself. Each project retains ownership of its implementation, roadmap, priorities, estimates, acceptance criteria, tracking issue and release decisions. A repository with separate documentation and implementation branches must identify the authoritative refs and exact SHAs.

## Rationale

The requirement closes a demonstrated gap in the existing roadmap-maintenance process: document-to-document consistency does not establish implementation accuracy. Evidence-based reconciliation prevents proposed work, code scaffolding, merged-but-unvalidated work and production-ready capabilities from being conflated.

## Consequences

- Every material roadmap update includes a codebase reconciliation against an exact implementation SHA.
- Completed activities require evidence appropriate to their acceptance criteria.
- README phase/progress summaries must match the detailed roadmap and verified implementation status.
- Open PRs and draft work remain proposed and do not count as integrated delivery.
- Existing adopters remain pinned to their current governance SHA until each project approves a separate upgrade PR.
- The new requirement is compatible with the existing process and is intended for the next MINOR governance release, v1.2.0.

## Alternatives considered

- **Only require README/roadmap synchronization:** rejected because two stale documents can agree while contradicting the codebase.
- **Automate semantic roadmap verification completely:** rejected as a universal requirement because project acceptance criteria and implementation evidence are domain-specific. Automation may supplement, but not replace, the required evidence review.

## Review conditions

Revisit the procedure only if recurring project evidence shows that its minimum checks are impractical, incomplete or duplicative. Any change must preserve project autonomy and exact-SHA evidence.
