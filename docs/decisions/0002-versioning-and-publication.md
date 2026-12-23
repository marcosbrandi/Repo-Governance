# Decision 0002 — Governance Versioning and Publication

- **Date:** 2026-12-23
- **Status:** Accepted and integrated
- **Decision owner:** Repo-Governance repository owner
- **Origin:** [Governance versioning proposal PR #6](https://github.com/marcosbrandi/Repo-Governance/pull/6)
- **Integrated commit:** `e12aed26b352e46977479e3fa96b1832076bc7b1`

## Context

Adopting repositories need a stable identifier for the exact shared governance rules they have chosen. A branch or floating reference can move, and a release label alone may be ambiguous if it is changed or not tied to an exact commit.

## Decision

Use the exact merged Git commit SHA as the authoritative identity of every adopted governance baseline. Publish immutable Semantic Versioning tags as human-readable aliases when a release is intentionally published. Require every adoption record to include the full SHA and optionally the corresponding tag.

Use:
- MAJOR for incompatible changes to existing requirements or governance boundaries.
- MINOR for additive shared practices and compatible requirement extensions.
- PATCH for editorial corrections and clarifications that do not change obligations.

A release is not considered published until its immutable tag and GitHub Release are verified. If release publication is unavailable, communicate the exact commit SHA and state that no tag exists.

## Rationale

The commit SHA is immutable and directly identifies the content. A semantic version makes the change easier to communicate, while requiring both identifiers avoids ambiguity and prevents accidental upgrades.

## Consequences

- Projects remain pinned to their adopted SHA until they explicitly upgrade.
- New shared releases do not automatically enroll or update projects.
- Each upgrade is a project-owned PR with compatibility review and validation.
- Governance release notes explain affected documents, compatibility, and required adoption actions.
- Project software versioning and release calendars remain outside this repository's scope.

## Review conditions

Revisit this decision if actual adoption demonstrates that the version scheme is ambiguous, the compatibility categories cause recurring confusion, or the ownership model changes.
