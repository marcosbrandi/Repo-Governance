# Branch Lifecycle

## Purpose

Define the single shared lifecycle for working branches, from pull-request integration or explicit abandoned-branch review through evidence verification and automated deletion. Repository-specific wrappers may select events and configuration, but the deletion engine and safety rules are maintained centrally in Repo-Governance.

## Lifecycle states

A working branch moves through distinct states:

1. **Active** — work is in progress or its pull request is open.
2. **Integrated, pending validation** — the pull request has been merged, but required post-merge validation has not yet succeeded.
3. **Validated** — the required validation has completed successfully against the exact resulting target-branch commit.
4. **Eligible for cleanup** — the branch is validated, is not protected or otherwise retained, is not referenced by another open pull request, and its relationship to the merged pull request or approved abandoned-branch record is verified.
5. **Deleted** — the source branch has been removed and the cleanup result is recorded.

A merge alone does not make a branch eligible for deletion. A successful check on the pull-request head alone is not a substitute for post-merge validation.

## One shared workflow engine

The normative implementation is `.github/workflows/reusable-branch-cleanup.yml`. Each adopting repository keeps a small local caller workflow to declare its validation workflow, default branch, schedule, and repository-specific retained branches. The caller must not duplicate branch-deletion logic.

Consumers must reference an immutable Repo-Governance release tag or full commit SHA, not a floating branch name. Repo-Governance may call its local reusable workflow by relative path while validating a proposed change.

The engine supports three modes:

- `merged` — clean a branch only when a successful post-merge validation proves the exact merge SHA of exactly one merged same-repository PR.
- `abandoned` — consider only candidates in a finite, version-controlled owner-approved allowlist with exact branch/SHA and replacement-validation evidence.
- `both` — evaluate both independently using the same branch-reference, protection, and unchanged-tip checks.

## Merged branch eligibility

Automated deletion of a merged working branch is permitted only when all of the following are true:

- The associated pull request is confirmed as merged, not merely closed.
- The target-branch commit produced by the merge is identified by its full commit SHA.
- The repository's designated post-merge validation workflow completed successfully for that exact SHA.
- The validation run belongs to the same repository and expected active validation workflow, targets the default branch, and was triggered by `push`.
- The source branch is positively identified as the merged pull request's head branch in the same repository.
- The source branch is not the default branch, protected, long-lived, or explicitly configured to be retained.
- The source branch still exists and its current tip matches the pull request's recorded head SHA.
- No currently open pull request references the source branch as a head in this repository or as a base. The complete open-PR set must be retrieved before deletion; lookup failures must fail closed.
- The cleanup operation targets only that verified source branch; it must not delete or rewrite the target branch.

If any condition cannot be established, leave the branch intact and report the reason.

## Triggers and bounded historical backfill

The local caller may invoke the shared engine in these ways:

1. **Post-merge event:** `workflow_run` after the designated validation workflow completes. Proceed only for a successful validation run originating from a `push` to the default branch. Process only that run.
2. **Scheduled historical backfill:** a scheduled caller may ask the engine to enumerate successful `push` validation runs for the configured workflow and default branch. Backfill is bounded by both a maximum number of runs per invocation and a maximum lookback window. The shared defaults are 25 runs and 30 days; callers may lower these limits but must not raise them above 100 runs or 90 days. Each run is independently revalidated against the exact merge SHA and every current branch-safety condition. Repeated runs are idempotent; already absent branches are reported without further action.
3. **Manual inspection:** require a specific validation run ID and default to `dry_run: true`. A live manual deletion is owner-only and still applies every merged-branch eligibility check. Manual dispatch must never become an unrestricted historical sweep.

A backfill is not permission to delete arbitrary old refs. It only revisits exact successful validation runs within the configured bounded window. Age, branch name, and PR closure alone are never evidence of eligibility.

## Unmerged and abandoned branches

Branches belonging to pull requests closed without merging are outside the merged-branch path. They may be considered only through the versioned allowlist configured for the shared engine.

Each candidate must identify:

- Exact branch name and expected current head SHA.
- Closed source PR number, which must be closed and unmerged and must match the branch and expected head SHA.
- Replacement PR number, which must be merged into the default branch.
- Exact replacement merge SHA.
- Successful post-merge validation run ID whose tested SHA equals that replacement merge SHA.
- A human-readable owner-approved reason.

The engine independently verifies all evidence, open-PR head/base references, protection, retained-branch exclusions, and unchanged branch tip before deletion. The allowlist must remain finite and empty unless a candidate has been explicitly reviewed and approved through a pull request. A schedule may reevaluate only this allowlist; it must never enumerate arbitrary abandoned branches. Manual live execution is owner-only.

## Shared safety requirements

- Retrieve the complete set of open pull requests before considering deletion. If retrieval fails or is incomplete, fail closed and delete nothing.
- Protect the default branch, all protected branches, and configured retained branches.
- Preserve branches referenced as either an open PR head or base.
- Verify that the source branch still exists, is unprotected, and has exactly the expected head SHA.
- Use minimal permissions: `actions: read`, `pull-requests: read`, and `contents: write` only where deletion is performed.
- Serialize cleanup runs to avoid concurrent decisions about the same refs.
- Never force-push, rewrite history, or delete a target/default branch.
- Report a branch as deleted only after the delete operation succeeds; otherwise report the precise skip/failure reason.

## Required evidence

For each candidate, retain or make discoverable:

- Repository and source branch name.
- Associated PR number and URL, or abandoned allowlist record.
- Full merge/replacement SHA and validation workflow/run identifier, conclusion, and tested SHA.
- Cleanup workflow/run identifier and outcome.
- Number of open PRs examined and whether the branch was preserved due to a head/base reference.
- Any exclusion or failure reason.

A successful validation run proves validation, not deletion. A branch is reported as **Deleted** only after the deletion operation succeeds or a subsequent lookup confirms that the source ref is absent.

## Adoption

An adopting repository must provide a thin local caller workflow that configures its default branch, validation workflow path/name, retained branches, bounded backfill settings, and abandoned allowlist path. It must reference an immutable Repo-Governance version or commit and grant only the permissions required by the shared engine.

Project documentation records its local configuration and validation evidence. This document and the reusable workflow remain the single normative definition and implementation of branch cleanup.
