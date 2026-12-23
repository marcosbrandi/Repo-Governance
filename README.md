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
- [Shared project documentation standard](docs/governance/PROJECT-DOCUMENTATION-STANDARD.md)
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
- **Phase 2 — Operational validation:** documentation validation, versioning policy, immutable release publication, and controlled release automation are integrated.
- **Phase 3 — Ecosystem adoption:** all five active projects have adopted v1.1.0 through individual PRs. The v1.2.0 baseline is published; project-owned adoption PRs remain pending.

See the [detailed roadmap](docs/project-roadmap.md) for evidence and next actions. Progress is status-based; no percentage is published until a consistent calculation method is defined.

## Status

The latest published normative baseline is [v1.2.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.2.0), identifying exact commit `bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71`. The annotated tag and GitHub Release were verified against that commit.

### Ecosystem Adoption Status

The registry below records the latest baseline explicitly adopted by each active ecosystem project. The exact commit SHA is authoritative; the version is its human-readable release alias. A published governance release does not imply adoption by any project.

| Repository | Adopted baseline | Exact governance SHA | Status | Adoption PR |
|---|---|---|---|---|
| [Rockpedia](https://github.com/marcosbrandi/Rockpedia) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | Update available: v1.2.0 | [#117](https://github.com/marcosbrandi/Rockpedia/pull/117) |
| [AI-Gateway](https://github.com/marcosbrandi/AI-Gateway) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | Update available: v1.2.0 | [#106](https://github.com/marcosbrandi/AI-Gateway/pull/106) |
| [Auth-Gateway](https://github.com/marcosbrandi/Auth-Gateway) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | Update available: v1.2.0 | [#72](https://github.com/marcosbrandi/Auth-Gateway/pull/72) |
| [MusicHub](https://github.com/marcosbrandi/MusicHub) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | Update available: v1.2.0 | [#18](https://github.com/marcosbrandi/MusicHub/pull/18) |
| [Sentinel](https://github.com/marcosbrandi/Sentinel) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | Update available: v1.2.0 | [#16](https://github.com/marcosbrandi/Sentinel/pull/16) |

**Registry maintenance:** update a project's row only after its adoption PR has been merged and the required post-merge validation has succeeded. Record the exact adopted governance SHA and link the adoption PR. Until then, keep the previous baseline and show the newer release as available. Repo-Governance is the publisher of these baselines, not an adopter of its own releases. Historical reference repositories and Forge are not listed as active adopters.

Each project remains pinned to its recorded exact SHA until it approves a separate upgrade PR. Use this registry after each governance release to identify precisely which project repositories need an adoption PR; do not create or merge those PRs automatically.

## Change control

All changes are proposed on branches and reviewed through pull requests. A governance rule becomes normative only after its pull request is merged into the default branch. Each adopting project records the exact governance commit it has adopted.
