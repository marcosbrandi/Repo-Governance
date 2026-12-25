# Decision 0006 — Assess and Use Authorized Alternative Execution Environments

**Status:** Accepted; normative in `master` from 2026-12-25.  
**Proposal:** [PR #22](https://github.com/marcosbrandi/Repo-Governance/pull/22).  
**Normative commit:** `cd82a1dd5c59710e1372134f4fff8245e5abf301`.

## Context

Repository work can be incorrectly stopped when a local machine lacks an SDK, runtime, database, container engine, service, dependency, or other execution capability. Such an absence does not establish that the required capability is unavailable elsewhere. Hosted CI runners, temporary services, containers, and remote environments may provide an authorized and reproducible path to continue.

A shared rule is needed to prevent local environment limitations from becoming premature blockers while preserving each project's acceptance criteria, permissions, approvals, and validation requirements.

## Decision

Extend the shared Normative Process Verification procedure to require the executor to:

1. Identify the capability actually required by the task and its acceptance criteria, independently of the local tool normally used.
2. Investigate authorized alternatives, including hosted CI runners, temporary managed services, containers, remote development environments, provisioned virtual machines, or other suitable infrastructure.
3. Provision the required environment and dependencies through an appropriate alternative when feasible, within applicable access, cost, and approval boundaries.
4. Execute the work and required validation in that environment, preserving the project's acceptance criteria and evidence requirements.
5. Declare a blocker only after viable alternatives have been evaluated or attempted, and report the alternatives, outcomes, and precise remaining limitation.

Alternative execution must not bypass repository protections, permissions, required approvals, safety requirements, or project-specific acceptance criteria. No particular provider, technology, paid service, or permanent environment is mandated.

## Rationale

This rule distinguishes the absence of a local tool from the absence of an execution path. It encourages practical continuity while keeping validation honest: an alternative check is not equivalent unless it satisfies the same required criteria.

## Scope and exclusions

This is a reusable process for active ecosystem repositories that explicitly adopt the applicable governance revision. It does not centralize project management, prescribe project technology, authorize spending, or override project-specific controls.

## Adoption impact

This is a compatible extension to the existing normative-process-verification process. The intended publication increment is MINOR. Publication requires exact-SHA validation and the controlled release process. Each active project must independently assess and adopt the baseline through its own PR. Publication does not imply adoption.

## Consequences

- Executors must assess alternative execution paths before reporting a local-tool limitation as a blocker.
- Projects remain free to choose suitable infrastructure and implementation details.
- Validation evidence must identify the environment and exact commit tested.
- If no suitable authorized alternative exists, the remaining blocker and attempted alternatives must be recorded precisely.

## Review conditions

Revisit this decision if the requirement creates disproportionate overhead, repeatedly leads to unsuitable provisioning, or conflicts with a demonstrated project-specific constraint.
