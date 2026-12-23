# Project Roadmap

**Status:** v1.2.0 published on 2026-12-23 and available for explicit adoption by all five active projects, which remain individually pinned to v1.1.0. The normative baseline includes roadmap-to-codebase reconciliation, alongside branch lifecycle, normative process verification, documentation synchronization and versioned release publication. Adoption remains project-owned.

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
- [x] Add controlled GitHub Actions release publication with exact-SHA validation and an owner-restricted issue-comment trigger (PR #16; merge SHA `8267fda3330ac0ca6ffdeaf1cebee45a1f76d676`; workflow run #51396132014 succeeded).

## Phase 3 — Support ecosystem adoption

- [x] Inventory active repositories and their current roadmap artifacts.
- [x] Prepare project-specific adoption PRs without changing project priorities or roadmaps.
- [x] Record each project's adopted governance commit and local artifact mapping.
- [x] Publish the ecosystem adoption-status registry with exact adopted SHAs and project-owned adoption PR links (PR #17; merge SHA `8b5aa755c2e7288018b87f87223c19aa9174a7c5`).
- [x] Identify and address the demonstrated roadmap/codebase synchronization gap through the normative reconciliation process (PR #14; published in v1.2.0 at `bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71`).

## Evidence and status

- Initial proposal PR #2: merged; initial roadmap-maintenance baseline commit `63225a874e717edd135d0cddae321b19d49a1ed0`.
- Documentation synchronization PR #3: merged; merge commit `650988558c87a43e271421e98f8c1507ee692f15`.
- Documentation validation PR #4: merged; merge commit `3282dbb20021b1261fd39c8f25d42905c0ff0477`.
- Exact-SHA automated validation: [GitHub Actions run #4](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51212746631) completed successfully on merge commit `3282dbb20021b1261fd39c8f25d42905c0ff0477`.
- README/roadmap synchronization PR #5: merged; merge commit `49bd24c9365788ad782c45de3edd9bd51b6e325d`.
- GitHub Actions run #5: [success on PR head SHA](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51212851382).
- Governance versioning policy and Decision 0002 PR #6: merged; current initial normative revision `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- Exact-SHA automated validation: [GitHub Actions run #8](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51213195018) completed successfully on merge commit `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- [v1.0.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.0.0) was published against exact normative SHA `e12aed26b352e46977479e3fa96b1832076bc7b1`. Later changes do not automatically update adopters.

The initial roadmap-maintenance process remains traceable to its original baseline. The v1.1.0 release adds compatible shared branch-lifecycle and normative-process-verification requirements. Project adoption remains explicit and project-owned.

## Subsequent governance work

- PR #8: branch lifecycle and validated cleanup; merge SHA `37ff251361133bcb3343503d58dbd6e3fcb31a02`; [post-merge validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51224024283) succeeded.
- PR #9: normative process verification; merge SHA `1d903d66de7b92a14f5279e35cb306dbca934f38`; [post-merge validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51224849458) succeeded.
- PR #10: local validated branch cleanup automation; merge SHA `c06b1c74f6f813af1d25844718a17ad720119221`; [post-merge validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51225428854) succeeded.
- PR #11: README and roadmap synchronization; merge SHA `a12d64ae8c4da6398c62dc48151957c3404f9a9f`; [post-merge documentation validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51355834072) succeeded.
- PR #12: versioning and process audit; merge SHA `3dcc570dfa5246ad89012a9c9aef9328044b0fbe`; PR validation, post-merge documentation validation and branch cleanup succeeded (runs #51357241311, #51358165533 and #51358225606).
- PR #13: README/roadmap reconciliation with the published v1.1.0 baseline; merge SHA `f74d220d76b88e48277b0fc885e8737fadd69531`; [post-merge documentation validation](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51386140006) succeeded.
- [Scheduled cleanup](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51342652331) succeeded; the previously pending PR #9 source branch is absent.

## Adoption evidence

The five projects first adopted the v1.0.0 SHA through individual PRs, then explicitly upgraded to v1.1.0 through separate project-owned PRs. The current adopted SHA, exact merge SHAs, validation, and branch-cleanup evidence is tracked in [issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1). Future releases still require separate project-owned adoption decisions; no automatic upgrade is implied.

## Cross-project process-gap assessment — 2026-12-23

A read-only review examined `.github/workflows/cleanup-merged-branches.yml` and current branch/PR state in Rockpedia, AI-Gateway, Auth-Gateway, MusicHub, and Sentinel.

- All five repositories trigger cleanup only after the configured post-merge validation workflow succeeds on a `push` to `master`.
- All five resolve merged pull requests targeting `master`, verify the source repository, require successful validation for the exact merge SHA, compare the current source-branch tip with the PR head SHA, and exclude `master` and `integration/consolidated`.
- The implementations differ in validation workflow names and in whether they query runs through `gh run list` or the Actions REST API. These are local implementation choices, not conflicting process definitions.
- The current branch/PR snapshot showed no protected source branch among merged PRs targeting `master` in any of the five repositories. AI-Gateway and Auth-Gateway do have additional protected branches, but none was a merged source branch targeting `master` in the inspected snapshot.
- The workflows do not dynamically query the branch `protected` flag before deletion. No current eligible protected source branch was found; a dynamic protection lookup may be considered as local hardening if branch-protection patterns or merge targets change, but this review did not establish an active cross-project violation.

**Assessment:** no additional shared process or cross-project workflow change is justified by this branch-cleanup review. Keep the broader gap-identification item open and revisit it only when recurring project evidence demonstrates a real gap.



## v1.1.0 publication and adoption — 2026-12-23

- Published annotated tag [v1.1.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.1.0) and GitHub Release against exact commit `3dcc570dfa5246ad89012a9c9aef9328044b0fbe`.
- All five active projects adopted that exact SHA through individual PRs: Rockpedia #117, AI-Gateway #106, Auth-Gateway #72, MusicHub #18 and Sentinel #16.
- All five PRs were squash-merged; post-merge validation and eligible source-branch cleanup succeeded. Exact merge SHAs, workflow runs and branch-absence evidence are recorded in [issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1).

## Roadmap-to-codebase reconciliation — v1.2.0 publication record (2026-12-23)

- **Status:** Published and normative in v1.2.0, exact baseline SHA `bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71`. The original proposal was merged by PR #14 and included in the immutable release.
- Require every adopting repository to verify roadmap claims against its authoritative implementation branch/ref and exact SHA, including source, tests, migrations, endpoints, UI, configuration, CI and runtime evidence where applicable.
- Require the README phase/progress summary to be derived from and agree with the detailed roadmap, with documented percentage calculation or no percentage.
- Apply the same reconciliation to Repo-Governance itself, using its normative documents, scripts, workflows, releases and adoption evidence as its codebase.
- After publication, each active project must explicitly adopt the new baseline and reconcile its own README/roadmap through a separate project-owned PR.

## Next action

Complete review and approval of the proposed roadmap-to-codebase reconciliation process. If published as v1.2.0, each active project must decide adoption through its own PR and reconcile its local README, detailed roadmap and implementation evidence. Do not change project priorities or implementation decisions centrally; keep each project's roadmap, estimates, acceptance criteria and delivery history project-owned.


## Release publication automation — 2026-12-23

- **Status:** In progress on `feat/automated-release-publication-2026-12-23`; not normative or available from `master` until merged.
- Add a manually controlled GitHub Actions workflow for annotated SemVer tags and GitHub Releases, with strict version/SHA validation, master ancestry checks, immutable-tag handling, release recovery, and least-privilege token permissions.
- Provide an issue-comment trigger on [release-control issue #15](https://github.com/marcosbrandi/Repo-Governance/issues/15), restricted to the repository owner, so ChatGPT can initiate the workflow through the existing GitHub comment operation even though the connector does not expose workflow dispatch or release creation.
- Keep the normal GitHub Actions manual-dispatch option for direct repository operation.
- The v1.2.0 publication workflow was exercised successfully in run #51396132014 against the approved exact target SHA.


## Current baseline and adoption registry — 2026-12-23

- **Latest published normative baseline:** [v1.2.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.2.0), exact target SHA `bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71`; annotated tag and GitHub Release verified.
- **Automated release publication:** PR #16 merged at `8267fda3330ac0ca6ffdeaf1cebee45a1f76d676`. Pre-merge validation #51395518312, post-merge validation #51396061086, and branch cleanup #51396108451 succeeded. The v1.2.0 publication workflow run #51396132014 succeeded.
- **Adopter baseline:** all five active projects remain on v1.1.0, exact SHA `3dcc570dfa5246ad89012a9c9aef9328044b0fbe`. Their adoption PRs were Rockpedia #117, AI-Gateway #106, Auth-Gateway #72, MusicHub #18, and Sentinel #16.
- **v1.2.0 adoption:** pending explicit project-owned PRs in all five repositories. Publication does not automatically upgrade adopters. No v1.2.0 adoption PRs are recorded as open at this snapshot.
- The [README Ecosystem Adoption Status registry](../README.md#ecosystem-adoption-status) is the operational index for identifying which repositories need an adoption PR after a new governance release. Update it only after merge and successful post-merge validation in the adopter repository.

## Next action

The next ecosystem adoption work is project-owned: each of the five active repositories must independently assess v1.2.0 and decide whether to open an adoption PR. Repo-Governance must not create those project PRs or change project priorities on their behalf. Keep the registry synchronized with verified adoption evidence.
