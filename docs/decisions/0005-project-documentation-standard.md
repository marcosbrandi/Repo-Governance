# Decision 0005 — Shared Project Documentation Standard

**Status:** Proposed  
**Date:** 2026-12-23

## Context

The active Rockpedia ecosystem repositories have independently evolved their README, roadmap, project-status, decision and history documents. The result is inconsistent structure and mixed responsibilities: some READMEs contain long implementation examples or historical closeouts; some roadmaps include extensive execution logs; progress percentages use different or provisional calculation methods; and some repositories lack a distinct project-history index.

The ecosystem needs a common structure that makes current reality, approved future direction, active work, durable decisions and historical actions easy to distinguish.

## Decision proposed

Adopt the [Shared Project Documentation Standard](../governance/PROJECT-DOCUMENTATION-STANDARD.md) across active ecosystem repositories.

The standard establishes:
- a consistent README purpose and section structure;
- a canonical detailed roadmap with atomic acceptance criteria;
- a separate chronological project-history document for significant completed actions and milestones;
- indexed decision records with explicit current/superseded status;
- an optional, concise current project-status snapshot where branch or operational complexity justifies it; and
- one equal-weight progress calculation for every project.

The progress score is Completed = 1, Partial = 0.5 and Pending = 0. Phase and overall percentages use active acceptance criteria; overall progress is calculated directly across all active criteria, not by averaging phase percentages. Parked, deferred, cancelled and exploratory work is excluded from the active denominator. Values are rounded to one decimal place.

## Ownership and boundaries

This decision standardizes documentation responsibilities and progress arithmetic only. Each project continues to own its product/technical scope, architecture, priorities, roadmap phases, acceptance criteria, decisions, history and release authority. It does not require identical project content or technology.

## Adoption impact

This is a compatible new shared documentation process. Intended governance increment: MINOR, subject to normal merge, exact-SHA validation, publication and independent project-adoption. No project is considered adopted merely because this proposal is published.

## Consequences

- Existing documentation must be reviewed and reorganized without losing meaningful history or evidence.
- Completed criteria remain visible in the roadmap for reproducible progress; detailed action narratives move to project history.
- Unverified percentages must be recalculated using the common formula or omitted until criteria/evidence are repaired.
- Project-specific documents that duplicate canonical responsibilities should be consolidated or explicitly scoped.
