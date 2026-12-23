# Project Roadmap

**Authoritative branch:** `master`  
**Reconciled commit:** `74a85896a914acd49432f5b464713025f9e139f5`  
**Current published baseline:** [v1.2.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.2.0)

This roadmap covers Repo-Governance itself. It does not prioritize or manage work in adopter repositories.

## Progress summary

| Phase | Completed points / active criteria | Progress |
|---|---:|---:|
| 1. Shared governance foundation | 4 / 4 | 100.0% |
| 2. Operational governance lifecycle | 5 / 5 | 100.0% |
| 3. Baseline publication and ecosystem adoption | 3 / 6 | 50.0% |
| **Overall** | **12 / 15** | **80.0%** |

Criteria are equally weighted. Completed = 1, Partial = 0.5, Pending = 0. Parked, deferred, cancelled, and exploratory work is excluded. Overall progress is calculated directly across all active criteria, not by averaging phase percentages.

## Phase 1 — Shared governance foundation

**Goal:** Establish the repository's scope, ownership boundaries, and reusable governance foundation.

- [x] Define the process-only governance scope and project-ownership boundaries.
- [x] Establish shared roadmap-maintenance and tracking expectations.
- [x] Establish governance decision records and exact-SHA adoption principles.
- [x] Add automated documentation-link validation.

**Progress:** 4 / 4 = 100.0%.

## Phase 2 — Operational governance lifecycle

**Goal:** Make the shared processes verifiable, maintainable, and publishable.

- [x] Define branch lifecycle and validated source-branch cleanup requirements.
- [x] Define normative-process verification before declaring gaps or conflicts.
- [x] Define roadmap-to-codebase reconciliation against authoritative source and validation evidence.
- [x] Publish immutable SemVer baselines and automate exact-SHA release publication.
- [x] Maintain an ecosystem adoption registry with project-owned upgrade boundaries.

**Progress:** 5 / 5 = 100.0%.

## Phase 3 — Baseline publication and ecosystem adoption

**Goal:** Keep governance baselines current while preserving independent adoption decisions.

- [x] Establish the initial v1.0.0 adoption model across the five active adopter projects.
- [x] Complete explicit v1.1.0 adoption PRs in all five active adopter projects.
- [x] Publish v1.2.0 after exact-SHA validation.
- [ ] Complete Repo-Governance's own documentation alignment with the shared project documentation standard.
- [ ] Publish the documentation-standard increment as a new immutable governance baseline after validation and explicit release authorization.
- [ ] Record each adopter's independent decision on the new baseline; update the registry only after each project's merge and post-merge validation.

**Progress:** 3 / 6 = 50.0%.

## Dependencies and next actions

1. Complete and validate the Repo-Governance README, roadmap, history, and decision-index alignment.
2. Obtain approval for the exact version-publication command on release-control issue #15.
3. Verify the resulting annotated tag, peeled commit SHA, and GitHub Release.
4. Notify the five adopter projects of the published baseline without opening or merging adoption PRs on their behalf.
5. Review and record each project's adoption only after its own PR and post-merge validation.

## Parked and exploratory work

No additional shared process is currently active without evidence of a recurring cross-project need. Project-specific improvements remain in their respective repositories and are not counted here.

## Evidence navigation

- [Project history](project-history.md) contains significant completed events, PRs, exact commits, CI runs, and release evidence.
- [Decision index](decisions/README.md) contains durable governance decisions and their status.
- [Ecosystem adoption registry](../README.md#ecosystem-adoption-status) identifies the exact baseline adopted by each project.
- [Tracking issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1) records the governance execution queue and supporting evidence.
