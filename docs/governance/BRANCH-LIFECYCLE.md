# Branch Lifecycle

## Purpose

Define the shared lifecycle for working branches, from pull-request integration through exact-SHA validation and eventual deletion. Projects may retain their own branch naming and release models, but automated cleanup must preserve the safety conditions in this document.

## Lifecycle states

A working branch moves through distinct states:

1. **Active** — work is in progress or its pull request is open.
2. **Integrated, pending validation** — the pull request has been merged, but required post-merge validation has not yet succeeded.
3. **Validated** — the required validation has completed successfully against the exact resulting target-branch commit.
4. **Eligible for cleanup** — the branch is validated, is not protected or otherwise retained, is not referenced by another open pull request, and its relationship to the merged pull request is verified.
5. **Deleted** — the source branch has been removed and the cleanup result is recorded.

A merge alone does not make a branch eligible for deletion. A successful check on the pull-request head alone is not a substitute for post-merge validation.

## Eligibility requirements

Automated deletion of a merged working branch is permitted only when all of the following are true:

- The associated pull request is confirmed as merged, not merely closed.
- The target-branch commit produced by the merge is identified by its full commit SHA.
- The repository's designated post-merge validation workflow has completed successfully for that exact SHA. A pending, failed, cancelled, skipped, unavailable, or mismatched validation result is not sufficient.
- The validation run belongs to the same repository and is the expected validation workflow on the default branch.
- For automatic cleanup, the validation run was triggered by a `push` to the default branch. A validation run triggered by `workflow_dispatch`, `schedule`, `pull_request`, or another event must not invoke automatic deletion. A manually selected `workflow_dispatch` validation run may be considered only by a separately authorized manual cleanup invocation and only when its full tested SHA is independently verifiable from the run identity.
- The source branch is positively identified as the merged pull request's head branch in the same repository.
- The source branch is not the default branch, a protected branch, a long-lived integration/release branch, or another branch explicitly configured to be retained.
- The source branch still exists and its current tip matches the pull request's recorded head SHA. If the branch has moved, preserve it for review.
- No currently open pull request references the source branch: neither as the head branch in this repository nor as the base branch. The cleanup workflow must retrieve the complete set of open pull requests before deletion; if that query fails or is incomplete, fail closed and delete nothing.
- The cleanup workflow is enabled and authorized by the repository owner or maintainers under the repository's local governance.
- The cleanup operation targets only that verified source branch; it must not delete or rewrite the target branch.

If any condition cannot be established, leave the branch intact and report the reason for review.

## Automation sequence

The recommended implementation is event-driven cleanup triggered by completion of the required post-merge validation workflow (for example, a GitHub Actions `workflow_run` event):

1. Accept only a completed run of the designated validation workflow.
2. For automatic execution, require a successful conclusion and an originating `push` event to the default branch. Do not use pull-request closure, merge events, schedules, or recurring historical backfills as automatic deletion triggers.
3. Resolve the exact validated commit SHA and confirm that it is the merge commit associated with exactly one merged same-repository pull request targeting the default branch.
4. Verify the validation workflow identity, repository, default branch, full SHA, merged PR state, PR head repository, and source branch.
5. Retrieve all open pull requests and preserve the source branch if it is referenced as a head or base. A failure to retrieve the complete list must stop cleanup before any deletion.
6. Apply default-branch, protected-branch, and configured retained-branch exclusions.
7. Confirm the source branch still exists and its tip has not moved since the merged PR's recorded head.
8. Delete only the verified source branch and record the validation and cleanup evidence.

Do not trigger destructive cleanup merely on pull-request closure or merge. Do not treat a generic successful workflow run, a PR-head check, a validation of another SHA, or a validation run from another event as sufficient evidence.

### Manual and historical cleanup

A repository may expose a manual `workflow_dispatch` path to inspect a specific previously successful post-merge validation run. It must:

- Require an explicit validation run identifier.
- Apply the same repository, workflow identity, exact-SHA, merged-PR, open-PR-reference, protection, retained-branch, and unchanged-head checks as automatic cleanup.
- Accept only a successful validation run originating from `push`, or a manually dispatched validation run whose full tested SHA is explicitly and unambiguously encoded in the run identity. Never accept `pull_request`, `schedule`, or an unverified manual run.
- Default to `dry_run: true`, so the first execution reports eligible branches without deleting them.
- Require explicit authorization from the repository owner or an authorized maintainer before a live manual deletion (`dry_run: false`).
- Never turn a manual request into an unrestricted historical sweep or backfill.

A repository may use another implementation, but it must preserve the same ordering and safety checks. Enabling GitHub's unconditional **automatically delete head branches** setting alone does not satisfy this process when deletion must wait for post-merge validation.

## Unmerged and abandoned branches

Branches belonging to pull requests that were closed without merging are not covered by the automatic post-merge cleanup path. They must be assessed separately. Delete them only after confirming that their work is no longer needed, checking for other references or active work, and obtaining the authorization required by the repository's local policy.

A repository may implement a separate reviewed-abandoned cleanup workflow using a versioned, exact-ref allowlist. Authorization must identify only the listed branch names and expected head SHAs (and, where applicable, the closed source PR, replacement PR, exact replacement merge SHA, and successful validation run). Each candidate must be checked independently for open-PR head/base references, branch protection, unchanged current head, and the required replacement/validation evidence. A schedule may re-evaluate only this finite owner-approved allowlist; it must not enumerate arbitrary historical branches or infer eligibility from age or naming. This separate process does not weaken or replace the merged-branch lifecycle above.

Age or naming alone is never sufficient reason to delete a branch.

## Authorization and protection

Adoption of this process authorizes the configured automation to remove only branches that satisfy the eligibility requirements above. Repository owners remain responsible for enabling the workflow, granting only the permissions it needs, and maintaining the protected/retained branch list.

The default branch and protected branches must remain protected against deletion. Cleanup automation must not use force-push or modify branch history.

For manual live cleanup, obtain explicit authorization from the repository owner or an authorized maintainer before dispatching with deletion enabled. Never infer authorization from a merged pull request alone when the repository has not adopted the cleanup automation.

## Required evidence

For each cleanup attempt, retain or make discoverable:

- Repository and source branch name.
- Associated pull-request number and URL.
- Confirmation that the pull request was merged.
- Target branch and full merge/resulting commit SHA.
- Required post-merge validation workflow/run identifier, conclusion, and tested SHA.
- Cleanup workflow/run identifier and outcome.
- Number of open pull requests examined and whether the source branch was preserved due to a head/base reference.
- Any exclusion or failure reason when deletion was skipped.

A branch is reported as **Deleted** only after the deletion operation succeeds or a subsequent branch lookup confirms that the source branch is absent. A successful validation run by itself proves validation, not deletion.

## Adoption

An adopting repository must identify its required post-merge validation workflow, protected/retained branches, cleanup trigger, permissions, manual dry-run behavior, and evidence location. The project records its local implementation and validation evidence; this shared document remains the single normative definition of the process.
