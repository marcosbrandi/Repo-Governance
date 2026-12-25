# Project Roadmap

**Authoritative branch:** `master`  
**Last reconciled master commit:** `40defd73fb4fbb11e5aa0f53969fd5989dab745b`  
**Current published baseline:** [v1.5.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.5.0)

This roadmap covers Repo-Governance itself. It does not prioritize or manage work in adopter repositories.

## Progress summary

| Phase | Completed points / active criteria | Progress |
|---|---:|---:|
| 1. Shared governance foundation | 4 / 4 | 100.0% |
| 2. Operational governance lifecycle | 6 / 6 | 100.0% |
| 3. Baseline publication and ecosystem adoption | 8 / 8 | 100.0% |
| 4. Execution environment resilience | 1 / 1 | 100.0% |
| **Overall** | **18 / 18** | **100.0%** |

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
- [x] Require evidence-based verification of GitHub workflow event identity and authorization conditions before declaring integration trigger limitations (Decision 0007; PR #24; merge commit `5791f09b7364327d3183648449b7a39eee4993df`).

**Progress:** 6 / 6 = 100.0%.

## Phase 3 — Baseline publication and ecosystem adoption

**Goal:** Keep governance baselines current while preserving independent adoption decisions.

- [x] Establish the initial v1.0.0 adoption model across the five active adopter projects.
- [x] Complete explicit v1.1.0 adoption PRs in all five active adopter projects.
- [x] Publish v1.2.0 after exact-SHA validation.
- [x] Align Repo-Governance's README, roadmap, history, decision index, and versioning records with the shared project documentation standard (PR #20; merge SHA `6658389af2e8bab1068c8750d64e3de2bc73277e`).
- [x] Publish v1.3.0 as an immutable governance baseline after exact-SHA validation and explicit release authorization (workflow run #51426568574; exact target SHA `6658389af2e8bab1068c8750d64e3de2bc73277e`).
- [x] Record all five independent v1.3.0 adoption decisions after merge and successful exact-SHA post-merge validation (Rockpedia #123, AI-Gateway #108, Auth-Gateway #74, MusicHub #20, Sentinel #18).
- [x] Publish v1.4.0, including Decision 0006, after exact-SHA validation and owner-authorized release publication (target SHA `b928c4eeaee2aed1f0d4cf04510d7bfd9f1d945d`; workflow run #51714245117).
- [x] Publish the MINOR governance baseline containing Decision 0007 after exact-SHA validation and owner-authorized release publication: [v1.5.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.5.0), exact target SHA `40defd73fb4fbb11e5aa0f53969fd5989dab745b`; controlled publication [run #51716335722](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51716335722) succeeded and verified the annotated tag and Release.

**Progress:** 8 / 8 = 100.0%.

## Phase 4 — Execution environment resilience

**Goal:** Ensure missing local tools or dependencies do not prematurely stop otherwise feasible work, while preserving authorization and validation requirements.

- [x] Define a reusable process for assessing, provisioning, and validating work through authorized alternative execution environments when local capabilities are unavailable (Decision 0006; merged in PR #22 at `cd82a1dd5c59710e1372134f4fff8245e5abf301`; post-merge documentation validation [run #51713346634](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51713346634) succeeded; validated source-branch cleanup [run #51713368792](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51713368792) succeeded).

**Progress:** 1 / 1 = 100.0%.

## Dependencies and next actions

The v1.5.0 publication milestone is complete. Each adopter must independently decide whether and when to upgrade; no project is upgraded automatically. The adoption registry is updated only after each project's own PR is merged and its required post-merge validation succeeds.

## Parked and exploratory work

Potential future process improvements are not part of the active roadmap. Admit an item only after evidence from real project work demonstrates that a common definition would solve a recurring cross-project problem without centralizing project management or constraining project-specific implementation.

## Evidence navigation

- [Project history](project-history.md) contains significant completed events, PRs, exact commits, CI runs, release, adoption, and cleanup evidence.
- [Decision index](decisions/README.md) contains durable governance decisions and their status.
- [Ecosystem adoption registry](../README.md#ecosystem-adoption-status) identifies the exact baseline adopted by each project.
- [Tracking issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1) records the governance execution queue and supporting evidence.
