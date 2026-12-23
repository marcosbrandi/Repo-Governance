# Project Roadmap

**Status:** Shared roadmap-maintenance process, documentation validation, and versioning policy integrated; first formal tag/release and ecosystem adoption remain planned.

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
- [x] Establish a practical process for publishing and communicating version changes.
- [ ] Publish the first immutable governance tag and GitHub Release after verifying the target commit.

## Phase 3 — Support ecosystem adoption

- [ ] Inventory active repositories and their current roadmap artifacts.
- [ ] Prepare project-specific adoption PRs without changing project priorities or roadmaps.
- [ ] Record each project's adopted governance commit and local artifact mapping.
- [ ] Identify and resolve only demonstrated cross-project process gaps.

## Evidence and status

- Initial proposal PR #2: merged; initial roadmap-maintenance baseline commit `63225a874e717edd135d0cddae321b19d49a1ed0`.
- Documentation synchronization PR #3: merged; merge commit `650988558c87a43e271421e98f8c1507ee692f15`.
- Documentation validation PR #4: merged; merge commit `3282dbb20021b1261fd39c8f25d42905c0ff0477`.
- Exact-SHA automated validation: [GitHub Actions run #4](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51212746631) completed successfully on merge commit `3282dbb20021b1261fd39c8f25d42905c0ff0477`.
- README/roadmap synchronization PR #5: merged; merge commit `49bd24c9365788ad782c45de3edd9bd51b6e325d`.
- GitHub Actions run #5: [success on PR head SHA](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51212851382).
- Governance versioning policy and Decision 0002 PR #6: merged; current governance revision `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- Exact-SHA automated validation: [GitHub Actions run #8](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51213195018) completed successfully on merge commit `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- No release tag or GitHub Release has been published yet; the exact commit SHA remains authoritative.

The initial roadmap-maintenance process remains traceable to its original baseline. The current integrated governance revision adds the mandatory exact-SHA adoption rule and the optional immutable-tag publication scheme. Project adoption remains explicit and project-owned.

## Next action

Publish the first immutable governance tag and GitHub Release against the verified current revision, then begin a project-by-project inventory and adoption sequence. Do not change project roadmaps, priorities, or tracking issues centrally.
