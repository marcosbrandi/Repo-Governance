# Project Roadmap

**Status:** v1.0.0 published; initial adoption validated in five active projects. Additional shared processes and local cleanup automation are integrated in master.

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
- [x] Publish the first immutable governance tag and GitHub Release after verifying the target commit.

## Phase 3 — Support ecosystem adoption

- [x] Inventory active repositories and their current roadmap artifacts.
- [x] Prepare project-specific adoption PRs without changing project priorities or roadmaps.
- [x] Record each project's adopted governance commit and local artifact mapping.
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
- [v1.0.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.0.0) was published against exact normative SHA `e12aed26b352e46977479e3fa96b1832076bc7b1`. Later changes do not automatically update adopters.

The initial roadmap-maintenance process remains traceable to its original baseline. The current integrated governance revision adds the mandatory exact-SHA adoption rule and the optional immutable-tag publication scheme. Project adoption remains explicit and project-owned.

## Subsequent governance work

- PR #8: branch lifecycle and validated cleanup; merge SHA `37ff251361133bcb3343503d58dbd6e3fcb31a02`; [post-merge validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51224024283) succeeded.
- PR #9: normative process verification; merge SHA `1d903d66de7b92a14f5279e35cb306dbca934f38`; [post-merge validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51224849458) succeeded.
- PR #10: local validated branch cleanup automation; merge SHA `c06b1c74f6f813af1d25844718a17ad720119221`; [post-merge validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51225428854) succeeded.
- [Scheduled cleanup](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51342652331) succeeded; the previously pending PR #9 source branch is absent.

## Adoption evidence

The five projects adopted the v1.0.0 SHA through individual PRs. Their adoption and validation evidence is tracked in [issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1). Later shared processes require separate project-owned adoption decisions; no automatic upgrade is implied.

## Next action

Evaluate demonstrated cross-project process gaps against the normative process verification procedure. Keep project roadmaps, priorities and implementation decisions with each project.
