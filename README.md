# Repository Governance

Shared, process-only governance for the active repositories in the Rockpedia ecosystem.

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
- [Roadmap-to-codebase reconciliation](docs/governance/ROADMAP-CODEBASE-RECONCILIATION.md)
- [Documentation synchronization](docs/governance/DOCUMENTATION-SYNC.md)
- [Documentation validation](docs/governance/DOCUMENTATION-VALIDATION.md)
- [Governance versioning and publication](docs/governance/VERSIONING.md)
- [Automated governance release publication](docs/governance/RELEASE-PUBLICATION-AUTOMATION.md)
- [Branch strategy](docs/governance/BRANCH-STRATEGY.md)
- [Branch lifecycle and validated cleanup](docs/governance/BRANCH-LIFECYCLE.md)
- [Repo-Governance branch cleanup implementation](docs/governance/LOCAL-BRANCH-CLEANUP.md)
- [Pull request process](docs/governance/PULL-REQUESTS.md)
- [Repository adoption](docs/adoption/REPOSITORY-ADOPTION.md)
- [Decision records](docs/decisions/README.md)
- [This repository's roadmap](docs/project-roadmap.md)
- [Governance tracking issue](https://github.com/marcosbrandi/Repo-Governance/issues/1)
- [Release-control issue](https://github.com/marcosbrandi/Repo-Governance/issues/15)

## Current progress

- **Phase 1 — Shared process baseline:** integrated in `master`.
- **Phase 2 — Operational validation:** documentation validation, versioning policy and immutable release publication integrated; v1.1.0 published. Controlled release automation is proposed in an open PR.
- **Phase 3 — Ecosystem adoption:** all five active projects have adopted the v1.1.0 baseline through individual PRs, with post-merge validation and eligible source-branch cleanup verified. Branch lifecycle, normative process verification, and local cleanup automation are integrated.

See the [detailed roadmap](docs/project-roadmap.md) for evidence and next actions. Progress is status-based; no percentage is published until a consistent calculation method is defined.

## Status

The latest published normative baseline is [v1.1.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.1.0), identifying exact commit `3dcc570dfa5246ad89012a9c9aef9328044b0fbe`. The annotated tag and GitHub Release were verified against that commit. The five active projects — Rockpedia, AI-Gateway, Auth-Gateway, MusicHub and Sentinel — have each adopted this exact baseline through an individual pull request, with post-merge validation completed. Adoption evidence is maintained in the [tracking issue](https://github.com/marcosbrandi/Repo-Governance/issues/1).

New changes merged into this repository do not automatically change an adopting project's baseline. Each project remains pinned to its recorded exact SHA until it approves a separate upgrade PR.

## Change control

All changes are proposed on branches and reviewed through pull requests. A governance rule becomes normative only after its pull request is merged into the default branch. Each adopting project records the exact governance commit it has adopted.
