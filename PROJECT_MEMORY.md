# Project Memory

## Mission

Maintain a small, versioned set of shared governance processes that can be adopted consistently by active RockPedia ecosystem repositories without centralizing project management or technical direction.

## Scope boundaries

- In scope: reusable process definitions, adoption guidance, governance decisions, and maintenance of this shared repository.
- Out of scope: project backlogs, project-specific roadmaps and metrics, product scope, architecture, technology choices, coding standards, and delivery authority.
- Forge is excluded from the current initiative.

## Ownership model

Each project remains authoritative for its own scope, backlog, priorities, roadmap, tracking issue, metrics, delivery evidence, and acceptance decisions. This repository owns only the common process definition and its version history.

## Initial governance baseline

The first normative process covers roadmap maintenance after completed work:
- Update the project's detailed roadmap after meaningful work is completed or its status materially changes.
- Synchronize a concise progress summary in the project's README.
- Update the project's own tracking issue.
- Record branch, exact commit SHA, PR/merge evidence, CI result for the exact SHA, validation level/outcome, and remaining work.
- Distinguish proposed, in-progress, integrated, and validated work.
- Preserve decision and progress history without implying that open or draft PRs are integrated.
- Apply the same process to this governance repository.

## Adoption and versioning model

Projects adopt a merged governance rule by recording the full exact commit SHA in their own repository. An immutable Semantic Versioning tag may be recorded as an additional human-readable alias, but never replaces the SHA. Project-specific documents may explain local application but must not silently redefine or contradict the shared normative process. New governance revisions do not automatically change a project's adopted baseline; upgrades are project-owned changes.

## Integrated governance references

- Initial roadmap-maintenance baseline PR #2: [merge commit](https://github.com/marcosbrandi/Repo-Governance/commit/63225a874e717edd135d0cddae321b19d49a1ed0).
- Decision 0001 and documentation synchronization PR #3: merge commit `650988558c87a43e271421e98f8c1507ee692f15`.
- Documentation validation PR #4: merge commit `3282dbb20021b1261fd39c8f25d42905c0ff0477`.
- Governance versioning policy and Decision 0002 PR #6: current integrated governance revision `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- No release tag or GitHub Release has been published yet; exact SHA is authoritative.

## Current state

- Repository created with public visibility and `master` as the default branch.
- Shared roadmap-maintenance process, documentation validation, and governance versioning policy are integrated.
- No project adoption has been recorded yet.
- Next repository-level work: publish the first immutable tag/release when release-management capability is available, then begin controlled project-by-project adoption.

## Durable decisions

- Shared governance is process-only and does not centralize project management.
- Project autonomy is preserved.
- Roadmap maintenance, README synchronization, and tracking-issue updates are defined once here and reused by adopting projects.
- Adoption requires an exact commit SHA; tags are supplementary aliases.
- Forge remains outside scope unless explicitly reinstated.

## Update rule

Update this file when durable governance scope, ownership, adoption, or project-level decisions change. Do not turn it into a duplicate of the detailed governance documents.
