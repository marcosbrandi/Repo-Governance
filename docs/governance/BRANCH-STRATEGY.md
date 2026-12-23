# Branch Strategy

## Purpose

Provide a minimal shared baseline for safe, traceable changes. Project-specific branch models remain owned by each project.

## Minimum expectations

- Keep the default branch protected against deletion and force-push.
- Submit changes through pull requests rather than committing directly to the default branch.
- Use a focused branch for each coherent change.
- Keep pull requests scoped and explain their target branch.
- Preserve exact commit SHAs used for validation and status reporting.
- Manage working-branch deletion according to the shared [Branch Lifecycle](BRANCH-LIFECYCLE.md) process.
- Delete obsolete working branches only after the applicable lifecycle conditions are satisfied and deletion is authorized by the repository owner or adopted automation.

## Project-specific models

Projects may have multiple long-lived branches or integration branches. The shared baseline does not prescribe branch names, release branching, deployment branching, or which branch owns product implementation. Each project documents its own branch ownership and merge targets.

## Historical branches

A branch is historical only when its work has been integrated or explicitly superseded. Verify its commits and references before deletion. Do not delete branches solely because they are old or because a similarly named pull request exists. The exact eligibility checks, authorization, evidence, and cleanup sequence are defined in [Branch Lifecycle](BRANCH-LIFECYCLE.md).

## Governance repository

This repository uses `master` as its default branch. Its own changes are proposed on short-lived branches and integrated through pull requests.
