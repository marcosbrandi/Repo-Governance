# Normative Process Verification

## Purpose

Prevent decisions from being re-created, contradicted, or incorrectly described as missing when a shared process or project-specific adoption already exists. Verify the applicable source before making claims or taking action.

This is a shared way-of-working requirement. It does not centralize project decisions, technical implementation, or tool selection.

## When verification is required

Apply this procedure before:

- Claiming that a process, rule, decision, or prior agreement has not been defined.
- Proposing a new process that may overlap an existing one.
- Advising that an established process should be changed or replaced.
- Reporting whether a repository has adopted or implemented a shared process.
- Treating a tool or permission limitation as a process gap.
- Executing a consequential action whose eligibility or authorization depends on an existing rule.

Use it for material governance and repository-work decisions. It is not intended to add ceremony to ordinary explanations or routine, low-risk tasks.

## Verification sequence

1. **Recover the relevant context.** Identify the exact process, decision, repository, action, and constraints in question. Use available conversation history and prior decisions as discovery aids, not as substitutes for current authoritative evidence.
2. **Locate the normative definition.** Search the shared governance documents and decision records. Read the relevant document and its references; do not rely only on filenames, summaries, search snippets, or memory.
3. **Establish the applicable version.** For an adopting project, inspect its local adoption record and use the exact governance commit SHA recorded there. Do not silently apply a newer shared revision to a project pinned to an older one. If no adoption record is found, report adoption as unknown until verified.
4. **Verify local application.** Inspect the project's corresponding instructions, configuration, workflows, and relevant evidence. A shared definition does not prove local adoption or implementation.
5. **Check for superseding evidence.** Review relevant later decisions, amendments, pull requests, and project-owned records. Distinguish merged changes from open proposals and closed, unmerged work.
6. **Separate process from execution capability.** Determine independently whether the process is defined, adopted, configured, and currently executable with available permissions and tools.
7. **Report with evidence.** Identify the authoritative document, repository/ref or exact SHA, local adoption evidence, and operational evidence relevant to the conclusion. State what was not accessible or could not be verified.
8. **Act within the established process.** Apply the existing rule when its conditions are met. If execution is blocked, preserve the rule, explain the specific blocker, and seek an authorized alternative; do not invent a replacement process.

## Required distinctions

Do not collapse these separate states:

| Dimension | Meaning |
|---|---|
| Defined | An approved normative process exists in the applicable governance revision. |
| Adopted | The project has explicitly recorded adoption of that process/version. |
| Implemented | The project has configured its local procedures or automation to apply it. |
| Executable | The required permissions, tools, and operational conditions are currently available. |
| Completed | The required action actually ran and its outcome was verified. |

A process can be defined even when it is not adopted by a particular project. It can be adopted without complete automation. A tool limitation does not invalidate a process or prove that no alternative execution path exists.

## Local environment and tool availability

The absence of a required tool, SDK, runtime, service, dependency, or capability in the local environment must not, by itself, be treated as a blocker or reason to stop the work.

Before declaring work blocked by a local environment limitation, the executor must:

1. **Identify the required capability.** Describe what the task and its acceptance criteria actually require, independently of the local tool normally used to provide it.
2. **Investigate alternatives.** Check available, authorized execution paths, which may include hosted CI runners, temporary managed services, containers, remote development environments, provisioned virtual machines, or other suitable infrastructure.
3. **Provision when feasible.** Set up the required tools, dependencies, services, credentials, and test data through an appropriate alternative, respecting access controls and cost/approval boundaries.
4. **Execute and validate.** Perform the work and its required checks using that environment. Preserve the project's acceptance criteria, validation depth, and evidence requirements; a weaker substitute check must not be represented as equivalent.
5. **Report residual blockers precisely.** Only report the work as blocked after viable alternatives have been evaluated or attempted. Identify the alternatives considered, the attempts and outcomes, the concrete remaining limitation, and any authorization or external dependency still required.

The executor should prefer a practical, reproducible, and proportionate alternative. This requirement does not mandate a particular provider, technology, paid service, or permanent environment. It does not authorize bypassing repository protections, permissions, approvals, safety requirements, or project-specific acceptance criteria.

If no suitable alternative is available or authorized, report the work as **blocked after alternatives were assessed**, not simply as impossible because a local tool is absent.

## Source and conflict handling

Use the following evidence in context:

1. The user's explicit current instruction or decision establishes intent and authorization for the current task, within applicable safety and repository controls.
2. The exact shared governance revision adopted by the project is the normative source for shared requirements.
3. The project's current default-branch adoption record and local policy establish the project's declared adoption and local mapping.
4. Merged project changes, configuration, workflow runs, and verified repository state establish implementation and execution facts.
5. Conversation history and remembered context help locate decisions and explain intent, but do not override newer authoritative repository evidence.

If sources conflict, do not silently choose one or claim certainty. Identify the conflict, determine whether a later approved change superseded the earlier source, and request a decision only when the evidence does not resolve it.

## Verification record

For a material conclusion or action, record enough information to reproduce the check:

- Repository and relevant branch, tag, or commit SHA.
- Normative document path and applicable governance SHA.
- Project adoption record/path and its recorded SHA, if applicable.
- Local workflow, configuration, or policy evidence inspected.
- Relevant PR, decision, issue, or workflow-run identifiers.
- Conclusion for each state: defined, adopted, implemented, executable, and completed.
- Any missing evidence, access limitation, or blocker.

Do not claim that something is absent merely because a search or tool call failed. Describe the scope of the search and classify the result as **not found in the sources checked** or **not verifiable** unless the relevant authoritative sources were successfully inspected.

## Relationship to other processes

This document defines how to verify existing governance and project process before making claims or changes. It does not replace the specific process being verified. For example, branch deletion remains governed by [Branch Lifecycle](BRANCH-LIFECYCLE.md); this document requires checking and applying that process rather than redefining its deletion conditions.


## GitHub workflow triggers and integration identity

When investigating whether an integration can trigger a GitHub Actions workflow, or whether an event satisfies a workflow authorization condition, do not infer the result from the integration's product name or application metadata alone.

The executor must:

1. Inspect the actual workflow `on` triggers, job and step `if` expressions, permissions, reusable-workflow constraints, environment protections, and any other relevant conditions.
2. Inspect the actual event and workflow-run evidence. For `issue_comment` events, verify at least `github.actor`, `github.event.comment.user.login`, the issue or pull-request number, and every other field referenced by the workflow condition.
3. Treat `performed_via_github_app` and similar integration metadata as context only. It does not, by itself, establish the effective actor or the values evaluated by the workflow.
4. Determine whether the integration-created event is attributed to the user's GitHub account or to an app/bot account. Never assume either outcome without inspecting the event.
5. When explicitly authorized and safe, test the exact permitted path and inspect the resulting run's event name, actor, triggering actor, head SHA, conclusion, and relevant job/step outcomes.
6. Correlate the run with the exact comment/event identifier and timestamps where possible. Do not attribute an earlier skipped or unrelated run to a later comment.
7. Do not declare that an integration cannot trigger a workflow, recommend changing authorization conditions, or claim a security limitation until the configuration and event evidence have been checked. If the evidence is unavailable, state exactly what remains unverified.
8. Preserve the intended security boundary: a successful trigger must still satisfy the workflow's actor, repository, issue/PR, command, permission, and other authorization checks. This procedure does not authorize weakening or bypassing those checks.

See [Decision 0007 — Verify GitHub workflow event identity before declaring integration limits](../decisions/0007-github-workflow-event-identity.md) for the rationale and a verified ecosystem example.
