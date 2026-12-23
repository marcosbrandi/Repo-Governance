# Project Memory

## Mission

Maintain a small, versioned set of shared governance processes that can be adopted consistently by active Rockpedia ecosystem repositories without centralizing project management or technical direction.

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
- Governance versioning policy and Decision 0002 PR #6: initial normative revision `e12aed26b352e46977479e3fa96b1832076bc7b1`.
- Shared project documentation standard PR #19: merge commit `74a85896a914acd49432f5b464713025f9e139f5`; accepted as Decision 0005 and published in v1.3.0.
- Repo-Governance documentation alignment PR #20: merge commit `6658389af2e8bab1068c8750d64e3de2bc73277e`; exact-SHA post-merge documentation validation succeeded (run #51407120122).

## Current state

- Repository uses `master` as its default branch.
- Shared roadmap maintenance, documentation validation, exact-SHA versioning, normative-process verification, roadmap-to-codebase reconciliation, validated branch lifecycle, and the shared project documentation standard are integrated.
- Latest published normative baseline: v1.3.0, exact SHA `6658389af2e8bab1068c8750d64e3de2bc73277e`.
- All five active adopter projects explicitly adopted v1.3.0 through project-owned PRs; post-merge validation and cleanup workflows succeeded, and all five adoption branches are absent.
- No active cross-project governance change is currently justified; future additions require evidence of a recurring, genuinely shareable need.

## Durable decisions

- Shared governance is process-only and does not centralize project management.
- Project autonomy is preserved.
- Roadmap maintenance, README synchronization, and tracking-issue updates are defined once here and reused by adopting projects.
- Adoption requires an exact commit SHA; tags are supplementary aliases.
- Forge remains outside scope unless explicitly reinstated.

## Update rule

Update this file when durable governance scope, ownership, adoption, or project-level decisions change. Do not turn it into a duplicate of the detailed governance documents.
