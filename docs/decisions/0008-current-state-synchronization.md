# Decision 0008 (proposal) — Current-state synchronization

Status: Proposed 2026-12-31, from Rockpedia alignment.
1. Mandatory current-state status as single entry, linked first in README: baseline SHA, audit open/closed, percentages, current priority, next step.
2. Mandatory owner-decision crosswalk: every durable decision yields >=1 atomic criterion or explicit recorded exclusion.
3. Sealed historical snapshots: closed audit/inventory docs carry standardized banner pointing to status; never baseline.
4. CI consistency check: baseline/percentages/arithmetic/seals/first-link agree across README/status/roadmap.
5. Recorded downgrade: divergent Completed becomes Partial with named divergence.
6. Undecided approved scope counts as Pending decision criterion; exploratory stays out.
7. Scheduled drift report: branches/PRs/issues + status-roadmap divergence.
8. Baseline is a dated snapshot, never the live master tip; recovery fetches live SHA separately.
9. Consistency check covers project memory; volatile inventory is dated observation, rechecked live.
