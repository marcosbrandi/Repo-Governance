# Project Memory

## Mission

Maintain a small, versioned set of shared governance processes that can be adopted consistently by active RockPedia ecosystem repositories without centralizing project management or technical direction.

## Scope boundaries

- In scope: reusable process definitions, adoption guidance, governance decisions, and maintenance of this shared repository.
- Out of scope: project backlogs, project-specific roadmaps and metrics, product scope, architecture, technology choices, coding standards, and delivery authority.
- Forge is excluded from the current initiative.

## Ownership model

Each project remains authoritative for its own scope, backlog, priorities, roadmap, tracking issue, metrics, delivery evidence, and acceptance decisions. This repository owns only the common process definition and its version history.

## Initial governance initiative

The first process being defined is roadmap maintenance after completed work. The proposed common procedure requires:
- Updating the project's detailed roadmap after a meaningful activity is completed.
- Synchronizing a concise progress summary in the project's README.
- Updating the project's own tracking issue.
- Recording branch, exact commit SHA, PR/merge evidence, CI result for the exact SHA, validation level, and remaining work.
- Distinguishing proposed, in-progress, integrated, and validated work.
- Preserving decision and progress history without implying that open or draft PRs are integrated.
- Applying the same process to this governance repository.

## Adoption model

Projects adopt a merged governance rule by referencing an exact commit or version in their own repository. Project-specific documents may explain local application but must not silently redefine or contradict the shared normative process. Changes to the shared process do not automatically change a project's adopted baseline; adoption is recorded through a project-level change.

## Current state

- Repository created with public visibility and `master` as the default branch.
- Initial proposal branch: `governance/initial-roadmap-process`.
- Initial proposal is not normative until merged.
- No project adoption has been recorded yet.

## Durable decisions

- Shared governance is process-only and does not centralize project management.
- Project autonomy is preserved.
- Roadmap maintenance, README synchronization, and tracking-issue updates are to be defined once here and reused by adopting projects.
- Forge remains outside scope unless explicitly reinstated.

## Update rule

Update this file when durable governance scope, ownership, adoption, or project-level decisions change. Do not turn it into a duplicate of the detailed governance documents.
