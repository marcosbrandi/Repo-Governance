# Repo-Governance Local Branch Cleanup

This document records how this repository implements the shared [Branch Lifecycle](BRANCH-LIFECYCLE.md) process. It is a repository-specific configuration record, not a replacement for the shared normative requirements.

## Workflow

- **Workflow:** `.github/workflows/cleanup-merged-branches.yml`
- **Name:** `Cleanup merged source branches`
- **Required validation workflow:** `Documentation validation` at `.github/workflows/docs-validation.yml`
- **Automatic triggers:** `workflow_run`, immediately after the required validation workflow completes, plus an hourly scheduled backfill for recent successful validation runs.
- **Automatic eligibility:** successful validation, triggered by a `push` to the `master` default branch, with the run's repository and exact commit SHA verified.
- **Controlled manual trigger:** `workflow_dispatch` with a `validation_run_id`; the workflow retrieves that run from GitHub and applies the same evidence checks. Manual dispatch does not bypass validation or PR verification.
- **Backfill scope:** the scheduled run inspects up to the 100 most recent successful `push` runs of the required validation workflow on `master`, so eligible branches merged before this automation was installed can still be cleaned.
- **Evidence location:** GitHub Actions run logs for the cleanup workflow, linked to the validation run, merged pull request, merge SHA, and source branch.

## Permissions

The workflow declares only these repository token permissions:

- `actions: read` — inspect a supplied validation run and its workflow.
- `pull-requests: read` — resolve the pull request associated with the exact validated commit.
- `contents: write` — delete the verified source branch ref.

No force-push or target-branch write operation is used.

## Retained branches and additional guards

The workflow always excludes the repository default branch and the following configured names/patterns:

- `master`, `main`, `develop`, `development`, `production`, `staging`
- `release/*`, `support/*`, `maintenance/*`

It also skips deletion if GitHub reports the source branch as protected, if the source branch belongs to another repository, if the PR is not merged into the default branch, if the exact merge SHA does not match the validation SHA, or if the source branch tip has moved since the PR head recorded at merge.

If the workflow cannot establish every required condition, it leaves the branch intact and records the reason in the run log.

## Existing branches when automation is enabled

The `workflow_run` trigger applies to validation runs completed after this workflow is present on the default branch. It does not retroactively replay earlier workflow completions. For an earlier merge, an authorized maintainer may manually dispatch the cleanup workflow with the ID of its already-successful post-merge validation run. The same checks remain mandatory.

## Maintenance

When the required validation workflow, default branch, retained-branch policy, or permissions change, update this record and the workflow together through a pull request. Keep the shared safety conditions in [Branch Lifecycle](BRANCH-LIFECYCLE.md); do not weaken them in local configuration.
