# Documentation Validation

## Purpose

Provide a small, deterministic check for local Markdown links so broken repository references are caught before integration. The check is intentionally limited to repository content; it does not crawl external websites or claim that external destinations are available.

## Automated check

The workflow `.github/workflows/docs-validation.yml` runs on pull requests targeting `master` and on pushes to `master`. It invokes `scripts/validate_docs.py` using the Python standard library.

The validator:
- Scans Markdown files in the repository, excluding Git metadata.
- Ignores fenced code examples, external URLs, mail addresses, and fragment-only links.
- Resolves relative paths from the Markdown file and root-relative paths from the repository root.
- Reports missing local files or directories and exits with a non-zero status when any are found.

It does not validate external URLs, heading anchors, Markdown style, spelling, or the semantic correctness of documentation. Those remain part of manual review unless a later decision adds a demonstrated need.

## Evidence expectations

A passing workflow is evidence only for the exact commit SHA shown by GitHub. If the workflow did not run, is unavailable, or failed, report that state explicitly. A green check on an unmerged pull request does not mean the change is integrated.

## Maintenance

Keep the validator dependency-free unless a concrete requirement justifies adding a dependency. Changes to its scope or behavior must be documented and reviewed through a pull request.
