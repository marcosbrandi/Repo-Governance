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
- Defines normative-process verification, alternative execution environment assessment, and validated branch lifecycle practices.
- Provides documentation validation and controlled, exact-SHA governance release publication.
- Tracks the governance baseline explicitly adopted by each active project.
- Defines a common documentation structure and equal-weight roadmap progress calculation.

## Planned direction

The alternative execution environment process is now normative in `master` through Decision 0006 and the updated Normative Process Verification procedure. Its next MINOR governance publication is pending; project adoption remains a separate, project-owned decision. Each project remains responsible for its own implementation, priorities, and roadmap.

## Architecture and integrations

This is a documentation- and GitHub-workflow-based governance repository. GitHub pull requests are the change-control mechanism; GitHub Actions validates documentation, performs controlled release publication, and runs the repository's validated branch-cleanup process. Projects consume governance by recording an exact commit SHA and optional release tag in their own adoption records.

## Project progress

| Phase | Progress |
|---|---:|
| Shared governance foundation | 100.0% (4 / 4) |
| Operational governance lifecycle | 100.0% (5 / 5) |
| Baseline publication and ecosystem adoption | 85.7% (6 / 7) |
| Execution environment resilience | 100.0% (1 / 1) |
| **Overall** | **94.1% (16 / 17)** |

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

The latest published normative baseline remains [v1.3.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.3.0), targeting exact commit `6658389af2e8bab1068c8750d64e3de2bc73277e`. The controlled publication workflow [run #51426568574](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51426568574) completed successfully. The additional process merged afterward is normative in `master` but is not yet included in a published release.

### Ecosystem adoption status

The registry records the latest governance baseline explicitly adopted by each active project. The exact SHA is authoritative; the version is its human-readable release alias.

| Repository | Adopted baseline | Exact governance SHA | Status | Adoption PR |
|---|---|---|---|---|
| [Rockpedia](https://github.com/marcosbrandi/Rockpedia) | v1.3.0 | `6658389af2e8bab1068c8750d64e3de2bc73277e` | Adopted; validated | [#123](https://github.com/marcosbrandi/Rockpedia/pull/123) |
| [AI-Gateway](https://github.com/marcosbrandi/AI-Gateway) | v1.3.0 | `6658389af2e8bab1068c8750d64e3de2bc73277e` | Adopted; validated | [#108](https://github.com/marcosbrandi/AI-Gateway/pull/108) |
| [Auth-Gateway](https://github.com/marcosbrandi/Auth-Gateway) | v1.3.0 | `6658389af2e8bab1068c8750d64e3de2bc73277e` | Adopted; validated | [#74](https://github.com/marcosbrandi/Auth-Gateway/pull/74) |
| [MusicHub](https://github.com/marcosbrandi/MusicHub) | v1.3.0 | `6658389af2e8bab1068c8750d64e3de2bc73277e` | Adopted; validated | [#20](https://github.com/marcosbrandi/MusicHub/pull/20) |
| [Sentinel](https://github.com/marcosbrandi/Sentinel) | v1.3.0 | `6658389af2e8bab1068c8750d64e3de2bc73277e` | Adopted; validated | [#18](https://github.com/marcosbrandi/Sentinel/pull/18) |

All five adoption PRs were merged into their respective `master` branches. Post-merge validation succeeded on each exact merge SHA, the configured cleanup workflows succeeded, and subsequent branch lookups confirmed that all five source branches are absent. Detailed evidence is recorded in [project history](docs/project-history.md) and [tracking issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1).

Update a row only after the project's adoption PR is merged and its required post-merge validation succeeds. A published release never implies automatic adoption. Repo-Governance publishes baselines and does not adopt its own releases.

## Change control

All normative changes are proposed on branches and reviewed through pull requests. A shared rule becomes normative when its change is merged into `master`; a versioned baseline is published only after exact-SHA validation and the controlled release process. Each adopter explicitly chooses its own upgrade through a separate PR.
