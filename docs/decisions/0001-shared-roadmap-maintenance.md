# Decision 0001 — Shared Roadmap Maintenance Process

- **Date:** 2026-12-23
- **Status:** Accepted and integrated
- **Decision owner:** Repo-Governance repository owner
- **Normative commit:** `63225a874e717edd135d0cddae321b19d49a1ed0`
- **Origin:** [Pull request #2](https://github.com/marcosbrandi/Repo-Governance/pull/2)

## Context

The active RockPedia ecosystem repositories need a consistent way to keep detailed roadmaps, README progress summaries, and project tracking issues aligned after meaningful work. Without a shared procedure, evidence and status can drift, and an open proposal can be mistaken for integrated work.

## Decision

Adopt one shared, process-only roadmap maintenance procedure, maintained in Repo-Governance. Each adopting repository must:

1. Maintain its own detailed roadmap, priorities, metrics, and tracking issue.
2. Update the detailed roadmap after meaningful work is completed or a material status change occurs.
3. Synchronize a concise progress summary in its README without duplicating the detailed roadmap.
4. Update its own tracking issue with current work, evidence, and next actions.
5. Record repository, branch, exact SHA, PR and merge evidence, CI result tied to that SHA, validation level/outcome, and remaining work.
6. Distinguish proposed, in-progress, integrated, and validated states; merging alone does not imply validation.
7. Adopt this process through a project-owned change that pins the exact governance commit/version.

## Rationale

A single shared definition reduces duplicated process decisions while preserving project ownership. Exact commit pinning makes adoption auditable and prevents future changes to the shared repository from silently changing a project's obligations.

## Scope and exclusions

This decision applies to repositories that explicitly adopt the baseline within the RockPedia ecosystem. It does not centrally modify project roadmaps, priorities, metrics, issues, architecture, technology choices, or product scope. Forge remains excluded unless explicitly brought into scope by a later decision.

## Consequences

- Repo-Governance owns the shared process and its version history.
- Each project owns the application of the process and records its adopted version locally.
- Future amendments require a normal branch and pull request in Repo-Governance.
- A later governance version does not automatically replace an already adopted version in any project.

## Review conditions

Revisit this decision only when an actual adoption reveals ambiguity, a recurring cross-project gap is demonstrated, or the scope/ownership model is explicitly changed.
