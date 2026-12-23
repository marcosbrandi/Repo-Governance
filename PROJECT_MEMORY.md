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

## Adoption model

Projects adopt a merged governance rule by referencing an exact commit or version in their own repository. Project-specific documents may explain local application but must not silently redefine or contradict the shared normative process. Changes to the shared process do not automatically change a project's adopted baseline; adoption is recorded through a project-level change.

Initial normative baseline:
- Repository: `marcosbrandi/Repo-Governance`
- PR: [#2](https://github.com/marcosbrandi/Repo-Governance/pull/2)
- Squash merge commit: `63225a874e717edd135d0cddae321b19d49a1ed0`
- Integrated: 2026-12-23

## Current state

- Repository created with public visibility and `master` as the default branch.
- Initial shared process is integrated and normative at the exact commit above.
- No project adoption has been recorded yet.
- Next repository-level work: lightweight documentation validation and practical version publication.

## Durable decisions

- Shared governance is process-only and does not centralize project management.
- Project autonomy is preserved.
- Roadmap maintenance, README synchronization, and tracking-issue updates are defined once here and reused by adopting projects.
- Forge remains outside scope unless explicitly reinstated.

## Update rule

Update this file when durable governance scope, ownership, adoption, or project-level decisions change. Do not turn it into a duplicate of the detailed governance documents.
