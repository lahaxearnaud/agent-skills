# Report structure and boundary checks

## Findings

Use requested language. For every established weakness or candidate specify:

- **Title / verdict:** established statically, incomplete candidate, or not established for examined path. State resource and scope (server, one client, shared cache/DB, provider quota, disk, etc.); optional plausible CWE only when mechanism fits.
- **Actor and prerequisites:** authentication, route, upstream, data permissions, job producer and runtime/version; repeated/concurrent actor ability where needed. Separate unknown deployment facts.
- **Evidence chain:** cite `file:line` for entry and controlled dimension, unit, transformation, expensive allocation/operation or retained resource, guard and its position, resource owner and release. Include intermediate producer/worker/downstream paths. Explain what happens before vs after limit. Do not include malicious payloads or executable reproducers.
- **Growth and bounds:** show formula/relationship only supported by source (input size, expanded/cumulative size, nested iterations, related data, query fan-out, work × attempts, keys × lifetime, waiting connection time). Specify proven effective caps, their scope, or missing/bypassed checks. Avoid arbitrary thresholds and performance numbers.
- **Impact:** what source establishes and what needs topology/provider contract/data/measured runtime. No claimed outage, billing amount, CVSS or real exploit without evidence. A resource leak can justify structural finding without proof of fleet saturation; report that distinction.
- **Correction:** earliest practical enforceable boundary and cumulative units, actor+global budgets, checked cardinality, safe algorithm, deadlines with cancellation, terminal failures, release/eviction and relevant tests for guard effectiveness. Do not require target execution in this review.
- **Coverage gaps:** missing wrapper/config/runtime, data model/index, producer, queue policy, provider pricing/identity, upstream limits. If no findings, state reviewed paths/limits and remaining unknowns, not absence of all risk.

## Decision examples

| Observation | Supported decision |
|---|---|
| Input compressed bytes capped; unbounded output accumulated, consumed by reachable route | Established missing decoded-output budget; process-wide exhaustion conditional on limits. |
| Decoder has verified cumulative byte cap, nesting/collection/CPU and concurrency policies, terminal reject | No exhaustion established for that mechanism/path; do not report presence of compression. |
| Hard cap enforced only after parsing huge structure | Downstream work may be bounded; inspect/establish parse/allocation cost separately. |
| Fixed regex with proven linear implementation and small bounded input, no amplification | Not established; regex itself is not evidence. |
| Dynamic regex provider unknown engine or subject; no bound visible in excerpt | Candidate; inspect provider and accepting path. |
| Page size clamped but offset unbounded and DB query actually skips/aggregates many rows | Report supported cost dimension if actor/data cardinality established; otherwise candidate, not a speculative SQL execution plan. |
| Bounded export uses cursor, bounded total rows, driver buffering policy and deadline | No finding for covered export budget; streaming alone would not prove it. |
| Retry count set on transport but handler dispatches fresh job on every failure, actor can trigger permanent failure | Established unbounded retry path; quantify only supported execution relation, not assumed outage. |
| Per-IP limiter counts HTTP calls but one request fans out N paid operations | Show call-level budget gap; not proof of charge amount; distinguish destination limits. |
| One local user's cosmetic list is generated from trusted fixed inputs and virtualization | No remotely induced resource issue established. |
| Untrusted partner response freezes a consumer isolate, no server request amplification | Established local/client availability concern only if actor and path evidenced; no server outage. |
| Provider or proxy unknown, only presence of a slow callback is known | Candidate; request source of guards/reachability/resource contract, no conclusion from missing config alone. |
