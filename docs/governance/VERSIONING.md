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

## Adoption and upgrades

- New adopters record the exact commit SHA and, when available, its release tag.
- Existing adopters remain pinned to their recorded SHA until they choose to upgrade.
- A new release does not automatically change any project's adopted baseline.
- Each upgrade is a project-owned PR that records the previous and new SHA/tag, reviews compatibility notes, maps local changes, and validates the resulting project documentation.
- Projects may defer or reject an upgrade while documenting the reason and any relevant risk.

## Current baseline

- Initial roadmap-maintenance process: `63225a874e717edd135d0cddae321b19d49a1ed0`.
- Current integrated governance revision, including this versioning policy: `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- No release tag or GitHub Release has been published yet; the exact commit SHA remains authoritative.

## Scope boundary

This process governs publication of shared governance documents only. It does not prescribe project software release schemes, product versioning, deployment tags, or project release calendars.
