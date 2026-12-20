# Processing, expansion and complexity

## Resource accounting by stage

| Stage | Dimensions to inspect | Appropriate bounds and common non-equivalences |
|---|---|---|
| HTTP decoding / base64 | wire bytes, headers, encoded and decoded bytes, chunks, coding layers | cap input before read-all; enforce actual decoded output during incremental decode. Content-Length may be missing, compressed, forged or stale; base64's overhead is not a bound on subsequent decompression. |
| Compression / archives | compressed bytes, number of layers/members, cumulative decoded bytes, per-member bytes, paths, files/inodes, ratio, time | interrupt during expansion; verify actual counters before write/allocation and use checked arithmetic. A compression ratio cap alone allows large absolute outputs; a per-member/chunk cap misses cumulative work. Inspect nesting and metadata lying about size. Keep traversal separate. |
| JSON/XML/YAML | byte length, tokens/nodes, container depth **and width**, aliases/entities, repeated keys, validation errors | cap before lexing/parse where possible; enforce depth and total nodes/expansion inside parser; disable unneeded formats/entity expansion; reject errors terminally. A post-parse check may limit downstream consumer but not parse cost. A depth cap cannot limit wide lists or repeated aliases. |
| Image/PDF/spreadsheet | declared dimensions, checked pixel product, frames/pages, DPI, decompressed channels, sparse row indices, graph/sector links, embedded attachments | validate dimensions and count before expensive decoding; use bounded library options or isolated worker with memory/time/disk cap; cap rendered output. Tiny file or rendered CSS size does not bound decoded pixels. A type probe can decode data before upload validation. |
| Serialized responses and error reporting | total rows/items, per-item bytes, fan-out/relations, trace/error count, log expansion | bound before materializing; stream with backpressure and total output budget; cap validation errors, repeated trace/context interpolation, response/log sizes; avoid retry/secondary failure loops. |

Consider malformed and valid high-cost inputs; when bounds checked late, identify exact prior work. Avoid generating test bombs or patterns to measure. If library limits are unknown, inspect installed API/source/version or leave candidate.

## Algorithmic work

1. Identify fixed vs dynamic pattern, engine, subject source/length, compile/match stage, rejection/alternate matches, number of times invoked, and control of each. Nested quantifiers, overlapping alternatives, wildcards, ambiguous delimiters and repeated scans are indicators; prove actual ambiguity and failing path or use source-backed case. A regex label/heuristic alone is not proof. Literal escaped search or bounded deterministic validation may be safe; an escaped pattern does not by itself cap subject length or loop count.
2. Follow nested loops, repeated scans/copies, repeated tree walks, recursion and graph/cycle traversal. Check progress invariant (consumed input, strictly increasing bounded index, visited set), max depth/work, memoization and overflow. A fixed outer bound or data-independent small collection can make N*M work harmless; a depth guard does not cap branching. Distinguish allocation driven by declared capacity from iteration over actual data.
3. Check batch cardinality, queue execution and downstream loops independently of local algorithm. Asynchronous tasks hide latency from caller but still consume capacity; offloading CPU does not cap cost. Node synchronous operations can stall an event loop; worker pool offload has finite queue/concurrency. PHP PCRE match/backtrack limits may apply per match, not whole workload; check failures and repeated calls.
4. Distinguish structural growth from deployment impact. For a standard implemented safe linear matcher/limited source, no ReDoS finding merely because regex exists. For recursion through opaque provider with unknown guards, candidate and identify next code check. Record a supported asymptotic relationship only where code or primary contract demonstrates it. Do not estimate throughput, time, attack volume or memory without measurement supplied by user.

Read [offline sources](offline-sources.md) for documented PHP/Node/Dart behavior; [case patterns](case-patterns.md) gives real-world mechanisms.
