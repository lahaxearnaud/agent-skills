# expansion and allocation — reviewed public reports

Consulted 2026-12-20. Source-attributed paraphrases, not reproduced. Versions are historical advisory boundaries, not a recommendation to deploy the minimum fixed version. Actor/impact depends on the consuming application.

## CVE-2026-45304 — Alias expansion multiplies collection size

- **Technology:** Symfony YAML / PHP
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-4qpc-3hr4-r2p4); published May 20, 2026; consulted 2026-12-20.
- **Affected:** <5.4.52; >=6 <6.4.40; >=7 <7.4.12; >=8 <8.0.12. **Patched:** 5.4.52, 6.4.40, 7.4.12, 8.0.12.
- **Actor / controlled input:** Untrusted YAML with nested aliased collections
- **Flow and mechanism:** Alias resolution recursively materializes referenced collections without cumulative expansion control.
- **Documented impact:** Parser memory exhaustion.
- **Control / review recommendation:** Upgrade; cap expanded nodes and bytes before allocation rather than only source bytes.
- **Limits / relationships:** Requires app exposing YAML parsing.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-1526 — WebSocket decompression buffers output

- **Technology:** Undici / Node
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-vrm6-8vpv-qv8q); published Mar 12, 2026; consulted 2026-12-20.
- **Affected:** < 6.24.0; >= 7.0.0, < 7.24.0. **Patched:** 6.24.0; 7.24.0.
- **Actor / controlled input:** Hostile or compromised WebSocket peer; negotiated compression
- **Flow and mechanism:** PerMessageDeflate.decompress accumulates inflated chunks then concatenates them without total output ceiling.
- **Documented impact:** Consumer memory exhaustion or unresponsiveness; external buffers can escape V8 heap budget.
- **Control / review recommendation:** Upgrade; enforce output limit inside decompressor before message delivery.
- **Limits / relationships:** No callback-level workaround per advisory.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-84890 — HTTP response decompressor lacks byte ceiling

- **Technology:** Undici / Node
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-3xpg-4rpp-hhhm); published Sep 4, 2026; consulted 2026-12-20.
- **Affected:** >= 7.15.0, < 7.29.1; >= 8.0.0, < 8.10.2. **Patched:** 7.29.1; 8.10.2.
- **Actor / controlled input:** Untrusted upstream HTTP response with compression
- **Flow and mechanism:** Interceptor caps encoding layers but not inflated output bytes.
- **Documented impact:** Node process may crash or become unresponsive.
- **Control / review recommendation:** Upgrade, configure conservative maxSize; prior to fix avoid interceptor or use bounded implementation.
- **Limits / relationships:** Separate from CVE-2026-22036, which concerns number of stages.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-22036 — Unbounded HTTP encoding chain

- **Technology:** Undici / Node
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-g9mf-h72j-4rw9); published Jan 14, 2026; consulted 2026-12-20.
- **Affected:** >= 7.0.0, < 7.18.2; < 6.23.0. **Patched:** 7.18.2; 6.23.0.
- **Actor / controlled input:** Untrusted HTTP peer; response Content-Encoding list
- **Flow and mechanism:** Each declared encoding creates another decompression stage; header length is not a suitable stage count.
- **Documented impact:** CPU and memory use in consumer.
- **Control / review recommendation:** Upgrade or constrain encoding-chain length before setup; cap output separately.
- **Limits / relationships:** Related to but distinct from CVE-2026-84890 (bytes despite bounded chain).
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-32630 — ZIP probing bypasses inflated-size guard

- **Technology:** file-type / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-j47w-4g3g-c36v); published Mar 13, 2026; consulted 2026-12-20.
- **Affected:** >= 20.0.0, <= 21.3.1. **Patched:** 21.3.2.
- **Actor / controlled input:** Untrusted ZIP used for format detection
- **Flow and mechanism:** Known-size buffer/blob/file path lacks inflate cap applied to streaming detection.
- **Documented impact:** Memory pressure, slowdown/crash during probing.
- **Control / review recommendation:** Upgrade; cap decoded probe size for all entry modes.
- **Limits / relationships:** No extraction required; not all detection paths affected.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-23hp-3jrh-7fpw — Unbounded archive output and entry count

- **Technology:** node-tar / Node
- **Source:** [Maintainer security advisory](https://github.com/isaacs/node-tar/security/advisories/GHSA-23hp-3jrh-7fpw); published Jun 27, 2026; consulted 2026-12-20.
- **Affected:** <= 7.5.18. **Patched:** 7.5.19.
- **Actor / controlled input:** Supplier of compressed tar to parser/extractor
- **Flow and mechanism:** No cumulative decompressed-volume or entry ceiling.
- **Documented impact:** Disk and CPU exhaustion.
- **Control / review recommendation:** Upgrade; impose total decoded bytes, members and disk budgets before extraction.
- **Limits / relationships:** Requires app processing untrusted archive.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2025-59472 — PPR resume state unbounded body and inflation

- **Technology:** Next.js / Node
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-5f7q-jpqc-wp7h); published Jan 26, 2026; consulted 2026-12-20.
- **Affected:** 16.0.0-beta.0–<16.1.5; affected 15.x canary builds enumerated in advisory. **Patched:** 16.1.5, 15.6.0-canary.61.
- **Actor / controlled input:** Unauthenticated remote request to PPR minimal-mode endpoint
- **Flow and mechanism:** Body is aggregated and state inflated without output budget.
- **Documented impact:** Server process may exhaust memory.
- **Control / review recommendation:** Upgrade; limit input and decoded output; restrict internal-only resume path.
- **Limits / relationships:** Specific PPR/minimal-mode configuration; separate from deadlock CVE-2026-44579.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-26278 — Repeated XML entity references multiply work

- **Technology:** fast-xml-parser / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-jmr7-xgp7-cmfj); published Feb 14, 2026; consulted 2026-12-20.
- **Affected:** >= 4.1.3, < 4.5.4; >= 5.0.0, < 5.3.6. **Patched:** 4.5.4; 5.3.6.
- **Actor / controlled input:** Untrusted XML with DOCTYPE references
- **Flow and mechanism:** Blocking nested entity definitions did not cap repeated references in document body.
- **Documented impact:** Parser CPU stall and service unavailability.
- **Control / review recommendation:** Upgrade; cap total expansion or disable unnecessary DTD/entity processing.
- **Limits / relationships:** Recursive definitions are not required.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-9675 — Frame validation misses cumulative message

- **Technology:** Undici / Node
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/ghsa-38rv-x7px-6hhq); published Jun 17, 2026; consulted 2026-12-20.
- **Affected:** >= 8.0.0, < 8.5.0. **Patched:** 8.5.0.
- **Actor / controlled input:** Malicious/compromised WebSocket peer; fragmented uncompressed message
- **Flow and mechanism:** Per-frame size cap does not count cumulative fragment bytes.
- **Documented impact:** Client-process memory exhaustion.
- **Control / review recommendation:** Upgrade; cumulative message byte/count/lifetime budgets.
- **Limits / relationships:** Distinct from compressed-frame flaw CVE-2026-1526.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-59941 — Declared bitmap dimensions drive allocation

- **Technology:** Dompdf / PHP GD
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-8hg6-c449-896m); published Jul 20, 2026; consulted 2026-12-20.
- **Affected:** <3.1.6. **Patched:** 3.1.6.
- **Actor / controlled input:** Supplier of HTML/image rendered by service; BMP metadata
- **Flow and mechanism:** GD image decoding allocates according to declared pixel area independently of encoded length or CSS display size.
- **Documented impact:** Native memory/CPU use may stall or kill workers.
- **Control / review recommendation:** Upgrade; limit dimensions and pixel product before decode; isolate renderer.
- **Limits / relationships:** Depends on rendering route, GD and actual worker/cgroup caps.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-149636 — Denormalization error collection multiplies memory

- **Technology:** Symfony Serializer / HttpKernel
- **Source:** [Vendor security notice](https://symfony.com/blog/cve-2026-149636-malformed-payloads-exhaust-the-memory-while-the-serializer-collects-denormalization-errors); published December 16, 2026; consulted 2026-12-20.
- **Affected:** Serializer >=5.4 <5.4.59; 6.x <6.4.53; 7.x <7.4.27; 8.x <8.1.15; 8.2.x <8.2.2; HttpKernel from 6.3 in corresponding branches. **Patched:** 5.4.59 (Serializer), 6.4.53, 7.4.27, 8.1.15, 8.2.2.
- **Actor / controlled input:** Client of payload mapper or explicit collect-errors option; malformed list or nested DTO
- **Flow and mechanism:** Each invalid element creates exception with trace; ArrayDenormalizer list copies multiply memory; argument tracing affects growth.
- **Documented impact:** Source reports memory exhaustion with comparatively small invalid JSON.
- **Control / review recommendation:** Upgrade; cap collection and error counts before work, avoid copying traces, treat partial result as untrusted.
- **Limits / relationships:** Requires list/self-nesting type and error collection; before 6.3 only explicit callers.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-149638 — Upload limits enforced only by multipart parser

Consulted 2026-12-22: [Vaadin vendor notice](https://vaadin.com/security/cve-2026-149638) and [maintainer advisory GHSA-g2p2-75pc-2pm6](https://github.com/vaadin/flow/security/advisories/GHSA-g2p2-75pc-2pm6), published 2026-12-11; [reviewed entry](https://github.com/advisories/GHSA-g2p2-75pc-2pm6) updated 2026-12-22. The configured upload request/file/count ceilings applied in the multipart parser, not the alternative raw-body stream into `UploadHandler` or older `StreamReceiver`. An actor allowed to reach an upload view can influence the amount read; unauthenticated access depends on view permissions. Handler choice determines memory, disk or other storage consumption. Multiple requests can exhaust shared resources according to the maintainer; no local saturation measurement. Vaadin 25 changed the component's default to raw-body uploads; on earlier affected lines a server-accepted alternate representation remains reachable despite the UI's multipart default.

Affected Vaadin releases: 10.0.22–10.0.26, 14.9.7 onward on affected 14 lines, 22.1/22.2, 23.3.8 onward on affected 23 lines, 24/25 prior to branch fixes, and 25.4 prereleases through rc4. Fixed Vaadin versions: 14.14.12, 23.6.22, 24.4.31, 24.7.22, 24.9.28, 24.10.16, 25.3.10, 25.4.0-rc5; corresponding `flow-server` versions are 2.13.11, 23.6.19, 24.4.24, 24.7.23, 24.9.34, 24.10.20, 25.3.11, 25.4.0-rc5. Check the exact affected branch in the advisory; unsupported lines have no own fix. The notice distinguishes applications without configured limits (not affected by this specific bypass, not a general safety guarantee).

The maintainer recommends a body-wide proxy ceiling on the upload URL or a servlet filter that rejects or limits the stream. Servlet form limits (e.g. Tomcat `maxPostSize`) and Spring `spring.servlet.multipart.*` ordinarily do not cover non-form/raw bodies; verify actual runtime/version/config and all accepted content types. Forcing the browser component to send multipart is not server-side rejection. A body-wide maximum alone does not establish per-file/count, decoded-size, concurrent-work or cleanup guarantees.

**Review inference:** enforce the same policy across server-accepted request representations. Distinct from PHP startup temporary-file leakage; aliases CVE/GHSA count once. See the [structured index](../cases.json).

## CVE-2026-160091 — Imported verifier parameters control KDF cost

[DailyTxT maintainer advisory GHSA-mrcm-c9j8-8x3q](https://github.com/PhiTux/DailyTxT/security/advisories/GHSA-mrcm-c9j8-8x3q), published 2026-12-15, reporter Adam Palmer (CWA Security); [CVE record](https://github.com/advisories/GHSA-x669-f34v-8vxm) published 2026-12-26. Affected through 2.7.2, corrected 2.7.3; 2.7.2 tested by reporter. Consulted 2026-12-27, including [fix](https://github.com/PhiTux/DailyTxT/commit/f7562514d68381ad6a5c5484ce6ef5b069a3e42b).

An authenticated import accepts an encrypted backup whose user metadata holds password and recovery-code verifiers. The hash parser accepts cost parameters from that metadata; verification calls the memory-hard KDF before testing password equality. An incorrect password therefore does not prevent expensive work. The advisory reports process termination and persistent HTTP failure in the official container where nginx, not the backend, is PID 1. This is a reported topology-specific availability effect, not a general claim about containers or password compromise.

Patch read: validates algorithm/version and cost parameters before converting to narrower types, enforces constraints relating parallelism and memory, bounds decoded salt and output lengths, and limits recovery-code checks to the generated count. Review inference: also inspect encoded size before decoding, all verification branches, cumulative work, concurrent memory and actual worker/process lifecycle. Product-specific patch values are not universal profiles. No payload, application, test or stress execution. [Structured case index](../cases.json).

## CVE-2026-162461 — Numeric label path expands dense arrays before validation

[Maintainer advisory](https://github.com/fosrl/pangolin/security/advisories/GHSA-mccc-mm6f-2449) published 2026-12-29; consulted 2026-12-31; CNA CVE publication Dec 30. Affected >=1.10.0,<1.29.0 per CNA (maintainer <1.29.0); fixed 1.29.0. Finder: ScreaMy7.

A permitted site sender controls numeric label path segments, which are used to pad collections during blueprint reconstruction before validating the blueprint. Cost is proportional to the requested index, not dictionary entry count. Maintainer reports event-loop blockage and heap exhaustion. The [patch](https://github.com/fosrl/pangolin/commit/c23b6ff20ba64decbe7d405d3ccafba54791eaad) rejects indexes above a fixed bound at path parsing; the accompanying tests exercise boundary and rejection. Review inference: also cap aggregate slots/nodes/depth and distinguish immediate dense expansion from sparse assignment with later enumeration or serialization. No execution or stress test; actual service resource and actor reachability matter. See [structured index](../cases.json).
