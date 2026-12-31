# Application resource exhaustion corpus

Research snapshot: 2026-12-20, updated 2026-12-31. **54 distinct source-consulted public vulnerability reports**. Scope: application-level CPU, memory, disk, connection, worker, query, queue, shared-state and service-cost abuse. Priority PHP/Symfony, Node/JS/Vue, Flutter native/Web where evidence exists. Research by family via public maintainer notices, GitHub Reviewed advisory pages and vendor notices; read version, description, impact and correction (not titles alone). No target requests, code execution, stress tests, copied payloads or local exploit reproduction.

| Family | Cases | Notes |
|---|---:|---|
| expansion and allocation | 14 | [Case notes](cases/expansion-and-allocation.md) |
| complexity and progress | 19 | [Case notes](cases/complexity-and-progress.md) |
| query and batch | 8 | [Case notes](cases/query-and-batch.md) |
| shared resources and lifecycle | 10 | [Case notes](cases/shared-resources-and-lifecycle.md) |
| quotas and paid effects | 3 | [Case notes](cases/quotas-and-paid-effects.md) |

**Evidence classes:** 34 GitHub Reviewed advisory; 16 Maintainer security advisory; 4 Vendor security notice. See [structured index](cases.json) for exact source URLs, dates, affected/fixed ranges, actor/controlled dimension, flow/sink, mechanism, attributed impact, controls and limits. Source date is the advisory publication date where shown, not necessarily CVE assignment. Fix versions are per inspected advisory, not a current upgrade floor across all defects. Use newest supported patched line in a reviewed application; verify local dependency/API/configuration and actual path.

## Synthesis (reviewer inference)

- Bounds must act at the expensive representation: encoded bytes, decoded bytes, pixels, recursion depth, expanded nodes, item count, total iterations, and time are different units. Also inspect detection, lexing, validation, exceptions and cleanup, which can run before normal policy checks.
- Small inputs can create disproportionately many operations; repeated requests can accumulate long-lived cache keys, log output, orphaned temporary files, sockets and queued work. Neither fixed per-request size nor per-user limiter proves an aggregate budget.
- Safe design binds query amount, width/depth, batch fan-out and concurrency to server-side actor/global budgets. Query planning and validation may precede any resolver limit. A page limit does not bound skipped rows, joins, aggregates, hydration or all-in-memory serialization.
- Count identity/recipient/tenant/provider actions, not merely HTTP requests; charge before dispatch/side effect, with atomic shared accounting where needed. An email/SMS cost claim must distinguish reported provider/mailing quota exposure from unverified pricing or spend.
- Distinguish application-level amplification from ordinary resource usage and infrastructure DDoS. Recognize remote client-only freeze separately from server outage. Missing proxy/runtime/worker topology or versions leave unknowns, not presumed protections or presumed compromise.

## Deduplication and gaps

One case per distinct mechanism/path in a published advisory; combined reports counted once (Apollo shared planner across packages; Vue SSR two arms of same advisory; Directus health-check and authenticated relational alias amplification grouped by shared missing resolver deduplication/cost controls). Separate PhpSpreadsheet XML and XLSX readers have distinct entry paths/fixes despite similar sparse-index error. Later Symfony lexer bypass differs from parser-depth guard, and Undici stage limit differs from expanded byte/fragment limit. Adjacent Strapi brute-force throttling, upload traversal, proxy DDoS and performance issues without verified security context remain separate in [leads](leads.md).

Direct public evidence for Dart/Flutter-specific application DoS, Symfony Messenger retry abuse and Doctrine ORM export/pagination is limited; framework documentation and synthetic scenarios cover their contracts and patterns, not additional confirmed incidents. Cost cases are centered on mail/provider quota; SMS/cost-budget patterns derive from OWASP API4 and tests, not fabricated SMS reports. Some reports involve other runtimes where the mechanism transfers, not evidence that PHP/Dart exhibit the identical bug. The corpus is not exhaustive and no benchmark/incident replication was performed. See [skill](../../../skills/security/resource-exhaustion-static-review/SKILL.md), [maintenance](../../../maintenance/security/resource-exhaustion-static-review/update-prompt.md) and [evaluation](../../../maintenance/security/resource-exhaustion-static-review/evaluation.md).

The December 27 follow-up adds CVE-2026-160091 (DailyTxT), published December 26 with a December 15 maintainer notice and a consulted patch. The resource cost comes from untrusted verifier metadata, not compressed file size; checking an incorrect password only after derivation is too late. One advisory and its CVE/GHSA aliases count once. See [case note](cases/expansion-and-allocation.md#cve-2026-160091--imported-verifier-parameters-control-kdf-cost) and [synthetic scenarios](../../../maintenance/security/daily-review-2026-12-27-scenarios.md).

The 2026-12-29 update adds CVE-2026-137904 (peer-attributable local reset accounting) and GHSA-6jp5-wpxx-g65c (cumulative untrusted certificate verification and name-constraint work). See [synthetic scenarios](../../../maintenance/security/daily-review-2026-12-29-scenarios.md). No workload reproduced.

The 2026-12-31 update adds CVE-2026-162461 (Pangolin): compact numeric path metadata drives dense array padding before blueprint validation; distinct from later sparse-range traversal already in the corpus. Maintainer and CNA descriptions and linked fix diff were read; no workload reproduced. See [synthetic scenarios](../../../maintenance/security/daily-review-2026-12-31-scenarios.md).
