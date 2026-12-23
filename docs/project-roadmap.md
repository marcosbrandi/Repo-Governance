# Project Roadmap

**Status:** Initial shared governance baseline integrated; operational validation in progress; ecosystem adoption remains planned.

This roadmap belongs to Repo-Governance. It tracks only the evolution of this repository and does not represent or prioritize work in other projects.

## Phase 1 — Establish the shared process

- [x] Create the repository and protect the default branch.
- [x] Draft the governance scope, principles, and adoption model.
- [x] Draft the shared roadmap-maintenance procedure.
- [x] Review and integrate the initial governance proposal.
- [x] Record the accepted baseline commit and adoption instructions.

## Phase 2 — Make the process operational

- [ ] Define lightweight validation for governance documentation (proposed in [PR #4](https://github.com/marcosbrandi/Repo-Governance/pull/4)).
- [x] Add an explicit governance decision record for the accepted baseline.
- [ ] Establish a practical process for publishing and communicating version changes.

## Phase 3 — Support ecosystem adoption

- [ ] Inventory active repositories and their current roadmap artifacts.
- [ ] Prepare project-specific adoption PRs without changing project priorities or roadmaps.
- [ ] Record each project's adopted governance commit and local artifact mapping.
- [ ] Identify and resolve only demonstrated cross-project process gaps.

## Evidence and status

- Initial proposal PR #2: merged.
- Normative baseline commit: `63225a874e717edd135d0cddae321b19d49a1ed0`.
- Documentation synchronization PR #3: merged; merge commit `650988558c87a43e271421e98f8c1507ee692f15`.
- Documentation validation PR #4: open; branch `governance/docs-validation-2026-12-23`.
- Exact current PR #4 head SHA and its workflow result are tracked in [governance issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1) and must be refreshed whenever the branch changes.
- PR #4 automated workflow: no workflow runs or commit status checks were returned at the time of the last check.
- Local validation: Python syntax compilation passed; workflow and validator behavior manually reviewed.
- Earlier baseline validation: reviewed all 13 initial files, scope boundaries, status semantics, adoption/version pinning, relative links, evidence requirements, and branch ruleset.

The normative baseline remains the integrated commit above. PR #4 is proposed and is not yet part of the normative baseline. Adopting projects must reference the exact integrated governance commit through their own project-level change.

## Next action

Review and integrate the lightweight documentation validation, confirm its first exact-SHA workflow result, then continue version-publication practices. Prepare project-owned adoption changes only after operational readiness; do not change project roadmaps, priorities, or tracking issues centrally.
