# Shared Project Documentation Standard

**Status:** Published in [v1.3.0](https://github.com/marcosbrandi/Repo-Governance/releases/tag/v1.3.0), exact baseline SHA `6658389af2e8bab1068c8750d64e3de2bc73277e`. The standard is normative for projects that explicitly adopt this baseline; publication does not automatically upgrade projects pinned to an earlier version.

## 1. Purpose and ownership

Provide a consistent documentation structure across active Rockpedia ecosystem repositories so readers can distinguish current reality, approved future direction, active work, durable decisions and historical actions.

This is a shared documentation process, not centralized project management. Each repository owns its product definition, technical content, roadmap phases, acceptance criteria, priorities, decisions, estimates and release authority. This standard defines document responsibilities and minimum structure, not project-specific content or technology.

All repository artifacts must be written in English, subject to explicitly localized user-facing content and proper names.

## 2. Canonical document responsibilities

Each project keeps these records distinct. Reorganize and link useful existing material; do not discard evidence.

| Record | Canonical location | Responsibility |
|---|---|---|
| Project overview | `README.md` | Current identity, purpose, scope, actual capabilities, approved direction, architecture overview, concise progress and navigation |
| Detailed roadmap | `docs/project-roadmap.md` | Active/planned deliverables, acceptance criteria, dependencies, status, reproducible progress and authoritative implementation reference |
| Project history | `docs/project-history.md` | Significant completed events, one-off actions, milestones, corrections and historical evidence |
| Decision index | `docs/decisions/README.md` | Index of durable decisions and their current status |
| Decision records | `docs/decisions/` | Context, decision, rationale, consequences, date, status and supersession links |
| Current implementation status, when needed | `docs/project-status.md` | Replaceable snapshot of implementation, branch ownership, validation, limitations and operational gates; not a chronological log |
| Topic documentation | `docs/architecture/`, `docs/security/`, `docs/operations/`, `docs/development/`, etc. | Detailed technical, domain, security, operational and contributor guidance |
| Working memory, when needed | `PROJECT_MEMORY.md` | Branch-aware engineering handoff context; not a substitute for history, decisions, roadmap or public documentation |

Topic-specific documents may be added when useful. Do not create competing sources of truth. If equivalent canonical material already exists elsewhere, establish the standard index and link it; move or rename files only when safe and useful.

## 3. README standard

The README is the project's front door. It describes current reality and approved future direction; it is not a development diary or a second roadmap.

Use this common section order, omitting only sections that genuinely do not apply:

1. **Project name and summary** — product/service, purpose and intended users.
2. **Purpose and scope** — responsibilities, ownership boundaries and important exclusions.
3. **Current capabilities** — only capabilities supported by the authoritative implementation branch and evidence. Distinguish implemented, integrated and validated behavior where relevant.
4. **Planned direction** — approved future capabilities, explicitly labelled as planned/not implemented. Exploratory ideas must be labelled separately or remain in research records.
5. **Architecture and integrations** — concise current architecture and the role/status of important dependencies. Never imply a planned integration is operational.
6. **Project progress overview** — compact phase table and overall percentage derived from the roadmap using section 6.
7. **Getting started** — concise entry point linking to the canonical development guide.
8. **Documentation map** — links to roadmap, history, decision index, architecture, status snapshot when present, and relevant development/security/operations guides.
9. **Contribution, security and license** — links to authoritative policies where applicable.

Do not put in the README:
- chronological PR/commit/CI narratives or dated closeout reports;
- lists of one-off actions already completed;
- detailed execution backlogs, task-level acceptance criteria or the full roadmap;
- historical decision rationale or superseded alternatives;
- long code/configuration examples better maintained in topic guides;
- copied agent instructions, branch procedures or operational runbooks;
- stale implementation snapshots or unverified percentages.

A concise statement of a durable current decision is allowed when essential to understanding the product boundary; link to its canonical decision record. Clearly separate current, approved/planned and exploratory capabilities. Do not promise dates or imply that a roadmap item is delivered.

## 4. Roadmap standard

The roadmap is the canonical plan for active and approved future work. It must be understandable without reading commit history.

Each roadmap contains:
- purpose and current status;
- authoritative implementation branch/ref and exact SHA used for the latest reconciliation (identify each relevant branch in multi-branch repositories);
- phase table with phase percentages and overall percentage;
- ordered phases/workstreams, each with a goal and atomic acceptance criteria;
- status and appropriate evidence for completed/partial criteria;
- dependencies, blockers and next actionable work;
- a separate parked/deferred/exploratory section, excluded from active progress; and
- links to project history and relevant decision/topic documents.

Keep completed criteria in their phases so progress remains reproducible. Move the detailed narrative of each completed action, PR/commit/CI evidence and one-off closeout into project history; the roadmap retains concise status and evidence references.

Do not use the roadmap as a chronological update log. Do not keep obsolete proposals, superseded queues or repeated snapshots in the active roadmap.

### 4.1 Acceptance-criterion quality

Each counted criterion must be specific, objectively verifiable, small enough to represent one comparable unit, assigned to exactly one phase and included in active scope. Split oversized or mixed criteria rather than giving one broad item disproportionate influence. Do not create artificial micro-criteria to inflate progress.

### 4.2 Required progress states

- **Completed — 1 point:** integrated into the authoritative implementation branch and passed the validation required by the criterion. Record exact SHA and evidence.
- **Partial — 0.5 point:** an objectively demonstrable part of the criterion has been achieved, but the full criterion is not satisfied. State what is done and what remains.
- **Pending — 0 points:** accepted active work without a demonstrable partial result.
- **Parked/deferred/cancelled — excluded:** outside current active scope. Keep visible in a separate scope section with reason/status.

An open or Draft PR is not integrated delivery and cannot be Completed. Its work may count as Partial only when a measurable part of the criterion is demonstrably satisfied and branch/PR evidence is identified. A PR being open, by itself, is not progress evidence.

A design document, decision, scaffold or passing build does not prove a product capability unless it satisfies the criterion's acceptance conditions. A merged change is not Completed until required validation passes.

## 5. Project history and decisions

### 5.1 Project history

Maintain `docs/project-history.md` as a concise chronological record of significant events and completed one-off actions: milestone/feature deliveries, integration or operational validation, releases/adoptions, material corrections, completed migrations/reorganizations and significant scope changes.

Each entry states the date, event, outcome and links to relevant PR, exact commit SHA, release, CI/runtime evidence or decision record. Record enough to reconstruct the event without copying a full PR conversation.

Do not turn history into a line-by-line commit log. Routine commits and minor maintenance remain in Git history. When the document grows, split it into topic/year files under `docs/history/` and keep `docs/project-history.md` as the index.

History records past outcomes; it is not the source for current status or future work.

### 5.2 Decision records

Durable product, domain, architecture, security and governance decisions belong in decision records, not the README or chronological activity log. Each record identifies status (e.g. Proposed, Accepted, Rejected, Superseded or Deprecated), date, context, decision, rationale and consequences. Link superseded records to the decision that replaced them.

The decision index must make currently effective decisions easy to identify. Historical decisions remain traceable but must not be presented as current instructions.

## 6. Standard roadmap progress calculation

Use the same equal-weight calculation in every adopting repository.

| Criterion status | Score |
|---|---:|
| Completed | 1.0 |
| Partial | 0.5 |
| Pending | 0.0 |

`Phase progress (%) = 100 × sum of criterion scores in the phase / number of active criteria in the phase`

`Overall progress (%) = 100 × sum of criterion scores across all active phases / number of active criteria across all active phases`

Rules:
1. Every active criterion has equal weight. Do not apply hidden weights or average phase percentages.
2. Calculate overall progress directly across all active criteria, not as the arithmetic mean of phase percentages.
3. Completed, Partial and Pending criteria are included in the denominator. Parked, deferred, cancelled and exploratory items are excluded until explicitly admitted to the active roadmap.
4. A phase with no active criteria is **N/A** and is excluded from the overall calculation.
5. Round phase and overall values to one decimal place. Use identical values in README and roadmap.
6. Record numerator and denominator (e.g. `12.5 / 20 = 62.5%`) so another reviewer can reproduce the result.
7. Record scope additions, removals and deferrals, including their effect on the percentage; never silently change the denominator.
8. Recalculate whenever criterion status or active scope changes and during each roadmap-to-codebase reconciliation.
9. Percentages measure completion of explicitly defined active acceptance criteria. They are not code-completion, product quality, production-readiness, security assurance or schedule metrics.

If objective criteria or evidence are insufficient, omit the percentage until the roadmap is repaired. Never substitute an estimate or subjective phase average.

## 7. Current implementation status

A separate `docs/project-status.md` is appropriate when implementation is distributed across multiple branches/workstreams/environments or a technical status snapshot materially improves handoff. When present, it identifies each authoritative branch/ref and exact SHA; distinguishes integrated code, open PR work, validated behavior and unverified operations; lists current limitations/gates; and links to roadmap, history and evidence.

Replace it as a current snapshot. Move significant past events to project history. Do not use it as an unbounded transcript or duplicate the full roadmap/working memory.

## 8. Synchronization and maintenance

For each material change:
1. Verify authoritative implementation ref and exact SHA.
2. Update the relevant topic document or decision record.
3. Update roadmap criteria/status/evidence and recalculate progress.
4. Add a project-history entry for a significant completed event or one-off action.
5. Update the project-status snapshot if maintained.
6. Synchronize README summary and documentation links.
7. Update the tracking issue when its queue or next action changes.
8. Validate local links and reconcile implementation claims against code and exact-SHA validation.

The README projects current project truth; the roadmap is the source for active work/progress; project history records past events; decision records preserve durable decisions. If they disagree, correct the canonical source and synchronize its summaries.

## 9. Adoption and local application

Each project adopts this standard through its own PR, records the exact governance commit/version in its local shared-governance note, and maps the canonical locations of README, roadmap, history, decisions, optional status snapshot and tracking issue.

Review and reorganize existing documentation without losing useful history/evidence. Do not mechanically rename or move files if doing so would break links or obscure useful context. Preserve project autonomy.

## 10. Definition of done

A documentation-standardization activity is complete when the README accurately describes current reality and approved future direction; the roadmap contains active/planned criteria and reproducible progress; significant completed actions and historical milestones are separate; durable decisions are indexed with clear current/superseded status; any status snapshot is current; links and summaries agree; exact branch/SHA and validation evidence support implementation claims; and changes are integrated and validated through the project's normal PR process.
