# Decision 0007 — Verify GitHub workflow event identity before declaring integration limits

- **Status:** Accepted
- **Date:** 2026-12-25
- **Scope:** Shared operational guidance for active ecosystem repositories that use GitHub Actions or GitHub-integrated automation.

## Context

An automation integration may publish a GitHub issue comment while GitHub attributes the comment to the user's account. The event can also record the integration application in metadata such as `performed_via_github_app`. Treating that metadata alone as proof that the user-authorization condition cannot pass can lead to false claims, unnecessary workflow changes, and incorrect security recommendations.

This is a specific instance of a broader verification requirement: distinguish the event's effective actor and payload identity from the mechanism or application that delivered the event, and inspect the actual workflow conditions before concluding that a trigger is impossible.

## Decision

When investigating whether a GitHub integration can trigger a workflow, or whether an event satisfies a workflow authorization condition, the executor must:

1. Inspect the workflow's actual trigger configuration, job-level and step-level conditions, permissions, and any relevant reusable-workflow or environment restrictions.
2. Inspect the actual event/run evidence where available. For issue comments, verify at least the event type, `github.actor`, `github.event.comment.user.login`, issue or pull-request number, and any other fields referenced by the workflow condition.
3. Treat integration/application metadata (including `performed_via_github_app`) as contextual evidence, not as a substitute for the event actor or payload fields used by the workflow.
4. Determine whether the integration-created event is attributed to the user's account or to an app/bot account. Do not assume either outcome from the integration's name or transport mechanism.
5. When explicitly authorized and safe, test the exact permitted path and inspect the resulting workflow run, including event name, actor, triggering actor, head SHA, conclusion, and relevant job/step outcomes.
6. Distinguish a skipped or unrelated run from a run actually caused by the event under investigation. Correlate the run with the exact comment/event identifier and timestamps where possible.
7. Do not claim that an integration cannot trigger a workflow, recommend weakening or changing authorization conditions, or report a security limitation until the relevant configuration and event evidence have been inspected. If evidence is unavailable, state precisely what remains unverified.
8. Preserve the existing security boundary. A successful event must satisfy the workflow's intended actor, repository, issue/PR, command, and other authorization checks; this decision does not authorize broadening permissions or accepting untrusted actors.

## Verified example

On 2026-12-25, in `marcosbrandi/Repo-Governance`, release-control issue #15, a comment posted through the ChatGPT GitHub integration was attributed by GitHub to `marcosbrandi`. The resulting `issue_comment` workflow run #51714245117 reported actor and triggering actor as `marcosbrandi`, used the authorized target commit `b928c4eeaee2aed1f0d4cf04510d7bfd9f1d945d`, and completed successfully, publishing release `v1.4.0`.

Evidence:
- [Successful workflow run #51714245117](https://github.com/marcosbrandi/Repo-Governance/actions/runs/51714245117)
- [Published release v1.4.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.4.0)
- [Release-control issue #15](https://github.com/marcosbrandi/Repo-Governance/issues/15)

An earlier skipped run is not treated as evidence that this exact comment failed to trigger the workflow; the successful run is correlated with the comment that initiated the verified publication.

## Rationale

The event payload and workflow evaluation are the authoritative evidence for whether a trigger and its authorization conditions were satisfied. Application metadata alone does not establish the effective actor. Testing the exact authorized path prevents false limitations while preserving least privilege and the repository's intended security checks.

## Adoption impact

This decision extends the existing [Normative Process Verification](../governance/PROCESS-VERIFICATION.md) procedure. It is normative in `master` after merge through PR [#24](https://github.com/marcosbrandi/Repo-Governance/pull/24), merge commit `5791f09b7364327d3183648449b7a39eee4993df`. It is intended for the next MINOR governance publication (candidate v1.5.0), after exact-SHA validation and owner-authorized release publication. Each active project must independently assess and adopt the published baseline through its own PR. Publication does not imply adoption.

## Consequences

- Investigations of GitHub workflow trigger limitations must be evidence-based.
- Integrations are neither trusted nor rejected solely by their product or application identity.
- Projects retain their own workflow configuration and security boundaries.
- Future adopters inherit this verification requirement when they adopt the governance revision containing this decision.
