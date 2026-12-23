# Governance Versioning and Publication

## Purpose

Give adopting repositories a stable, auditable way to identify shared governance baselines and understand changes between published versions.

## Authoritative identity

- The exact merged Git commit SHA is the authoritative identity of an adopted baseline.
- A release tag such as `v1.2.3` is a human-readable alias, not a substitute for the commit SHA.
- Adoption records must always include the full commit SHA. Include the release tag as an additional reference when one exists.
- Never adopt from an open pull request, a branch name, or a floating reference such as `latest`.
- A tag must never be moved or reused. A correction requires a new version and a new tag.

## Version scheme

Use Semantic Versioning for published normative baselines: `vMAJOR.MINOR.PATCH`.

- **MAJOR:** changes the meaning of existing requirements, removes or replaces a required practice, or changes governance scope/ownership boundaries in a way that may require migration.
- **MINOR:** adds a new shared process or a compatible requirement without invalidating existing adoption mappings.
- **PATCH:** corrects wording, links, or examples, or clarifies an existing requirement without changing its meaning or adding obligations.

When a change could reasonably be interpreted as breaking, prefer the higher version and explain the impact in the release notes.

## Publication sequence

1. Propose the governance change through a focused pull request.
2. State the intended version increment and compatibility/adoption impact in the PR description.
3. Validate the exact PR head SHA and merge the PR through the repository's normal protected-branch process.
4. After merge, identify the exact merge commit on `master`.
5. Create an immutable annotated Git tag using the `vMAJOR.MINOR.PATCH` format on that exact commit.
6. Publish a GitHub Release for the tag with a concise summary, affected documents, compatibility notes, and any migration/adoption action.
7. Update the governance README/version index and tracking issue with the tag, exact commit SHA, release URL, and validation evidence.

Do not announce a version as published until the tag and release have been verified. If tag/release publication is unavailable, communicate the exact commit SHA and explicitly state that no release tag has been published.

## Automated publication

The repository provides a controlled GitHub Actions workflow for creating annotated tags and GitHub Releases. See [Automated Governance Release Publication](RELEASE-PUBLICATION-AUTOMATION.md) for its validation, authorization, execution, and recovery rules.

The workflow can be started by an exact command comment on the dedicated [release-control issue](https://github.com/marcosbrandi/Repo-Governance/issues/15), or through the GitHub Actions manual-dispatch interface. Both paths are restricted to the repository owner account. The workflow validates the requested version and exact commit, requires the commit to be reachable from `master`, prevents tag reuse or movement, and verifies the resulting Release. A command comment is only a request; publication is complete only after successful workflow execution and independent verification of the tag, peeled commit SHA, and Release.


## Adoption and upgrades

- New adopters record the exact commit SHA and, when available, its release tag.
- Existing adopters remain pinned to their recorded SHA until they choose to upgrade.
- A new release does not automatically change any project's adopted baseline.
- Each upgrade is a project-owned PR that records the previous and new SHA/tag, reviews compatibility notes, maps local changes, and validates the resulting project documentation.
- Projects may defer or reject an upgrade while documenting the reason and any relevant risk.

## Published baseline

- Initial roadmap-maintenance process: `63225a874e717edd135d0cddae321b19d49a1ed0`.
- Initial published release: [`v1.0.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.0.0), commit `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- Latest published release: [`v1.1.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.1.0), exact commit `3dcc570dfa5246ad89012a9c9aef9328044b0fbe`.
- The annotated `v1.1.0` tag and GitHub Release were verified on 2026-12-23 against the exact commit above. All five active projects have adopted this SHA through individual PRs; see [tracking issue #1](https://github.com/marcosbrandi/Repo-Governance/issues/1).

## Proposed next baseline

The open proposal to require [roadmap-to-codebase reconciliation](ROADMAP-CODEBASE-RECONCILIATION.md) adds a compatible obligation to the existing roadmap-maintenance process. Its intended publication increment is **MINOR (`v1.2.0`)** because it adds a reusable verification requirement without invalidating existing adoption mappings. It is not normative or published until the proposal is merged, validated, tagged and released. Each project must then decide on adoption through its own PR.

## Integrated changes after v1.0.0

The following changes are integrated in `master` but are not part of the `v1.0.0` baseline:

- PR #8 added the shared [Branch Lifecycle](BRANCH-LIFECYCLE.md) process; merge commit `37ff251361133bcb3343503d58dbd6e3fcb31a02`.
- PR #9 added the shared [Normative Process Verification](PROCESS-VERIFICATION.md) process and Decision 0003; merge commit `1d903d66de7b92a14f5279e35cb306dbca934f38`.
- PR #10 added this repository's local validated branch-cleanup automation; merge commit `c06b1c74f6f813af1d25844718a17ad720119221`.
- PR #11 synchronized the README and roadmap with the release, adoption, and subsequent governance work; merge commit `a12d64ae8c4da6398c62dc48151957c3404f9a9f`.

The `v1.1.0` release includes the compatible shared processes introduced by PRs #8 and #9. The local cleanup automation from PR #10 and README/roadmap synchronization from PR #11 are repository-level implementation/documentation changes, not additional shared normative processes. PR #12 reconciled the version baseline and process audit before publication. All five projects have explicitly upgraded to `v1.1.0`; subsequent releases will still require separate project-owned adoption PRs.

## Scope boundary

This process governs publication of shared governance documents only. It does not prescribe project software release schemes, product versioning, deployment tags, or project release calendars.
