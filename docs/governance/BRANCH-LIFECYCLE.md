# Branch Lifecycle

## Purpose

Define the shared lifecycle for working branches, from pull-request integration through validation and eventual deletion. Projects may retain their own branch naming and release models, but should apply these safety conditions when adopting automated cleanup.

## Lifecycle states

A working branch moves through distinct states:

1. **Active** — work is in progress or its pull request is open.
2. **Integrated, pending validation** — the pull request has been merged, but required post-merge validation has not yet succeeded.
3. **Validated** — the required validation has completed successfully against the exact resulting target-branch commit.
4. **Eligible for cleanup** — the branch is validated, is not protected or otherwise retained, and its relationship to the merged pull request is verified.
5. **Deleted** — the source branch has been removed and the cleanup result is recorded.

A merge alone does not make a branch eligible for deletion. A successful check on the pull-request head alone is not a substitute for post-merge validation.

## Eligibility requirements

Automated deletion of a merged working branch is permitted only when all of the following are true:

- The associated pull request is confirmed as merged, not merely closed.
- The target-branch commit produced by the merge is identified by its full commit SHA.
- The repository's required post-merge validation has completed successfully for that exact SHA. If the workflow reports a different SHA, validation is pending, or the result is unavailable, do not delete.
- The source branch is positively identified as the pull request's head branch and repository.
- The source branch is not the default branch, a protected branch, a long-lived integration/release branch, or another branch explicitly configured to be retained.
- The cleanup workflow is enabled and authorized by the repository owner or maintainers under the repository's local governance.
- The cleanup operation targets only that verified source branch; it must not delete or rewrite the target branch.

If any condition cannot be established, leave the branch intact and report the reason for manual review.

## Automation sequence

The recommended implementation is a cleanup workflow triggered by completion of the required post-merge validation workflow (for example, a GitHub Actions `workflow_run` event):

1. Accept only a completed validation run with a successful conclusion.
2. Resolve the exact validated commit SHA and confirm that it is the current target-branch commit associated with the merged pull request.
3. Resolve the merged pull request and verify its head repository and source branch.
4. Apply the protected/retained-branch exclusions.
5. Delete only the verified source branch.
6. Record enough evidence to trace the decision and result.

Do not trigger destructive cleanup merely on pull-request closure or merge. Do not treat a generic successful workflow run, a PR-head check, or a validation of another SHA as sufficient evidence.

A repository may use another implementation, but it must preserve the same ordering and safety checks. Enabling GitHub's unconditional "automatically delete head branches" setting alone does not satisfy this process when deletion must wait for post-merge validation.

## Unmerged and abandoned branches

Branches belonging to pull requests that were closed without merging are not covered by the automatic post-merge cleanup path. They must be assessed separately. Delete them only after confirming that their work is no longer needed, checking for other references or active work, and obtaining the authorization required by the repository's local policy.

Age or naming alone is never sufficient reason to delete a branch.

## Authorization and protection

Adoption of this process authorizes the configured automation to remove only branches that satisfy the eligibility requirements above. Repository owners remain responsible for enabling the workflow, granting only the permissions it needs, and maintaining the protected/retained branch list.

The default branch and protected branches must remain protected against deletion. Cleanup automation must not use force-push or modify branch history.

For manual cleanup, obtain explicit authorization from the repository owner or an authorized maintainer before deletion. Never infer authorization from a merged pull request alone when the repository has not adopted the cleanup automation.

## Required evidence

For each cleanup attempt, retain or make discoverable:

- Repository and source branch name.
- Associated pull-request number and URL.
- Confirmation that the pull request was merged.
- Target branch and full merge/resulting commit SHA.
- Required post-merge validation workflow/run identifier, conclusion, and tested SHA.
- Cleanup workflow/run identifier and outcome.
- Any exclusion or failure reason when deletion was skipped.

A branch is reported as **Deleted** only after the deletion operation succeeds or a subsequent branch lookup confirms that the source branch is absent. A successful validation run by itself proves validation, not deletion.

## Adoption

An adopting repository must identify its required post-merge validation workflow, protected/retained branches, cleanup trigger, permissions, and evidence location. The project records its local implementation and validation evidence; this shared document remains the single normative definition of the process.
