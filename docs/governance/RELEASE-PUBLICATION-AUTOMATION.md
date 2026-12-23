# Automated Governance Release Publication

## Purpose

Provide a controlled, auditable way to publish immutable Repo-Governance tags and GitHub Releases without relying on a connector that exposes GitHub read operations but not tag, release, or workflow-dispatch operations.

## Automation

The \`.github/workflows/publish-release.yml\` workflow supports two entry points:

- **Dedicated release-control issue:** add an exact command as a new comment to [issue #15](https://github.com/marcosbrandi/Repo-Governance/issues/15). This path is suitable for ChatGPT because it can create an issue comment through the connected GitHub app.
- **GitHub Actions UI:** manually run the workflow with the \`version\` and \`target_sha\` inputs.

Both entry points are restricted to the repository owner account \`marcosbrandi\`. The issue-comment entry point additionally requires issue #15 and an exact command with no extra text:

\`\`\`text
/publish vMAJOR.MINOR.PATCH FULL_40_CHARACTER_COMMIT_SHA
\`\`\`

Example for the currently approved candidate:

\`\`\`text
/publish v1.2.0 bbb47b78612fa9fe9e26dd7f9bf7203b80f84a71
\`\`\`

## Validation and publication guarantees

Before publication, the workflow:

1. Requires a strict \`vMAJOR.MINOR.PATCH\` version without leading zeroes or suffixes.
2. Requires a full lowercase 40-character commit SHA.
3. Checks out complete history and verifies that the requested commit exists and is an ancestor of \`origin/master\`.
4. Rejects an existing GitHub Release for the requested version.
5. Rejects an existing tag if it is lightweight or points to a different commit.
6. Creates and pushes an annotated tag when no tag exists.
7. Creates the GitHub Release against the verified tag and generates release notes.
8. Verifies that the local tag resolves to the requested commit after publication.

The workflow is serialized to prevent concurrent publication attempts. If a run creates the annotated tag but fails before creating the Release, a retry can resume only when the existing annotated tag points to the exact requested commit. Tags are never moved or reused.

## Authorization boundary

The workflow grants \`contents: write\` only to the publishing job. Its job condition restricts both entry points to \`marcosbrandi\`; issue comments must also originate from issue #15. Do not broaden this allowlist without an explicit governance decision.

The release-control issue is an execution interface, not a substitute for review or approval. The caller must supply the version and exact approved merge SHA. A successful workflow run and the resulting tag/Release must be verified before announcing publication or updating adopter baselines.

## Operational procedure

1. Merge and validate the governance change through the normal pull-request process.
2. Confirm the exact target SHA on \`master\` and the intended SemVer increment.
3. Add the exact publication command to issue #15, or run the workflow from the GitHub Actions UI.
4. Inspect the workflow run. Do not retry by changing the requested SHA or version to work around a failure.
5. Verify the annotated tag object, its peeled commit SHA, and the GitHub Release URL.
6. Update the governance tracking issue and version index with the exact tag, SHA, Release URL, and workflow evidence.
7. Keep all adopting projects pinned to their existing baseline until each project approves a separate adoption PR.

## Recovery

If the tag was successfully pushed but Release creation failed, rerun the same command. The workflow accepts recovery only if the existing tag is annotated and resolves to the exact requested SHA. If the tag points elsewhere, stop and investigate; never force-update or delete it as an automatic recovery step.
