# Roadmap-to-Codebase Reconciliation

**Status:** Normative. Published in v1.2.0 on 2026-12-23; authoritative governance commit `bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71` (PR #14).

## Purpose

Ensure that each project's roadmap describes the implementation that actually exists, distinguishes implementation from validation, and remains accurately summarized by the repository README. Agreement between two documents is not sufficient if both are stale.

This process is shared. Each project retains ownership of its code, architecture, roadmap content, priorities, estimates, acceptance criteria and delivery decisions.

## When reconciliation is required

Perform reconciliation:

- Before marking a roadmap activity, phase or milestone complete.
- Whenever implementation, tests, migrations, configuration, workflows, runtime behavior or accepted scope materially changes.
- Whenever phase or overall progress percentages are changed.
- Before publishing a material README/roadmap update.
- During a full roadmap review before a major milestone or release.
- When a discrepancy is reported between the roadmap, README and current implementation.

A routine documentation-only change that does not make implementation or progress claims may use the ordinary documentation validation process.

## Required verification sequence

1. **Identify the authoritative implementation ref.** Record the repository, branch/ref and exact commit SHA that owns the implementation. Do not assume the default branch is the implementation branch. If code and global documentation live on different branches, identify both and explain their authority.
2. **Inspect the live codebase at that SHA.** Review the relevant solution/project structure, source files, domain model, application use cases, API endpoints, UI, persistence and migrations, configuration, infrastructure, CI workflows and deployment/runtime definitions as applicable to the claim.
3. **Inspect verification evidence.** Review tests and their coverage of the stated behavior, plus CI/workflow results tied to the exact commit SHA. Separate build success, automated test success, integration/container tests, manual runtime checks, external-provider checks and production operations. A file's existence or a successful build alone does not prove that a feature works.
4. **Map roadmap activities to evidence.** For each activity reported as complete or in progress, identify the relevant code/configuration/test artifacts and exact SHA. Record the remaining gap and the next acceptance step. Planned activities need clear, project-owned acceptance criteria but do not need implementation evidence.
5. **Classify status truthfully.** Preserve the distinctions between proposed, in progress, implemented, integrated and validated. A project may use richer local statuses, but must define them and must not imply:
   - design or documentation means product implementation;
   - code presence means behavior is complete;
   - a merged change means validation passed;
   - a passing PR check means the change is integrated;
   - a CI build/test means local runtime, external integration or production readiness was proven.
6. **Reassess progress.** Percentages must be supported by a documented project-owned calculation method, scope and weighting. Completed items must be backed by evidence; incomplete or deferred acceptance criteria must remain visible. If the method is not defined or the evidence is insufficient, omit the percentage rather than inventing precision.
7. **Synchronize the README.** Treat the README progress table as a concise projection of the detailed roadmap. Phase names, order, status and percentages must match. The overall percentage must use the same documented calculation basis. The README must link to the canonical roadmap and must not claim a capability that the codebase/roadmap classify as pending.
8. **Record the audit.** Add a concise reconciliation record to the roadmap or its tracking issue containing the audit date, implementation branch/ref, exact SHA, relevant PRs and exact-SHA CI/runtime evidence, material discrepancies found, corrections made and remaining gaps.
9. **Validate and submit.** Check that roadmap, README and tracking issue agree with the verified codebase and that evidence links resolve. Submit the updates through the project's normal PR process.

## Evidence mapping

Use evidence appropriate to the activity. Examples include:

| Roadmap claim | Evidence to inspect |
|---|---|
| Domain behavior implemented | Domain entities, invariants, use cases, persistence mapping and focused tests |
| API capability delivered | Endpoint registration, request/response contracts, authorization, handlers and API/integration tests |
| UI workflow delivered | Pages/components, navigation, state handling and UI or end-to-end validation |
| Persistence delivered | Entity configuration, migrations, indexes/constraints, model snapshot and database-backed tests |
| Background processing delivered | Worker/hosted service, scheduling, idempotency/retry behavior, observability and execution tests |
| Integration delivered | Consumer/provider contracts, adapters, credentials/session boundaries and real or contract-level integration evidence |
| Runtime/operations delivered | Docker/Aspire/deployment configuration, startup/readiness, persistence, backup/restore, telemetry and operational drills |
| Governance process delivered | Normative document, decision record, validator/workflow implementation, published version and project adoption evidence |

Do not require every evidence type for every activity. Select the evidence that proves the stated acceptance criteria, and explicitly identify validation that remains out of scope or pending.

## Multi-branch repositories

A project may deliberately separate its default branch, implementation branch, documentation branch or release branch. In that case:

- The README must identify the relevant branch ownership model where needed.
- The roadmap must state which branch/ref owns implementation and where its detailed evidence is maintained.
- The reconciliation record must include exact SHAs for each authoritative branch involved.
- Do not compare a roadmap on one branch with unrelated code on another without documenting the relationship.
- Open PRs and draft work remain proposed; they do not count as integrated delivery.

## Applying the rule to Repo-Governance

Repo-Governance follows the same discipline. Its codebase includes normative documents, decision records, scripts, GitHub Actions workflows, release tags and adoption records. A shared process is not considered published or adopted merely because its documentation exists on a work branch; publication and project adoption require the evidence defined by the versioning and adoption processes.

## Definition of done

A reconciliation is complete when:

- The authoritative implementation branch/ref and exact SHA are recorded.
- Every completed implementation claim has relevant code/configuration and validation evidence.
- In-progress and planned work clearly state what is missing.
- Percentages are reproducible from a documented method or omitted.
- README phase/progress information matches the detailed roadmap.
- The tracking issue reflects the same current status and next actions.
- The reconciliation record identifies corrections and remaining uncertainty.
- The changes are integrated through the repository's normal PR process and validated on the exact merge SHA.
