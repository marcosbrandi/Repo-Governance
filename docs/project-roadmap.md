# Project Roadmap

**Status:** Initial shared governance baseline integrated; operational validation and ecosystem adoption remain planned.

This roadmap belongs to Repo-Governance. It tracks only the evolution of this repository and does not represent or prioritize work in other projects.

## Phase 1 — Establish the shared process

- [x] Create the repository and protect the default branch.
- [x] Draft the governance scope, principles, and adoption model.
- [x] Draft the shared roadmap-maintenance procedure.
- [x] Review and integrate the initial governance proposal.
- [x] Record the accepted baseline commit and adoption instructions.

## Phase 2 — Make the process operational

- [ ] Define lightweight validation for governance documentation.
- [x] Add an explicit governance decision record for the accepted baseline.
- [ ] Establish a practical process for publishing and communicating version changes.

## Phase 3 — Support ecosystem adoption

- [ ] Inventory active repositories and their current roadmap artifacts.
- [ ] Prepare project-specific adoption PRs without changing project priorities or roadmaps.
- [ ] Record each project's adopted governance commit and local artifact mapping.
- [ ] Identify and resolve only demonstrated cross-project process gaps.

## Evidence and status

- Proposal branch: `governance/initial-roadmap-process`
- Pull request: [#2 — establish shared roadmap maintenance process](https://github.com/marcosbrandi/Repo-Governance/pull/2)
- Reviewed proposal head SHA: `a198c67bf9212f527abfe9a23922037ff9055e36`
- Integration commit (squash): `63225a874e717edd135d0cddae321b19d49a1ed0`
- Integration status: merged into `master`.
- CI/workflow status: no workflow runs or commit status checks were configured/reported for the reviewed proposal SHA; no automated CI pass is claimed.
- Manual validation: reviewed all 13 changed files, scope boundaries, status semantics, adoption/version pinning, relative links, evidence requirements, and branch ruleset. Corrected the stale evidence placeholder before merge.

The normative baseline is the integrated commit above. Adopting projects must reference this exact commit (or a later explicitly approved version) through their own project-level change.

## Next action

Define lightweight documentation validation, then prepare project-owned adoption changes. Do not change project roadmaps, priorities, or tracking issues centrally.
