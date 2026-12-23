# Repo-Governance

Shared, process-only governance for the active repositories in the Rockpedia ecosystem.

## Purpose

Repo-Governance identifies, defines, versions, and maintains processes that are genuinely reusable across ecosystem projects. It provides common process references without centralizing project management or replacing project-level decisions.

## Scope and ownership

This repository owns shared governance processes, their rationale, versioned publication, and adoption tracking.

Each project retains ownership of its product and technical scope, architecture, priorities, implementation, acceptance criteria, roadmap, and release decisions. Repo-Governance does not define project technology stacks or manage project backlogs.

Active ecosystem repositories are Repo-Governance, Rockpedia, Auth-Gateway, AI-Gateway, MusicHub, and Sentinel. Historical reference repositories and Forge are outside the active adoption registry.

## Current capabilities

- Defines shared roadmap maintenance and roadmap-to-codebase reconciliation.
- Defines normative-process verification and validated branch lifecycle practices.
- Provides documentation validation and controlled, exact-SHA governance release publication.
- Tracks the governance baseline explicitly adopted by each active project.
- Defines a common documentation structure and equal-weight roadmap progress calculation. Project adoption remains independent.

## Planned direction

- Align Repo-Governance's own README, roadmap, history, and decision index with the shared documentation standard.
- Publish the documentation standard as a versioned governance baseline after the required documentation alignment and validation.
- Let each active project independently assess and adopt the published baseline through its own pull request.
- Continue identifying shared process gaps only when evidence shows a recurring cross-project need.

These items are planned; publication does not automatically update adopter repositories.

## Architecture and integrations

This is a documentation- and GitHub-workflow-based governance repository. GitHub pull requests are the change-control mechanism; GitHub Actions validates documentation and performs controlled release publication. Projects consume governance by recording an exact commit SHA and optional release tag in their own adoption records.

## Project progress

| Phase | Progress |
|---|---:|
| Shared governance foundation | 100.0% (4 / 4) |
| Operational governance lifecycle | 100.0% (5 / 5) |
| Baseline publication and ecosystem adoption | 50.0% (3 / 6) |
| **Overall** | **80.0% (12 / 15)** |

Progress uses equal-weight active acceptance criteria: Completed = 1, Partial = 0.5, Pending = 0. Parked, deferred, cancelled, and exploratory work is excluded. See the [detailed roadmap](docs/project-roadmap.md) and [shared documentation standard](docs/governance/PROJECT-DOCUMENTATION-STANDARD.md) for the calculation rules.

## Getting started

Start with [Governance Principles](docs/governance/PRINCIPLES.md), then consult the process documents relevant to the change. Contributors should use the [pull request process](docs/governance/PULL-REQUESTS.md) and verify the exact branch/SHA before proposing a normative change.

## Documentation

- [Detailed roadmap](docs/project-roadmap.md)
- [Project history](docs/project-history.md)
- [Decision index](docs/decisions/README.md)
- [Governance process index](docs/governance/README.md)
- [Shared project documentation standard](docs/governance/PROJECT-DOCUMENTATION-STANDARD.md)
- [Versioning and publication](docs/governance/VERSIONING.md)
- [Automated release publication](docs/governance/RELEASE-PUBLICATION-AUTOMATION.md)
- [Ecosystem adoption registry](#ecosystem-adoption-status)
- [Tracking issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1)
- [Release-control issue #15](https://github.com/marcosbrandi/Repo-Governance/issues/15)

## Current published baseline

The latest published normative baseline is [v1.2.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.2.0), targeting exact commit `bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71`. The annotated tag and GitHub Release were verified against that commit.

### Ecosystem adoption status

The registry records the latest governance baseline explicitly adopted by each active project. The exact SHA is authoritative; the version is its human-readable release alias.

| Repository | Adopted baseline | Exact governance SHA | Status | Adoption PR |
|---|---|---|---|---|
| [Rockpedia](https://github.com/marcosbrandi/Rockpedia) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | v1.2.0 available | [#117](https://github.com/marcosbrandi/Rockpedia/pull/117) |
| [AI-Gateway](https://github.com/marcosbrandi/AI-Gateway) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | v1.2.0 available | [#106](https://github.com/marcosbrandi/AI-Gateway/pull/106) |
| [Auth-Gateway](https://github.com/marcosbrandi/Auth-Gateway) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | v1.2.0 available | [#72](https://github.com/marcosbrandi/Auth-Gateway/pull/72) |
| [MusicHub](https://github.com/marcosbrandi/MusicHub) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | v1.2.0 available | [#18](https://github.com/marcosbrandi/MusicHub/pull/18) |
| [Sentinel](https://github.com/marcosbrandi/Sentinel) | v1.1.0 | `3dcc570dfa5246ad89012a9c9aef9328044b0fbe` | v1.2.0 available | [#16](https://github.com/marcosbrandi/Sentinel/pull/16) |

Update a row only after the project's adoption PR is merged and its required post-merge validation succeeds. Record the exact adopted SHA and PR. A published release never implies automatic adoption. Repo-Governance publishes baselines and does not adopt its own releases.

## Change control

All normative changes are proposed on branches and reviewed through pull requests. A shared rule becomes normative when its change is merged into `master`; a versioned baseline is published only after exact-SHA validation and the controlled release process. Each adopter explicitly chooses its own upgrade through a separate PR.
