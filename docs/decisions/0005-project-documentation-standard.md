# Decision 0005 — Shared Project Documentation Standard

**Status:** Accepted  
**Date:** 2026-12-23  
**Accepted in:** [merge commit `74a85896a914acd49432f5b464713025f9e139f5`](https://github.com/marcosbrandi/Repo-Governance/commit/74a85896a914acd49432f5b464713025f9e139f5)  
**Proposal:** [PR #19](https://github.com/marcosbrandi/Repo-Governance/pull/19)

## Context

The active Rockpedia ecosystem repositories independently evolved their README, roadmap, project-status, decision, and history documents. Their structures and responsibilities became inconsistent. Some READMEs contained lengthy implementation examples or historical closeouts; some roadmaps included execution logs; progress percentages used different or provisional calculations; and some repositories lacked a distinct project-history index.

The ecosystem needs a common structure that distinguishes current reality, approved future direction, active work, durable decisions, and historical actions.

## Decision

Adopt the [Shared Project Documentation Standard](../governance/PROJECT-DOCUMENTATION-STANDARD.md) as the common documentation process for active ecosystem repositories.

The standard establishes:
- a consistent README purpose and section structure;
- a canonical detailed roadmap with atomic acceptance criteria;
- a separate project-history document for significant completed actions and milestones;
- indexed decision records with explicit current/superseded status;
- an optional concise current project-status snapshot where branch or operational complexity justifies it; and
- one equal-weight roadmap progress calculation.

The progress score is Completed = 1, Partial = 0.5, and Pending = 0. Phase and overall percentages use active acceptance criteria. Overall progress is calculated directly across all active criteria, not by averaging phase percentages. Parked, deferred, cancelled, and exploratory work is excluded from the active denominator. Values are rounded to one decimal place, with numerator and denominator recorded.

## Ownership and boundaries

This decision standardizes documentation responsibilities and progress arithmetic only. Each project retains ownership of product and technical scope, architecture, priorities, roadmap phases, acceptance criteria, decisions, history, and release authority. It does not require identical project content or technology.

## Adoption impact

This is a compatible new shared documentation process. Its intended publication increment is MINOR. Publication requires exact-SHA validation and the controlled release process. Each active project must independently assess and adopt the baseline through its own PR. Publication does not imply adoption.

## Consequences

- Existing documentation must be reviewed and reorganized without losing meaningful history or evidence.
- Completed criteria remain visible in roadmaps for reproducible progress; detailed action narratives move to project history.
- Unverified percentages must be recalculated using the common formula or omitted until criteria and evidence are repaired.
- Project-specific documents that duplicate canonical responsibilities should be consolidated or explicitly scoped.
