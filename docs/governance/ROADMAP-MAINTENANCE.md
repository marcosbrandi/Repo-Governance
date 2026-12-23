# Roadmap Maintenance Process

**Status:** Normative. Accepted in [baseline commit `63225a874e717edd135d0cddae321b19d49a1ed0`](https://github.com/marcosbrandi/Repo-Governance/commit/63225a874e717edd135d0cddae321b19d49a1ed0).

## 1. Purpose

Provide one repeatable process for keeping a project's detailed roadmap, README progress summary, and tracking issue synchronized as work is completed. The process is shared; the content, priorities, and measures remain project-owned.

## 2. Project-owned records

Each adopting project maintains the canonical records and responsibilities defined in [Shared Project Documentation Standard](PROJECT-DOCUMENTATION-STANDARD.md): README, detailed roadmap, project history, decision index/records, and a current project-status snapshot when justified. The project also maintains a tracking issue for its execution queue, next actions and blockers.

The standard defines shared document responsibilities and progress arithmetic. Each project owns its document content, phase structure, acceptance criteria, priorities and technical detail. Projects record the canonical locations in their local adoption note.

## 3. When an update is required

Update these records after a meaningful activity is completed or its status materially changes, including implementation, documentation, integration, validation, a scope decision, or a newly discovered blocker.

Do not update progress merely because work was proposed or a pull request was opened. An open or draft pull request is not integrated work.

## 4. Required update sequence

1. **Establish the result.** Identify the exact activity and the evidence that demonstrates what changed.
2. **Classify its status.** Use the project's existing status vocabulary or map it to the minimum distinctions below.
3. **Update the detailed roadmap.** Record the outcome, status, evidence, remaining work, and any changed dependency or priority.
4. **Update the tracking issue.** Refresh the completed item, next actionable work, blockers, and links to the relevant branch, commit, pull request, and validation.
5. **Synchronize the README.** Update the concise phase/progress summary and ensure its roadmap link and status agree with the detailed roadmap.
6. **Reconcile with the codebase.** Verify every implementation claim and completed activity against the authoritative codebase ref using [Roadmap-to-Codebase Reconciliation](ROADMAP-CODEBASE-RECONCILIATION.md). Documentation agreement alone is insufficient.
7. **Validate consistency.** Check that the codebase, detailed roadmap, README summary and tracking issue do not contradict one another and that all referenced evidence is reachable.
8. **Submit through the project's normal change process.** Include the documentation updates with the completed work when practical; otherwise submit a focused documentation follow-up promptly.

## 5. Minimum evidence

For each completed activity, record enough information to reproduce or inspect the result:

- Repository and relevant branch.
- Exact commit SHA containing the change.
- Pull request URL and number, including merge evidence when integrated.
- CI/workflow result associated with the exact commit SHA; identify the workflow and result.
- Validation level and outcome, such as automated tests, build, static checks, manual verification, or deferred validation.
- Remaining work, known limitations, and next action.

If a check was not run, is unavailable, or is pending, say so explicitly. Never infer a passing result from a different commit. If a PR is open, identify it as proposed/in review and do not describe its content as integrated.

## 6. Minimum status distinctions

Projects may retain richer local statuses, but must preserve these meanings:

- **Proposed:** suggested or recorded but not yet accepted into the active execution plan.
- **In progress:** work has started and is not complete.
- **Integrated:** the change has been merged into the project's designated integration branch.
- **Validated:** the integrated result has passed the project's stated validation criteria.

A merged change is not automatically validated. A passing check on an unmerged PR does not make the work integrated. If a project uses additional states such as blocked, deferred, or superseded, define them locally without weakening these distinctions.

## 7. README summary rules

The README is a navigation and orientation summary, not a second detailed roadmap. It should:

- Show current high-level phases or workstreams and their truthful status.
- Include phase and overall progress percentages using the equal-weight Completed (1), Partial (0.5), Pending (0) calculation in [Shared Project Documentation Standard](PROJECT-DOCUMENTATION-STANDARD.md). Omit percentages until criteria and evidence support a reproducible calculation.
- Link to the canonical detailed roadmap.
- Avoid implying that proposed, open, draft, or unvalidated work is complete.
- Be updated in the same change as the roadmap whenever practical.

## 8. Tracking issue rules

The tracking issue belongs to the project. It should remain actionable rather than duplicating the entire roadmap. Keep its next steps, blockers, and references current. Close it only when its defined tracking purpose is complete; do not close it merely because a milestone or PR was merged.

## 9. History and corrections

Preserve meaningful decision and progress history through commits, pull requests, issue history, and decision records. Correct stale summaries rather than silently leaving conflicting status claims. When a prior status was inaccurate, make the correction explicit in the relevant record.

## 10. Definition of done for a roadmap update

A roadmap-maintenance activity is complete when:
- The detailed roadmap reflects the current result and remaining work.
- The tracking issue reflects the current queue and evidence.
- The README summary agrees with the roadmap and links to it.
- Exact-SHA validation evidence and any gaps are recorded.
- The updates have been submitted through the project's normal change process.

## 11. Project-specific application

This process does not prescribe a project's phases, priorities, product scope, technical content, issue number, release strategy or acceptance criteria. Those remain project decisions. Shared document responsibilities and progress arithmetic are defined in [Shared Project Documentation Standard](PROJECT-DOCUMENTATION-STANDARD.md). Each project records its local artifact locations and adopted governance version.
