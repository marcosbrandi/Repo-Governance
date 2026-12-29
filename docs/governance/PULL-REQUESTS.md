# Pull Request Process

## Purpose

Make changes reviewable, traceable, and safe to integrate while keeping review requirements realistic for each repository.

## Pull request expectations

Each pull request should state:
- The problem or need being addressed.
- The intended change and its boundaries.
- Why the rule or artifact belongs in shared governance, when applicable.
- Projects or documents affected and any adoption implications.
- Validation performed, including exact commit SHA where relevant.
- Known gaps, risks, and follow-up work.

Before proposing a new or revised shared rule, verify that the concern is not already covered by an existing normative process or accepted decision. Follow [Normative Process Verification](PROCESS-VERIFICATION.md) and identify any existing rule that is being extended, clarified, or superseded.

## Validation

Run the checks available in the repository and report their actual result. A check is valid evidence only for the commit SHA it tested. If a workflow is unavailable or not applicable, record that fact rather than implying success.

## Integration

A pull request is proposed work until merged into the target branch. A passing CI run does not itself constitute integration or approval. Follow the target repository's configured branch rules and merge permissions.

## Review proportionality

Projects may use different review capabilities and approval requirements. The shared minimum is traceability, a focused change, validation transparency, and compliance with repository protection. This document does not require a paid review feature or a fixed number of human approvals.

## After integration

Record the merge commit or resulting target-branch SHA where roadmap or decision evidence requires it. A merged pull request remains in the **Integrated, pending validation** state until the required post-merge validation succeeds on that exact SHA. Only then may its source branch become eligible for cleanup under the [Branch Lifecycle](BRANCH-LIFECYCLE.md) process.

Delete the working branch only after all lifecycle eligibility checks pass and the repository's authorization requirements are met. In particular, preserve branches referenced by any open PR as a head or base; automatic cleanup must fail closed if it cannot inspect all open PRs. Automatic cleanup must be tied to a successful post-merge `push` validation event, not a schedule or historical sweep. Manual cleanup must default to dry-run and require explicit authorization for live deletion. Closing a pull request without merging follows a separate abandoned-branch assessment; it must not enter the automatic post-merge cleanup path.
