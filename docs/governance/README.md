# Governance Documentation

This directory contains the shared normative process definitions maintained by this repository, plus clearly identified local implementation records where useful.

## Documents

- [Principles](PRINCIPLES.md): scope, ownership, and boundaries.
- [Normative process verification](PROCESS-VERIFICATION.md): verify existing shared and project-specific rules before claiming absence, proposing overlap, or taking governed action; includes evidence requirements for GitHub workflow triggers and integration identity.
- [Roadmap maintenance](ROADMAP-MAINTENANCE.md): the common procedure for maintaining project roadmaps, README summaries, and tracking issues.
- [Roadmap-to-codebase reconciliation](ROADMAP-CODEBASE-RECONCILIATION.md): required evidence-based verification of roadmap claims against the authoritative source code, tests, configuration and workflows.
- [Shared project documentation standard](PROJECT-DOCUMENTATION-STANDARD.md): common README, roadmap, project history, decision index and progress-calculation structure.
- [Documentation synchronization](DOCUMENTATION-SYNC.md): consistency requirements across project documentation.
- [Documentation validation](DOCUMENTATION-VALIDATION.md): automated local Markdown-link checks and their limits.
- [Versioning and publication](VERSIONING.md): immutable version aliases, exact-SHA adoption, and upgrade communication.
- [Branch strategy](BRANCH-STRATEGY.md): safe branch and integration practices.
- [Branch lifecycle](BRANCH-LIFECYCLE.md): merge, exact-SHA validation, cleanup eligibility, authorization, and evidence.
- [Pull requests](PULL-REQUESTS.md): proposal, validation, and integration expectations.

## Proposed engineering guidance

- [Avoiding N+1 I/O](../engineering/RECOMMENDED-NPLUS1-AVOIDANCE.md): proposed, optional engineering recommendation; see [Decision 0008](../decisions/0008-recommended-engineering-guidance.md). It is not part of the v1.5.0 baseline.

## Local implementation records

- [Repo-Governance branch cleanup configuration](LOCAL-BRANCH-CLEANUP.md): workflow triggers, validation source, permissions, retained branches, safety guards, and evidence location.

## Normative status

Documents on the default branch are the current shared baseline. Content in unmerged pull requests is proposed and must be labelled accordingly. Adopting projects should pin their adoption to an exact commit SHA; a published release tag may be recorded as an additional alias.
