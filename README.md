# Repository Governance

Shared, process-only governance for the active repositories in the RockPedia ecosystem.

## Purpose

This repository identifies, defines, versions, and maintains processes that are genuinely reusable across projects. It provides a common reference; it does not manage project backlogs or replace project-level decisions.

## Scope

- Define shared ways of working where consistency reduces ambiguity or duplicated effort.
- Publish adoption guidance and versioned normative references.
- Maintain the history and rationale of shared governance decisions.
- Improve the governance process through the same controlled workflow required of adopting repositories.

## Out of scope

This repository does not define product requirements, technical architecture, technology stacks, coding standards, project priorities, release plans, or project-specific acceptance criteria. Those remain owned by each project. Forge is currently outside this governance initiative.

## Start here

- [Governance principles](docs/governance/PRINCIPLES.md)
- [Normative process verification](docs/governance/PROCESS-VERIFICATION.md)
- [Roadmap maintenance process](docs/governance/ROADMAP-MAINTENANCE.md)
- [Documentation synchronization](docs/governance/DOCUMENTATION-SYNC.md)
- [Documentation validation](docs/governance/DOCUMENTATION-VALIDATION.md)
- [Governance versioning and publication](docs/governance/VERSIONING.md)
- [Branch strategy](docs/governance/BRANCH-STRATEGY.md)
- [Branch lifecycle and validated cleanup](docs/governance/BRANCH-LIFECYCLE.md)
- [Repo-Governance cleanup implementation](docs/governance/LOCAL-BRANCH-CLEANUP.md)
- [Pull request process](docs/governance/PULL-REQUESTS.md)
- [Repository adoption](docs/adoption/REPOSITORY-ADOPTION.md)
- [Decision records](docs/decisions/README.md)
- [This repository's roadmap](docs/project-roadmap.md)
- [Governance tracking issue](https://github.com/marcosbrandi/Repo-Governance/issues/1)

## Current progress

- **Phase 1 — Shared process baseline:** integrated in `master`.
- **Phase 2 — Operational validation:** local Markdown-link validation, versioning/publication policy, and validated branch cleanup automation are integrated.
- **Phase 3 — Ecosystem adoption:** tracked separately through project-owned adoption records and PRs.

See the [detailed roadmap](docs/project-roadmap.md) for scope, evidence, and next actions. Progress is status-based; no percentage is published until a consistent calculation method is defined.

## Status

The initial roadmap-maintenance baseline is commit `63225a874e717edd135d0cddae321b19d49a1ed0`. The current integrated governance revision, including the versioning policy, is `e12aed26b352e46977479e3fa96b1832076bc7b1`. The governance process and automation evolve through merged pull requests. Other repositories are not automatically enrolled; each project records the exact commit SHA it adopts.

## Change control

All changes are proposed on branches and reviewed through pull requests. A governance rule becomes normative only after its pull request is merged into the default branch. Each adopting project records the exact governance commit it has adopted.
