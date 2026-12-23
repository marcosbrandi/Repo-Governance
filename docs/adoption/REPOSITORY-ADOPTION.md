# Repository Adoption

## Principles

Adoption is explicit and project-controlled. This repository publishes common process definitions; each project decides when and how to adopt them through its own change process.

Adoption does not transfer ownership of a project's backlog, roadmap content, priorities, metrics, technical direction, or acceptance criteria.

## Adoption steps

1. Identify the shared governance documents relevant to the project.
2. Select a commit already merged into the governance repository's default branch. Never adopt from an unmerged pull request, branch name, or floating reference.
3. Record the full, exact commit SHA as the authoritative baseline. If an immutable release tag exists, record it as an additional human-readable alias; the tag never replaces the SHA.
4. In the project repository, add a concise adoption reference containing the governance repository URL, exact commit SHA, optional release tag, adoption date, and applicable documents.
5. Map the shared process to the project's existing roadmap, README, and tracking issue locations.
6. Record any local deviations with rationale, affected scope, and review point.
7. Update the project documents through a project-owned pull request.
8. Verify that local instructions do not contradict the adopted shared process.

## Versioning and updates

Governance uses immutable Semantic Versioning tags as optional publication aliases. The exact merged commit SHA remains authoritative and must always be recorded. See [Governance Versioning and Publication](../governance/VERSIONING.md).

A project remains on its recorded baseline until it explicitly adopts a later version. New shared changes do not silently modify project policy. When considering an update, assess the change, compare the previous and new SHA/tag, update the local adoption reference, and make required local adjustments through the project's normal PR process.

## Conformance

A project conforms when its local process preserves the intent and minimum requirements of the adopted shared documents. A local mapping may use different filenames or tools. It must not remove required evidence or misrepresent proposed work as integrated or validated.

## Project autonomy

The project retains its own roadmap, tracking issue, priorities, metrics, project decisions, and delivery history. This repository does not create, prioritize, or close project issues and does not set project completion percentages.
