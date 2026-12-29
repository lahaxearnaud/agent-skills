# complexity and progress — reviewed public reports

Initially consulted 2026-12-20; updated 2026-12-29. Source-attributed paraphrases, not reproduced. Versions are historical advisory boundaries, not a recommendation to deploy the minimum fixed version. Actor/impact depends on the consuming application.

## CVE-2026-45305 — Backtracking during preprocessing

- **Technology:** Symfony YAML / PHP
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-9frc-8383-795m); published May 20, 2026; consulted 2026-12-20.
- **Affected:** <5.4.52; >=6 <6.4.40; >=7 <7.4.12; >=8 <8.0.12. **Patched:** 5.4.52, 6.4.40, 7.4.12, 8.0.12.
- **Actor / controlled input:** Untrusted YAML directive/comment/marker line
- **Flow and mechanism:** Overlapping cleanup quantifiers repeatedly scan failing match.
- **Documented impact:** Parser CPU stalls before parsing.
- **Control / review recommendation:** Upgrade; unambiguous patterns, bound lines early.
- **Limits / relationships:** Not every regex or YAML app affected.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-c2p3-7m5p-cv8x — Unbounded recursive parse

- **Technology:** Symfony YAML / PHP
- **Source:** [Maintainer security advisory](https://github.com/symfony/symfony/security/advisories/GHSA-c2p3-7m5p-cv8x); published May 20, 2026; consulted 2026-12-20.
- **Affected:** <5.4.52; >=6 <6.4.40; >=7 <7.4.12; >=8 <8.0.12. **Patched:** 5.4.52, 6.4.40, 7.4.12, 8.0.12.
- **Actor / controlled input:** Untrusted nested mappings/sequences
- **Flow and mechanism:** Block and inline parser recurse without nesting counter.
- **Documented impact:** Stack or memory exhaustion.
- **Control / review recommendation:** Upgrade; enforce maxNestingLevel before all recursive descent.
- **Limits / relationships:** Later lexer bypass is separate stage GHSA-2v3c-qxhr-7vpv.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-2v3c-qxhr-7vpv — Inline lexer bypasses parser depth guard

- **Technology:** Symfony YAML / PHP
- **Source:** [Maintainer security advisory](https://github.com/symfony/symfony/security/advisories/GHSA-2v3c-qxhr-7vpv); published Oct 15, 2026; consulted 2026-12-20.
- **Affected:** <5.4.54; >=6 <6.4.45; >=7 <7.4.18; >=8 <8.1.6. **Patched:** 5.4.54, 6.4.45, 7.4.18, 8.1.6.
- **Actor / controlled input:** Untrusted deeply nested inline collections
- **Flow and mechanism:** Recursive lexing occurs outside parser depth counter.
- **Documented impact:** PHP process crash or fatal request error depending on stack configuration.
- **Control / review recommendation:** Upgrade; enforce depth in lexing and parsing.
- **Limits / relationships:** Related earlier parser flaw GHSA-c2p3-7m5p-cv8x.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-hwfg-qwvh-2wfx — Repeated parse/copy and quadratic preprocessing

- **Technology:** Symfony YAML / PHP
- **Source:** [Maintainer security advisory](https://github.com/symfony/symfony/security/advisories/GHSA-hwfg-qwvh-2wfx); published Nov 4, 2026; consulted 2026-12-20.
- **Affected:** <5.4.56; >=6 <6.4.50; >=7 <7.4.23; >=8 <8.1.11. **Patched:** 5.4.56, 6.4.50, 7.4.23, 8.1.11.
- **Actor / controlled input:** Untrusted YAML, flow collections/whitespace; some MapRequestPayload routes
- **Flow and mechanism:** Embedded mappings reparse repeatedly; repeated space scans and suffix copies amplify work; grouped by advisory.
- **Documented impact:** CPU occupation and memory overhead.
- **Control / review recommendation:** Upgrade; parse embedded mappings once, avoid repeated copies/scans, restrict accepted payload formats.
- **Limits / relationships:** 7.4+ automatic format depends on installed component/config; 6.4 requires registered format; PCRE limit alone insufficient.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-40863 — Sparse SpreadsheetML row number drives iteration

- **Technology:** PhpSpreadsheet / PHP
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-84wq-86v6-x5j6); published Apr 28, 2026; consulted 2026-12-20.
- **Affected:** >= 4.0.0, <= 5.6.0; >= 3.3.0, <= 3.10.4; >= 2.2.0, <= 2.4.4; >= 2.0.0, <= 2.1.15; <= 1.30.3. **Patched:** 5.7.0; 3.10.5; 2.4.5; 2.1.16; 1.30.4.
- **Actor / controlled input:** Untrusted SpreadsheetML document with row index
- **Flow and mechanism:** XML reader accepts out-of-domain row number, widening highest row; downstream iterator walks sparse range.
- **Documented impact:** CPU exhaustion during row iteration.
- **Control / review recommendation:** Upgrade; validate index before updating maxima and cap iteration/cardinality.
- **Limits / relationships:** Load alone does not necessarily iterate; distinct XLSX reader sibling CVE-2026-40902.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-40902 — Sparse XLSX row dimension drives iteration

- **Technology:** PhpSpreadsheet / PHP
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-7c6m-4442-2x6m); published Apr 28, 2026; consulted 2026-12-20.
- **Affected:** 4.0–5.6.0; 3.3–3.10.4; 2.2–2.4.4; 2.0–2.1.15; <=1.30.3. **Patched:** 5.7.0, 3.10.5, 2.4.5, 2.1.16, 1.30.4.
- **Actor / controlled input:** Untrusted XLSX with declared dimensions
- **Flow and mechanism:** XLSX ColumnAndRowAttributes reader fails to validate row numbers; inflated highest row drives later iteration.
- **Documented impact:** Downstream CPU exhaustion.
- **Control / review recommendation:** Upgrade; validate index range and bound iterator.
- **Limits / relationships:** Separate code path from CVE-2026-40863; related family.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-59933 — OLE chain walk does not detect cycles

- **Technology:** PhpSpreadsheet / PHP
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-xh5m-36r6-47m3); published Jul 19, 2026; consulted 2026-12-20.
- **Affected:** >= 4.0.0, <= 5.8.0; >= 3.3.0, <= 3.10.6; >= 2.2.0, <= 2.4.6; >= 2.0.0, <= 2.1.17; <= 1.30.5. **Patched:** 5.8.1; 3.10.7; 2.4.7; 2.1.18; 1.30.6.
- **Actor / controlled input:** Untrusted XLS/OLE sector allocation metadata
- **Flow and mechanism:** OLERead::read in canRead/type detection repeatedly appends same sectors on cyclic metadata; no visited set or chain bound.
- **Documented impact:** Memory exhaustion during type detection or load.
- **Control / review recommendation:** Upgrade; validate offsets, visited sectors and file-derived max chain length.
- **Limits / relationships:** Magic and input byte limit do not make parsing safe.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-c2pc-g5qf-rfrf — Polynomial parser work

- **Technology:** league/commonmark / PHP
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-c2pc-g5qf-rfrf); published Dec 7, 2024; consulted 2026-12-20.
- **Affected:** < 2.6.0. **Patched:** 2.6.0.
- **Actor / controlled input:** Untrusted Markdown
- **Flow and mechanism:** Multiple parser paths incur polynomial cost on crafted valid/malformed structures.
- **Documented impact:** CPU or PHP-FPM occupation under parallel remote rendering.
- **Control / review recommendation:** Upgrade; cap input and parsed structures; isolate expensive work.
- **Limits / relationships:** Exact cost depends on extension configuration and request bounds.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-3q6v-r5mr-hxv8 — Repeated growing paragraph scans

- **Technology:** league/commonmark / PHP
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-3q6v-r5mr-hxv8); published Sep 21, 2026; consulted 2026-12-20.
- **Affected:** >= 2.0.0, <= 2.10.1. **Patched:** 2.10.2.
- **Actor / controlled input:** Untrusted Markdown with GFM table extension enabled
- **Flow and mechanism:** Table block detector rescans whole accumulated paragraph although only last line can be header.
- **Documented impact:** Quadratic CPU consumption.
- **Control / review recommendation:** Upgrade; inspect relevant final line only and cap line/paragraph bounds.
- **Limits / relationships:** Requires enabled extension and consuming route.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-53550 — Repeated merge aliases multiply work

- **Technology:** js-yaml / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-h67p-54hq-rp68); published May 31, 2026; consulted 2026-12-20.
- **Affected:** >= 4.0.0, <= 4.1.1; < 3.15.0. **Patched:** 4.2.0; 3.15.0.
- **Actor / controlled input:** Untrusted YAML merge sequence
- **Flow and mechanism:** Each alias performs repeated mapping merge, enabling quadratic parse cost.
- **Documented impact:** Synchronous Node worker/event loop blocked.
- **Control / review recommendation:** Upgrade; bound alias/merge work and avoid repeat traversal.
- **Limits / relationships:** Not necessarily memory expansion.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-33671 — Overlapping extglobs generate expensive match

- **Technology:** picomatch / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-c2c7-rcm5-vvqj); published Mar 23, 2026; consulted 2026-12-20.
- **Affected:** >= 4.0.0, < 4.0.4; >= 3.0.0, < 3.0.2; < 2.3.2. **Patched:** 4.0.4; 3.0.2; 2.3.2.
- **Actor / controlled input:** Untrusted glob patterns and matching inputs
- **Flow and mechanism:** Nested/overlapping alternatives compile to backtracking regexes with expensive failing matches.
- **Documented impact:** Event-loop blocking reported.
- **Control / review recommendation:** Upgrade; constrain grammar, pattern/subject lengths and matcher work.
- **Limits / relationships:** Trusted patterns not automatically exploitable.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2024-4067 — Brace parsing repeatedly backtracks

- **Technology:** micromatch / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-952p-6rrq-rcjv); published May 14, 2024; consulted 2026-12-20.
- **Affected:** < 4.0.8. **Patched:** 4.0.8.
- **Actor / controlled input:** Untrusted malformed glob brace patterns
- **Flow and mechanism:** Greedy internal regex in braces processing repeatedly backtracks when delimiter absent.
- **Documented impact:** Hang or slowdown as input grows.
- **Control / review recommendation:** Upgrade; safe pattern and early limit.
- **Limits / relationships:** Earlier partial patch did not fully close defect.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-26996 — Consecutive wildcard regex groups overlap

- **Technology:** minimatch / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-3ppc-4f35-3m26); published Feb 17, 2026; consulted 2026-12-20.
- **Affected:** >= 10.0.0, < 10.2.1; >= 9.0.0, < 9.0.6; >= 8.0.0, < 8.0.5; >= 7.0.0, < 7.4.7; >= 6.0.0, < 6.2.1; >= 5.0.0, < 5.1.7; >= 4.0.0, < 4.2.4; < 3.1.3. **Patched:** 10.2.1; 9.0.6; 8.0.5; 7.4.7; 6.2.1; 5.1.7; 4.2.4; 3.1.3.
- **Actor / controlled input:** Actor influences glob and matching path
- **Flow and mechanism:** Repeated wildcard groups explore alternative partitions on failed matches.
- **Documented impact:** CPU/event-loop blockage.
- **Control / review recommendation:** Upgrade; constrain pattern complexity and subject length.
- **Limits / relationships:** Different algorithm from CVE-2026-27903.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-27903 — Combinatorial globstar recursion

- **Technology:** minimatch / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-7r86-cg39-jmmj); published Feb 25, 2026; consulted 2026-12-20.
- **Affected:** >= 10.0.0, < 10.2.3; >= 9.0.0, < 9.0.7; >= 8.0.0, < 8.0.6; >= 7.0.0, < 7.4.8; >= 6.0.0, < 6.2.2; >= 5.0.0, < 5.1.8; >= 4.0.0, < 4.2.5; < 3.1.3. **Patched:** 10.2.3; 9.0.7; 8.0.6; 7.4.8; 6.2.2; 5.1.8; 4.2.5; 3.1.3.
- **Actor / controlled input:** Actor influences glob/path; separated globstar segments
- **Flow and mechanism:** matchOne recursively explores suffixes and repeats states without budget/memoization.
- **Documented impact:** CPU stall on rejecting match.
- **Control / review recommendation:** Upgrade; bound recursion and matcher state/work; restrict grammar.
- **Limits / relationships:** Separate from regex-engine CVE-2026-26996.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-4926 — Optional groups make regex construction grow

- **Technology:** path-to-regexp / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-j3q9-mxjg-w52f); published Mar 26, 2026; consulted 2026-12-20.
- **Affected:** >= 8.0.0, < 8.4.0. **Patched:** 8.4.0.
- **Actor / controlled input:** Untrusted route grammar dynamically compiled
- **Flow and mechanism:** Generated regex alternatives grow exponentially with sequential optional groups.
- **Documented impact:** Resource consumption during compilation.
- **Control / review recommendation:** Upgrade; cap optional groups and avoid user-controlled route grammar.
- **Limits / relationships:** Constant route compilation may be startup-only.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-4867 — Multiple route parameters allow backtracking

- **Technology:** path-to-regexp / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-37ch-88jc-xwx2); published Mar 26, 2026; consulted 2026-12-20.
- **Affected:** < 0.1.13. **Patched:** 0.1.13.
- **Actor / controlled input:** Remote request path against affected route definition
- **Flow and mechanism:** Overlapping capture groups for three or more params in one segment admit many partitions.
- **Documented impact:** CPU exhaustion in route matcher.
- **Control / review recommendation:** Upgrade or use nonoverlapping parameter expressions; early URL limit.
- **Limits / relationships:** Even fixed affected route can be fed by attacker; previous two-param fix insufficient.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-137201 — Quadratic range normalization

- **Technology:** node-semver / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-rfgr-cjwv-66j6); published Dec 15, 2026; consulted 2026-12-20.
- **Affected:** < 5.7.3; >= 6.0.0, < 6.3.2; >= 7.0.0, < 7.8.6. **Patched:** 5.7.3; 6.3.2; 7.8.6.
- **Actor / controlled input:** Untrusted version range string
- **Flow and mechanism:** Synchronous range parser repeatedly processes long range prefixes.
- **Documented impact:** Event-loop blockage in source measurements.
- **Control / review recommendation:** Upgrade; enforce range grammar and length upfront.
- **Limits / relationships:** Individual version parsing/comparing unaffected by specific range bug.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-63460 — Untrusted regex filter evaluated synchronously

- **Technology:** Vendure / Node SQLite
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-jgm3-qmp2-c4p7); published Jul 1, 2026; consulted 2026-12-20.
- **Affected:** <= 3.6.4. **Patched:** 3.6.5.
- **Actor / controlled input:** Unauthenticated Shop GraphQL caller; regex filter with SQLite driver
- **Flow and mechanism:** User-controlled pattern evaluated by JS regex engine inside synchronous SQLite UDF.
- **Documented impact:** Full Node event-loop blockage.
- **Control / review recommendation:** Upgrade; restrict grammar, work and candidate rows.
- **Limits / relationships:** PostgreSQL/MySQL drivers not affected by this specific case.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-6jp5-wpxx-g65c — Cumulative untrusted certificate chain verification work

- **Technology:** node-forge / JavaScript
- **Source:** [Maintainer security advisory](https://github.com/digitalbazaar/forge/security/advisories/GHSA-6jp5-wpxx-g65c); published 2026-12-27; consulted 2026-12-29.
- **Affected:** <1.5.0. **Patched:** 1.5.0.
- **Actor / controlled input:** Peer or application caller supplying untrusted certificate chain; TLS server client validation enabled if that server path is used.
- **Flow and mechanism:** Per-key limits do not bound number or cumulative cost of pre-trust signature checks; name-constraint pair count omitted structured directory attribute length.
- **Documented impact:** Maintainer reports event-loop/page blockage even though certificate validation returns correct result.
- **Control / review recommendation:** Upgrade; bound chain bytes/count, parsed key dimensions, cumulative verification and structured name-comparison work before/during expensive processing; bound shared admission.
- **Limits / relationships:** Verify actual provider, trusted input provenance and execution context. No claim of signature bypass or measured CPU.
- **Evidence:** Maintainer's mechanism, ranges, conditions and mitigation consulted; no reproduction.
