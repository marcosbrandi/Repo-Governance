# Repo-Governance Local Branch Cleanup

This document records how Repo-Governance invokes the shared [Branch Lifecycle](BRANCH-LIFECYCLE.md) process. It is a repository-specific configuration record, not a replacement for the shared normative requirements.

## Workflow architecture

- **Local caller:** `.github/workflows/cleanup-merged-branches.yml`
- **Shared engine:** `.github/workflows/reusable-branch-cleanup.yml`
- **Validation workflow:** `Documentation validation` at `.github/workflows/docs-validation.yml`
- **Default branch:** `master`
- **Abandoned candidate allowlist:** `.github/branch-cleanup/abandoned-branches.json`
- **Consumer pinning:** ecosystem consumers must call the reusable workflow by immutable release tag or full commit SHA. This repository uses a relative path while validating the central implementation.

The local caller contains only event selection and configuration. All eligibility checks, branch-reference protection, and deletion logic live in the reusable engine.

## Triggers and modes

- **Post-merge:** `workflow_run` after Documentation validation completes. Only successful runs originating from `push` are passed to the engine.
- **Historical backfill:** daily schedule, bounded to at most 25 successful validation runs and 30 days per invocation. Each run must independently prove an exact merged PR SHA. No unbounded history scan is permitted.
- **Manual:** `workflow_dispatch` supports `merged`, `abandoned`, and `both`; a validation run ID may be supplied for merged cleanup. `dry_run` defaults to true. Manual live cleanup is restricted to the repository owner.
- **Abandoned branches:** the scheduled `both` mode reevaluates only the finite allowlist. The allowlist is empty by default and requires an explicit reviewed change to add a candidate.

## Permissions

The caller grants only:

- `actions: read` — inspect validation runs and workflow identity.
- `pull-requests: read` — resolve merged PRs and inspect open PR references.
- `contents: write` — delete only a verified source ref.

The reusable engine serializes runs and fails closed if the complete open-PR set cannot be retrieved.

## Safety and eligibility

The shared engine verifies:

- Configured default branch and exact active validation workflow identity.
- Successful completed validation run from `push`, on the default branch, in the same repository, with a full SHA.
- Exactly one merged same-repository PR targeting the default branch whose merge SHA equals the validation SHA.
- Source branch is not default, protected, retained, or referenced as an open PR head/base.
- Source branch exists and its current tip equals the PR's recorded head SHA.
- For abandoned candidates, closed-unmerged source PR evidence, exact branch/head SHA, merged replacement PR, exact replacement merge SHA, and successful validation of that exact replacement SHA.
- Manual live deletion is owner-only; all manual dispatches default to dry-run behavior.

## Backfill policy

The daily schedule inspects no more than 25 successful validation runs within the previous 30 days. The reusable engine enforces hard upper bounds of 100 runs and 90 days. Runs are deduplicated by tested SHA and every candidate is checked against current repository state immediately before deletion. No arbitrary branch enumeration is performed.

## Evidence

GitHub Actions logs record validation run IDs, exact SHAs, merged PR identity, open-PR references examined, candidate branch, and deletion/skip outcome. A branch is reported as deleted only after the deletion operation succeeds.

## Maintenance

Update the caller, allowlist schema, and this record together through a pull request whenever the validation workflow, default branch, retained-branch policy, schedule, permissions, or shared engine contract changes. Do not duplicate or weaken shared safety logic in the caller.
