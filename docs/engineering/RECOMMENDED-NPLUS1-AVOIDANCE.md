# Recommended Practice: Avoiding N+1 I/O

**Status:** Proposed, advisory recommendation.  
**Scope:** Cross-project engineering guidance, subject to the proposed scope amendment in [Decision 0008](../decisions/0008-recommended-engineering-guidance.md).  
**Normative status:** This document is not part of the published v1.5.0 baseline and does not impose a requirement on adopting repositories.

## Purpose

Recommend query and request patterns that remain efficient as collections grow, avoiding repeated database or network I/O for each related item.

The recommendation applies to server-side data access and client/server request patterns in applications and services. It is intended to help teams detect avoidable N+1 behavior without prohibiting legitimate per-item processing or forcing a particular architecture, ORM, API shape, or caching strategy.

## What is an N+1 I/O pattern?

An N+1 pattern occurs when code performs an initial operation to load a collection and then performs an additional I/O operation for each item (or related item) in that collection.

Examples include:
- Loading a page of Artists and then issuing one HTTP request per Artist to retrieve its members.
- Loading Releases and then executing one database query per Release to retrieve its tracks.
- Loading parent records and triggering lazy-loaded database queries while mapping or serializing each item.
- Calling a remote provider once per item when the provider or application offers a suitable batch operation.

The defining characteristic is repeated I/O whose operation count grows with the number of collection items. A loop by itself is not an N+1 issue: processing data already in memory, or performing a genuinely independent operation that cannot reasonably be batched, is not automatically N+1.

## Recommended approach

Prefer collection-level or batch operations when related data is needed for a collection:

- Use batch API contracts or collection endpoints rather than issuing one request per displayed item.
- Use set-based database operations such as projections, joins, grouped aggregates, and bounded set-membership queries.
- Load only the fields and relationships required by the use case; batching should not become indiscriminate over-fetching.
- Prefer explicit read models or projections when they simplify retrieval and avoid accidental lazy loading.
- Keep pagination, filtering, ordering, authorization, tenant boundaries, soft-delete visibility, and domain invariants intact.
- When a remote system has no batch operation, consider a purpose-built aggregation boundary, caching where semantically safe, or bounded concurrency with explicit rate limits. Bounded concurrency can protect a dependency but does not make an N+1 request pattern a batch operation.

Do not disguise N+1 by parallelizing per-item calls with `Task.WhenAll`. Parallel execution may reduce elapsed time in some circumstances, but the number of I/O operations still grows with collection size and can amplify load, throttling, and failure pressure.

## Where to inspect

Review the complete I/O path, not only the visible caller:

1. **UI and client components:** repeated HTTP requests inside loops, per-row component loading, nested detail panels, and collection rendering.
2. **API endpoints and application handlers:** one endpoint may still issue one database read per child record.
3. **Infrastructure and persistence:** ORM lazy loading, repository calls inside loops, repeated queries during mapping, and unbounded per-item lookups.
4. **External integrations:** repeated provider/API calls that could be consolidated or cached without changing correctness.

A single HTTP request is not proof of efficient data access. Its handler may still execute N+1 database commands. Conversely, multiple independent calls are not automatically a defect if each operation is genuinely independent and batching would be unavailable or harmful.

## Validation guidance

When practical, add tests or instrumentation that demonstrate operation counts remain bounded as collection size increases.

- Measure HTTP request counts and database-command counts separately.
- Test more than one collection size so linear growth is visible.
- Assert an appropriate bounded query/request count rather than an implementation-specific exact count when the latter would make tests brittle.
- Use relational-provider tests, such as PostgreSQL-backed tests, when SQL translation, relational constraints, transaction behavior, or provider-specific query behavior matters. In-memory substitutes do not establish those properties.
- Capture representative before/after measurements when runtime measurement is feasible.
- Distinguish static inspection, automated test evidence, and runtime performance measurements. Do not claim measured performance improvement from code inspection alone.

A useful test scenario loads a small collection and a larger collection with the same query path, then verifies that the number of database commands or HTTP requests does not grow by one per additional item. The expected bound should account for pagination, split queries, and other intentional fixed query components.

## Exceptions and trade-offs

Batching is a recommendation, not an absolute rule. A per-item operation may be appropriate when:
- The operations are truly independent and no suitable batch contract exists.
- The external provider imposes semantics or limits that prevent batching.
- A batch would create excessive payload size, lock duration, memory pressure, or latency.
- The operation is not I/O and operates only on already-loaded data.

When choosing a non-batched approach, make the trade-off explicit and consider bounded concurrency, back-pressure, rate limits, cancellation, retries, and partial-failure behavior. Do not use these techniques to conceal avoidable fan-out.

## Adoption and project ownership

Each project remains responsible for deciding whether and how this recommendation applies. A project may adopt stricter, more specific, or different guidance based on its architecture and workload.

If adopted, the project should:
- Reference this recommendation at the exact governance commit SHA it has chosen to adopt.
- Record its local interpretation in the project's own authoritative engineering guidance.
- Identify the relevant test and measurement expectations for its stack.
- Document intentional exceptions where they materially affect performance or correctness.

This recommendation does not authorize code changes, migrations, API redesigns, or performance work in any project. Those remain subject to the project's own backlog, implementation gates, and change-control process.
