# Advisory-derived patterns for local review

Source-consulted examples, not exploit reports from reviewed projects. Consulted 2026-12-20. Each case is paraphrased; use source behavior as a hypothesis and verify actual affected implementation/consumer. No exploit reproduction.

| Pattern and attributed evidence | Apply and limit |
|---|---|
| [Symfony YAML CVE-2026-45304](https://github.com/advisories/GHSA-4qpc-3hr4-r2p4), branches fixed 5.4.52/6.4.40/7.4.12/8.0.12: aliases of collections can expand exponentially during resolution. | Count expanded nodes and references, not source length or depth alone. Requires untrusted YAML reaching parser. |
| [file-type CVE-2026-32630](https://github.com/advisories/GHSA-j47w-4g3g-c36v), fixed 21.3.2: known-size ZIP detection paths missed inflation cap used for stream input. | Inspect all adapters and type sniffing before normal upload/parse limits. Detect-only is not safe by definition. |
| [Undici CVE-2026-22036](https://github.com/advisories/GHSA-g9mf-h72j-4rw9), fixed 6.23.0/7.18.2, stage-chain unbounded; [CVE-2026-84890](https://github.com/advisories/GHSA-3xpg-4rpp-hhhm), fixed 7.29.1/8.10.2, output bytes unbounded despite layer ceiling. | Two distinct budgets; actual automatic decompression stage may precede application handler. Relevant interceptor/peer path required. |
| [Dompdf CVE-2026-59941](https://github.com/advisories/GHSA-8hg6-c449-896m), fixed 3.1.6: declared BMP pixel dimensions drive GD native allocation during rendering. | Validate checked dimensions before decoding; layout size/file byte limit not sufficient. Host allocator/isolation matters. |
| [PhpSpreadsheet CVE-2026-59933](https://github.com/advisories/GHSA-xh5m-36r6-47m3), fixes 5.8.1/3.10.7/2.4.7/2.1.18/1.30.6: OLE sector walk can cycle during reader detection. | Verify visited states, progress/iteration bounds even in preflight. Requires untrusted XLS/OLE. |
| [minimatch CVE-2026-27903](https://github.com/advisories/GHSA-7r86-cg39-jmmj), main 10.x fixed 10.2.3: suffix exploration for separated globstars repeats states on rejection. [path-to-regexp CVE-2026-4867](https://github.com/advisories/GHSA-37ch-88jc-xwx2), fixed 0.1.13: overlapping fixed route parameter captures cause expensive rejection. | Distinguish algorithm recursion from actual regex matching, dynamic pattern from fixed pattern fed hostile subject; prove affected pattern and engine. |
| [Parse Server CVE-2026-30946](https://github.com/advisories/GHSA-cmj3-wx7h-ffvg), fixed 8.6.15/9.5.2-alpha.2 by configurable complexity controls; later 8.6.46/9.6.0-alpha.22 disabled new defaults for compatibility. | Inspect actual config, bypass roles, includes/depth/fields and DB; package version alone does not imply enforcement. |
| [Symfony UX Live Component CVE-2026-49209](https://github.com/advisories/GHSA-mm82-c99c-h2cf), fixes 2.36.0/3.1.0 bound actions to 50 before subrequests. | Batch item can invoke full kernel and DB; count child work before dispatch. Not a universal safe count, authenticated precondition. |
| [d9 GHSA-8fq9-3c25-x53p](https://github.com/advisories/GHSA-8fq9-3c25-x53p), fixes @wbce-d9/api 12.9.2, directus9 12.0.30: validation rules mutated per item cause quadratic work and hold DB connections. | Inspect shared mutable state in batches, connection duration, cleanup, not only query count. Requires permitted batch write. |
| [AshOban GHSA-94p7-498r-mrhp](https://github.com/ash-project/ash_oban/security/advisories/GHSA-94p7-498r-mrhp), fixed 0.8.14: atomic final-attempt handler catches on_error failure and re-enters same clause without advancing attempt. | A retry ceiling is ineffective if cleanup re-enters or starts new job; trace trigger and permanent error. |
| [Engine.IO CVE-2026-59725](https://github.com/advisories/GHSA-r635-g3xr-vw7x), fixed 6.6.7: malformed polling POST error can leave response/connection open. | Check release on abnormal exit, not good path alone, and active/time/budget at relevant scope. |
| [Fastify accepts serializer CVE-2026-7768](https://github.com/advisories/GHSA-qxhc-wx3p-2wmg), fixed 6.0.4 with bounded LRU: distinct Accept variants persisted without cap. | Count cache keys across process lifetime; per-request bytes insufficient. |
| [PHP temp file GHSA-626f-5vcj-8h2p](https://github.com/php/php-src/security/advisories/GHSA-626f-5vcj-8h2p), fixes 8.2.37/8.3.38/8.4.29/8.5.14/8.6.1: startup abort could strand buffered body/upload files created before script. | Worker replacement and app cleanup cannot necessarily recover pre-startup disk state; inspect SAPI, temp storage and admission. |
| [WPGraphQL CVE-2026-119701](https://github.com/wp-graphql/wp-graphql/security/advisories/GHSA-f5f8-v768-93c8), fixed 2.24.1: aliases invoke reset email repeatedly without counting as HTTP batch entries. Provider quota and legitimate reset availability affected. | Charge paid actions, not HTTP batch items. Cross-request actor/destination/global policy still needed. |
| [Budibase CVE-2026-25043](https://github.com/Budibase/budibase/security/advisories/GHSA-277c-prw2-rqgh), fixed 3.23.25: no effective abuse prevention on public reset email action. | Prove provider invocation and actor ability to repeat; actual provider spend depends on contract. |

Dart/Flutter-specific confirmed public cases are underrepresented in the research; local [framework notes](frameworks.md) and [offline source notes](offline-sources.md) support runtime-specific review without presenting synthetic examples as CVEs.

### 2026-12-22 follow-up

- Vaadin Flow [CVE-2026-149638](https://github.com/vaadin/flow/security/advisories/GHSA-g2p2-75pc-2pm6): compare limits on multipart versus raw-body handlers and confirm effective caps for every admitted representation. See [local evidence and versions](offline-sources.md#vaadin-flow-upload-bounds-limited-to-multipart-parsing-cve-2026-149638). Not a claim that every Vaadin upload is exposed.

### 2026-12-29 follow-up

- Apache HttpComponents Core [CVE-2026-137904](https://seclists.org/oss-sec/2026/q4/1367): meter peer-caused terminal work even when generated by the server, not just explicit peer resets. Verify occupancy versus repeated processing; [offline details](offline-sources.md#httpcomponents-peer-induced-reset-accounting).
- node-forge [GHSA-6jp5-wpxx-g65c](https://github.com/digitalbazaar/forge/security/advisories/GHSA-6jp5-wpxx-g65c): per-key caps and correct certificate verification may still leave cumulative untrusted chain and name-constraint work; [offline details](offline-sources.md#forge-certificate-chain-work).

### 2026-12-31 follow-up

- [Pangolin CVE-2026-162461](https://github.com/fosrl/pangolin/security/advisories/GHSA-mccc-mm6f-2449): a numeric label path segment determines dense padding during reconstruction before schema validation. Bound index grammar and allocation/work at path expansion, not just encoded count or post-construction schema. Distinguish dense allocation from sparse-entry storage and later range work. [Offline details](offline-sources.md#pangolin-numeric-path-expansion).
