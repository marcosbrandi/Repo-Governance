# Repo-Governance Local Branch Cleanup

This document records how this repository implements the shared [Branch Lifecycle](BRANCH-LIFECYCLE.md) process. It is a repository-specific configuration record, not a replacement for the shared normative requirements.

## Workflow

- **Workflow:** `.github/workflows/cleanup-merged-branches.yml`
- **Name:** `Cleanup merged source branches`
- **Required validation workflow:** `Documentation validation` at `.github/workflows/docs-validation.yml`
- **Automatic trigger:** `workflow_run` after the required validation workflow completes. The cleanup job proceeds only when that validation succeeded and was triggered by a `push` to `master`.
- **No scheduled sweep or backfill:** the workflow has no `schedule` trigger and does not enumerate historical validation runs. A validation completion is handled as a single event; earlier merges are not replayed automatically.
- **Controlled manual trigger:** `workflow_dispatch` requires a `validation_run_id` and exposes `dry_run`, defaulting to `true`. The workflow retrieves the specified run and applies the same exact-SHA and branch eligibility checks. This implementation accepts only successful `push`-originated validation runs for manual selection because `Documentation validation` has no `workflow_dispatch` trigger. Manual dispatch is restricted to the repository owner; a live deletion requires the owner to explicitly dispatch with `dry_run: false`.
- **Evidence location:** GitHub Actions run logs identify the validation run, exact merge SHA, merged pull request, open-PR references examined, source branch, and deletion/skip outcome.

## Permissions

The workflow declares only these repository token permissions:

- `actions: read` — inspect a supplied validation run and its workflow.
- `pull-requests: read` — resolve the pull request associated with the exact validated commit and inspect all open PR references.
- `contents: write` — delete the verified source branch ref.

No force-push or target-branch write operation is used.

## Eligibility and safety checks

Before deleting a branch, the workflow verifies:

- The repository default branch is `master` and the configured validation workflow resolves to `.github/workflows/docs-validation.yml`.
- The validation run is completed and successful, belongs to this repository and workflow, targets `master`, and was triggered by `push`.
- The validation SHA is a full commit SHA and matches the merge commit SHA of exactly one merged same-repository PR targeting `master`.
- The PR head repository is this repository and the source branch is identified from the merged PR.
- The source branch is not the default branch or a configured retained branch (`main`, `develop`, `development`, `production`, `staging`, `release/*`, `support/*`, `maintenance/*`).
- The complete set of open PRs is retrieved before deletion. A branch referenced as the head of an open PR in this repository or as the base of any open PR is preserved. If the query fails, the step fails before any deletion.
- GitHub reports the source branch as unprotected.
- The source branch still exists and its current tip equals the PR head SHA recorded at merge.

A concurrency group serializes cleanup runs. If any condition cannot be established, the branch is preserved and the reason is logged.

## Historical branches and manual review

There is no automatic scheduled backfill. For a previously merged branch whose exact post-merge validation run is known, an authorized maintainer may dispatch the workflow with that run ID. The default dry-run must be reviewed first. A live manual run requires explicit authorization and still applies every eligibility check; it cannot sweep arbitrary historical runs.

Branches from closed-unmerged PRs and unmatched historical refs are outside this workflow and require a separate, explicitly authorized assessment. They are never deleted based on age or naming alone.

## Maintenance

When the required validation workflow, default branch, retained-branch policy, permissions, manual inputs, or safety checks change, update this record and the workflow together through a pull request. Keep the shared safety conditions in [Branch Lifecycle](BRANCH-LIFECYCLE.md); do not weaken them in local configuration.
