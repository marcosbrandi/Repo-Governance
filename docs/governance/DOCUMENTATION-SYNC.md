# Documentation Synchronization

## Purpose

Keep project documentation coherent without creating competing sources of truth.

## Shared rule

The shared normative process is maintained in this repository. Adopting projects reference its exact version and keep local documentation limited to project-specific application, locations, exceptions, and links.

## Project-level source ownership

Each project identifies its canonical source for:
- Detailed roadmap and execution status.
- README overview and navigation.
- Tracking issue and next actions.
- Technical architecture and implementation details.
- Durable project decisions and history.

A summary must link to its canonical detail. Do not copy a complete roadmap into the README or duplicate shared governance rules in multiple project files.

## Synchronization expectations

When a change affects project status or documented behavior:
1. Update the canonical document.
2. Update summaries and navigation that depend on it.
3. Update the tracking issue when execution status or next actions change.
4. Check links, terminology, and status consistency.
5. Record exact evidence for claims of completion.

For roadmap-related updates, follow [Roadmap Maintenance](ROADMAP-MAINTENANCE.md).

## Avoiding drift

- Prefer links to the shared normative source over copied rules.
- Pin the adopted shared governance commit or version.
- Record local deviations explicitly with rationale and scope.
- Revisit a local deviation when adopting a newer shared version.
- Do not automatically assume that a new shared version is adopted by every project.


## Canonical document roles

Follow the [Shared Project Documentation Standard](PROJECT-DOCUMENTATION-STANDARD.md) for the common responsibilities of the README, detailed roadmap, project history, decision records and optional current project-status snapshot. In particular:

- The README describes current reality and approved future direction; it is not an activity log.
- The roadmap contains active/planned acceptance criteria and reproducible progress; it is not a chronological history.
- The project-history document records significant completed actions and milestones.
- Decision records preserve durable decisions and clearly identify superseded records.
- A project-status document, when needed, is a replaceable current snapshot, not an unbounded transcript.

The roadmap and README use the standard equal-weight progress calculation. Keep historical action details out of both; retain concise completion status and evidence references in the roadmap.
