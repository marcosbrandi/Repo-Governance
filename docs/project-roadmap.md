# Project Roadmap

**Status:** Initial shared governance baseline integrated; lightweight documentation validation integrated and passing; version publication policy in progress; ecosystem adoption remains planned.

This roadmap belongs to Repo-Governance. It tracks only the evolution of this repository and does not represent or prioritize work in other projects.

## Phase 1 — Establish the shared process

- [x] Create the repository and protect the default branch.
- [x] Draft the governance scope, principles, and adoption model.
- [x] Draft the shared roadmap-maintenance procedure.
- [x] Review and integrate the initial governance proposal.
- [x] Record the accepted baseline commit and adoption instructions.

## Phase 2 — Make the process operational

- [x] Define lightweight validation for governance documentation.
- [x] Add an explicit governance decision record for the accepted baseline.
- [ ] Establish a practical process for publishing and communicating version changes (proposed in the versioning-policy PR).

## Phase 3 — Support ecosystem adoption

- [ ] Inventory active repositories and their current roadmap artifacts.
- [ ] Prepare project-specific adoption PRs without changing project priorities or roadmaps.
- [ ] Record each project's adopted governance commit and local artifact mapping.
- [ ] Identify and resolve only demonstrated cross-project process gaps.

## Evidence and status

- Initial proposal PR #2: merged; normative baseline commit `63225a874e717edd135d0cddae321b19d49a1ed0`.
- Documentation synchronization PR #3: merged; merge commit `650988558c87a43e271421e98f8c1507ee692f15`.
- Documentation validation PR #4: merged; merge commit `3282dbb20021b1261fd39c8f25d42905c0ff0477`.
- Exact-SHA automated validation: [GitHub Actions run #4](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51212746631) completed successfully on merge commit `3282dbb20021b1261fd39c8f25d42905c0ff0477`.
- README/roadmap synchronization PR #5: merged; merge commit `49bd24c9365788ad782c45de3edd9bd51b6e325d`.
- GitHub Actions run #5: [success on PR head SHA](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51212851382).
- Versioning policy and adoption-reference changes: proposed in the dedicated versioning-policy PR; exact head SHA and validation result are tracked in [governance issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1).

The initial shared process remains normative at its original baseline commit. The local Markdown-link validation is integrated in `master`; it checks repository-local Markdown paths only and does not validate external destinations, heading anchors, style, spelling, or semantic correctness.

## Next action

Integrate the versioning and publication policy, then publish a formal release tag only after verifying the target commit. Prepare project-owned adoption changes only after operational readiness; do not change project roadmaps, priorities, or tracking issues centrally.
