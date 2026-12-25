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
7. Update the governance README, roadmap, project history, adoption registry, and tracking issue with the tag, exact commit SHA, release URL, and validation evidence.

Do not announce a version as published until the tag and release have been verified. If tag/release publication is unavailable, communicate the exact commit SHA and explicitly state that no release tag has been published.

## Automated publication

The repository provides a controlled GitHub Actions workflow for creating annotated tags and GitHub Releases. See [Automated Governance Release Publication](RELEASE-PUBLICATION-AUTOMATION.md) for its validation, authorization, execution, and recovery rules.

The workflow can be started by an exact command comment on the dedicated [release-control issue](https://github.com/marcosbrandi/Repo-Governance/issues/15), or through the GitHub Actions manual-dispatch interface. Both paths are restricted to the repository owner account. The workflow validates the requested version and exact commit, requires the commit to be reachable from `master`, prevents tag reuse or movement, and verifies the resulting Release. A command comment is only a request; publication is complete only after successful workflow execution and verification of the tag, peeled commit SHA, and Release.

## Adoption and upgrades

- New adopters record the exact commit SHA and, when available, its release tag.
- Existing adopters remain pinned to their recorded SHA until they choose to upgrade.
- A new release does not automatically change any project's adopted baseline.
- Each upgrade is a project-owned PR that records the previous and new SHA/tag, reviews compatibility notes, maps local changes, and validates the resulting project documentation.
- Projects may defer or reject an upgrade while documenting the reason and any relevant risk.

## Published baselines

- Initial published release: [`v1.0.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.0.0), commit `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- [`v1.1.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.1.0), exact commit `3dcc570dfa5246ad89012a9c9aef9328044b0fbe`; all five active projects explicitly adopted this SHA before upgrading to v1.3.0.
- [`v1.2.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.2.0), exact commit `bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71`; published and verified, then superseded by v1.3.0.
- [`v1.3.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.3.0), exact commit `6658389af2e8bab1068c8750d64e3de2bc73277e`. Publication workflow run #51426568574 succeeded. All five active adopter projects explicitly adopted this baseline through separate PRs.
- [`v1.4.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.4.0), exact commit `b928c4eeaee2aed1f0d4cf04510d7bfd9f1d945d`. Publication workflow run #51714245117 succeeded and verified the release. It includes Decision 0006.
- Latest published release: [`v1.5.0`](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.5.0), exact commit `40defd73fb4fbb11e5aa0f53969fd5989dab745b`. Controlled publication workflow [run #51716335722](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51716335722) succeeded for the authorized `issue_comment` event; actor and triggering actor were both `marcosbrandi`. The annotated tag resolves to the exact target commit and the GitHub Release is published. This baseline includes accepted Decision 0007. Each active adopter must still decide on and validate its own upgrade.

## Scope boundary

This process governs publication of shared governance documents only. It does not prescribe project software release schemes, product versioning, deployment tags, or project release calendars.
