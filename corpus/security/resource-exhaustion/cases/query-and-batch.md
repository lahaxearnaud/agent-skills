# query and batch — reviewed public reports

Consulted 2026-12-20. Source-attributed paraphrases, not reproduced. Versions are historical advisory boundaries, not a recommendation to deploy the minimum fixed version. Actor/impact depends on the consuming application.

## GHSA-ph52-67fq-75wj — Aliases multiply expensive resolver queries

- **Technology:** Directus / JS DB
- **Source:** [Maintainer security advisory](https://github.com/directus/directus/security/advisories/GHSA-ph52-67fq-75wj); published Apr 2, 2026; consulted 2026-12-20. Related advisory grouped: [same mechanism](https://github.com/directus/directus/security/advisories/GHSA-6q22-g298-grjh).
- **Affected:** <11.17.0. **Patched:** 11.17.0.
- **Actor / controlled input:** Authenticated GraphQL client; aliased relational fields
- **Flow and mechanism:** Separate aliases invoke independent expensive DB queries; token limits do not price resolver cost.
- **Documented impact:** DB load and availability degradation.
- **Control / review recommendation:** Upgrade; deduplicate eligible resolver calls and bound weighted complexity/concurrency.
- **Limits / relationships:** Related unauthenticated health-resolver amplification GHSA-6q22-g298-grjh grouped here (same root/fix); no separate count.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-30946 — REST and GraphQL lack query complexity limits

- **Technology:** Parse Server / JS DB
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-cmj3-wx7h-ffvg); published Mar 10, 2026; consulted 2026-12-20.
- **Affected:** < 8.6.15; >= 9.0.0, < 9.5.2-alpha.2. **Patched:** 8.6.15; 9.5.2-alpha.2.
- **Actor / controlled input:** Unauthenticated API caller; nested subqueries/include paths
- **Flow and mechanism:** Missing nesting/field budget on data access.
- **Documented impact:** CPU, memory and DB connections can be exhausted.
- **Control / review recommendation:** Upgrade and set requestComplexity subqueryDepth, includeDepth/Count, graphQLDepth/Fields.
- **Limits / relationships:** Later 8.6.46 and 9.6.0-alpha.22 disable defaults; master/maintenance keys bypass; verify actual settings.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-8fq9-3c25-x53p — Batch validation grows shared rules

- **Technology:** d9 / Node DB
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-8fq9-3c25-x53p); published Dec 3, 2026; consulted 2026-12-20.
- **Affected:** @wbce-d9/api <=12.9.1; @wbce-d9/directus9 <=12.0.29. **Patched:** 12.9.2, 12.0.30.
- **Actor / controlled input:** Actor permitted batch write; list of records
- **Flow and mechanism:** validatePayload mutates shared permission object; rules nest each item, quadratic work while connection held.
- **Documented impact:** DB pool exhaustion.
- **Control / review recommendation:** Upgrade; isolate per-item rules and cap batch work/transaction duration.
- **Limits / relationships:** Write authorization and pool topology matter.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-40476 — Expensive validation precedes execution

- **Technology:** webonyx/graphql-php
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-68jq-c3rv-pcrr); published Apr 11, 2026; consulted 2026-12-20.
- **Affected:** <= 15.31.4. **Patched:** 15.31.5.
- **Actor / controlled input:** GraphQL caller; many repeated selections
- **Flow and mechanism:** OverlappingFieldsCanBeMerged performs pairwise checks with quadratic cost before resolver execution.
- **Documented impact:** CPU exhaustion.
- **Control / review recommendation:** Upgrade; cap tokens/field counts and budget validation.
- **Limits / relationships:** Depth or resolver ceiling may act too late.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-m4h2-mjfm-mp55 — WebSocket subscriptions bypass depth guard

- **Technology:** Mercurius / JS
- **Source:** [Maintainer security advisory](https://github.com/mercurius-js/mercurius/security/advisories/GHSA-m4h2-mjfm-mp55); published Mar 6, 2026; consulted 2026-12-20.
- **Affected:** < 16.8.0. **Patched:** >= 16.8.0.
- **Actor / controlled input:** Remote GraphQL WebSocket client; nested subscription
- **Flow and mechanism:** HTTP query depth check not invoked for subscription transport.
- **Documented impact:** Excess work with recursive schemas.
- **Control / review recommendation:** Upgrade; enforce depth, amount and cost across protocols.
- **Limits / relationships:** Requires subscription-enabled schema and reachable deep selections.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2024-43414 — Complex query can hang planner

- **Technology:** Apollo Gateway/Query Planner/Router
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-fmj9-77q8-g6c4); published Aug 27, 2024; consulted 2026-12-20.
- **Affected:** Planner/Gateway >=2.0.0 <2.8.5; Router <1.52.1. **Patched:** 2.8.5; Router 1.52.1.
- **Actor / controlled input:** GraphQL query caller with sufficiently complex selection
- **Flow and mechanism:** Shared federation query planner can loop before execution.
- **Documented impact:** CPU occupation and service failure.
- **Control / review recommendation:** Upgrade; bound planning and query size/structure.
- **Limits / relationships:** Gateway/Router affected through same component, count once.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-49209 — Batch action fan-out

- **Technology:** Symfony UX Live Component
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-mm82-c99c-h2cf); published May 29, 2026; consulted 2026-12-20.
- **Affected:** >= 2.5.0, < 2.36.0; >= 3.0.0, < 3.1.0. **Patched:** 2.36.0; 3.1.0.
- **Actor / controlled input:** Authenticated Live Component client; actions array
- **Flow and mechanism:** Every action triggers full HttpKernel subrequest; no count limit before dispatch.
- **Documented impact:** CPU, memory and DB connections consumed by single request.
- **Control / review recommendation:** Upgrade; cap before launch (fix 50), split intended batches and preserve aggregate budgets.
- **Limits / relationships:** Per-request limiter does not price nested actions.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-34756 — Unbounded requested sample count before scheduling

- **Technology:** vLLM / Python service
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-3mwp-wvh9-7528); published Apr 3, 2026; consulted 2026-12-20.
- **Affected:** >= 0.1.0, < 0.19.0. **Patched:** 0.19.0.
- **Actor / controlled input:** Unauthenticated OpenAI-compatible API caller; requested completions n
- **Flow and mechanism:** Lower-only integer check allows excessive request object copies before scheduler budget.
- **Documented impact:** CPU block and heap OOM.
- **Control / review recommendation:** Upgrade; cap n before allocation/queue and weight work by count.
- **Limits / relationships:** Adjacent runtime; useful for costly downstream APIs.
- **Evidence:** Advisory text consulted; no local reproduction.
