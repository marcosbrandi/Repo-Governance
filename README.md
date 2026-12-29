# Repo-Governance

Shared governance for the active repositories in the Rockpedia ecosystem.

## Purpose

Repo-Governance identifies, defines, versions, and maintains processes that are genuinely reusable across ecosystem projects. This proposal adds a carefully bounded catalogue of optional, non-binding engineering recommendations for recurring cross-project concerns, without centralizing project management or replacing project-level technical decisions.

## Scope and ownership

This repository owns shared governance processes and, if the proposed scope amendment is accepted, optional engineering recommendations that projects may choose to adopt.

Each project retains ownership of its product and technical scope, architecture, priorities, implementation, acceptance criteria, roadmap, and release decisions. An engineering recommendation is guidance, not a mandatory requirement; a project may adopt, adapt, defer, or reject it based on its own architecture and documented decisions.

Active ecosystem repositories are Repo-Governance, Rockpedia, Auth-Gateway, AI-Gateway, MusicHub, and Sentinel. Historical reference repositories and Forge are outside the active adoption registry.

## Current capabilities

- Defines shared roadmap maintenance and roadmap-to-codebase reconciliation.
- Defines normative-process verification, GitHub workflow event-identity verification, alternative execution environment assessment, and validated branch lifecycle practices.
- Provides documentation validation and controlled, exact-SHA governance release publication.
- Tracks the governance baseline explicitly adopted by each active project.
- Defines a common documentation structure and equal-weight roadmap progress calculation.
- **Proposed:** publishes optional engineering recommendations for recurring cross-project concerns, beginning with avoiding N+1 I/O patterns.

## Planned direction

Decision 0006 is included in v1.4.0. Decision 0007 is included in the published v1.5.0 baseline.

[Proposed Decision 0008](docs/decisions/0008-recommended-engineering-guidance.md) asks whether the repository's scope should include optional, non-binding engineering recommendations. The initial recommendation is [Avoiding N+1 I/O](docs/engineering/RECOMMENDED-NPLUS1-AVOIDANCE.md). These documents are proposed until the change is reviewed and merged; they do not alter the currently published v1.5.0 baseline.

## Architecture and integrations

This is a documentation- and GitHub-workflow-based governance repository. GitHub pull requests are the change-control mechanism; GitHub Actions validates documentation, performs controlled release publication, and runs the repository's validated branch-cleanup process. Projects consume governance by recording an exact commit SHA and optional release tag in their own adoption records.

## Project progress

| Phase | Progress |
|---|---:|
| Shared governance foundation | 100.0% (4 / 4) |
| Operational governance lifecycle | 100.0% (6 / 6) |
| Baseline publication and ecosystem adoption | 100.0% (8 / 8) |
| Execution environment resilience | 100.0% (1 / 1) |
| **Overall** | **100.0% (18 / 18)** |

Progress uses equal-weight active acceptance criteria: Completed = 1, Partial = 0.5, Pending = 0. Parked, deferred, cancelled, and exploratory work is excluded. See the [detailed roadmap](docs/project-roadmap.md) and [shared documentation standard](docs/governance/PROJECT-DOCUMENTATION-STANDARD.md) for the calculation rules.

## Getting started

Start with [Governance Principles](docs/governance/PRINCIPLES.md), then consult the process documents relevant to the change. Contributors should use the [pull request process](docs/governance/PULL-REQUESTS.md) and verify the exact branch/SHA before proposing a normative change.

## Documentation

- [Detailed roadmap](docs/project-roadmap.md)
- [Project history](docs/project-history.md)
- [Decision index](docs/decisions/README.md)
- [Governance process index](docs/governance/README.md)
- [Proposed engineering recommendations](docs/engineering/README.md)
- [Shared project documentation standard](docs/governance/PROJECT-DOCUMENTATION-STANDARD.md)
- [Versioning and publication](docs/governance/VERSIONING.md)
- [Automated release publication](docs/governance/RELEASE-PUBLICATION-AUTOMATION.md)
- [Ecosystem adoption registry](#ecosystem-adoption-status)
- [Tracking issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1)
- [Release-control issue #15](https://github.com/marcosbrandi/Repo-Governance/issues/15)

## Current published baseline

The latest published normative baseline is [v1.5.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.5.0), targeting exact commit `40defd73fb4fbb11e5aa0f53969fd5989dab745b`. The controlled publication workflow [run #51716335722](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51716335722) completed successfully and verified the annotated tag and GitHub Release. Decision 0007 is included in this baseline. The proposed Decision 0008 and engineering recommendation are not part of v1.5.0.

### Ecosystem adoption status

The registry records the latest governance baseline explicitly adopted by each active project. The exact SHA is authoritative; the version is its human-readable release alias.

| Repository | Adopted baseline | Exact governance SHA | Status | Adoption PR |
|---|---|---|---|---|
| [Rockpedia](https://github.com/marcosbrandi/Rockpedia) | v1.5.0 | `40defd73fb4fbb11e5aa0f53969fd5989dab745b` | Adopted; validated | [#131](https://github.com/marcosbrandi/Rockpedia/pull/131) |
| [AI-Gateway](https://github.com/marcosbrandi/AI-Gateway) | v1.5.0 | `40defd73fb4fbb11e5aa0f53969fd5989dab745b` | Adopted; validated | [#110](https://github.com/marcosbrandi/AI-Gateway/pull/110) |
| [Auth-Gateway](https://github.com/marcosbrandi/Auth-Gateway) | v1.5.0 | `40defd73fb4fbb11e5aa0f53969fd5989dab745b` | Adopted; validated | [#76](https://github.com/marcosbrandi/Auth-Gateway/pull/76) |
| [MusicHub](https://github.com/marcosbrandi/MusicHub) | v1.5.0 | `40defd73fb4fbb11e5aa0f53969fd5989dab745b` | Adopted; validated | [#27](https://github.com/marcosbrandi/MusicHub/pull/27) |
| [Sentinel](https://github.com/marcosbrandi/Sentinel) | v1.5.0 | `40defd73fb4fbb11e5aa0f53969fd5989dab745b` | Adopted; validated | [#20](https://github.com/marcosbrandi/Sentinel/pull/20) |

All five v1.5.0 adoption PRs were merged into their respective `master` branches. Post-merge validation succeeded on each exact merge SHA, the configured cleanup workflows succeeded, and subsequent branch lookups confirmed that all five adoption source branches are absent. Detailed evidence is recorded in [project history](docs/project-history.md) and [tracking issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1).

Update a row only after the project's adoption PR is merged and its required post-merge validation succeeds. A published release never implies automatic adoption. Repo-Governance publishes baselines and does not adopt its own releases.

## Change control

All normative changes are proposed on branches and reviewed through pull requests. A shared rule becomes normative when its change is merged into `master`; a versioned baseline is published only after exact-SHA validation and the controlled release process. Each adopter explicitly chooses its own upgrade through a separate PR.
