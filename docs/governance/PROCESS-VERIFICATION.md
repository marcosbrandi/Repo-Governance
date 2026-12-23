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
