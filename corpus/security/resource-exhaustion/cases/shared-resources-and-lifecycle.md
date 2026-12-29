# shared resources and lifecycle — reviewed public reports

Initially consulted 2026-12-20; updated 2026-12-29. Source-attributed paraphrases, not reproduced. Versions are historical advisory boundaries, not a recommendation to deploy the minimum fixed version. Actor/impact depends on the consuming application.

## CVE-2026-7768 — Unbounded header-keyed process cache

- **Technology:** Fastify accepts serializer / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-qxhc-wx3p-2wmg); published May 4, 2026; consulted 2026-12-20.
- **Affected:** <= 6.0.3. **Patched:** 6.0.4.
- **Actor / controlled input:** Unauthenticated HTTP caller; many distinct Accept variants
- **Flow and mechanism:** Every matching variant retains a cache entry with no size/eviction bound.
- **Documented impact:** Node heap exhaustion across requests.
- **Control / review recommendation:** Upgrade; LRU and bounded/canonical keys.
- **Limits / relationships:** Per-request header limit does not bound total key cardinality.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-27980 — Disk image variants accumulate

- **Technology:** Next.js image optimization
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-3x4c-7xq6-9pq8); published Mar 16, 2026; consulted 2026-12-20.
- **Affected:** >= 16.0.0-beta.0, < 16.1.7; >= 10.0.0, < 15.5.14. **Patched:** 16.1.7; 15.5.14.
- **Actor / controlled input:** Caller of self-hosted image optimization; unique variants
- **Flow and mechanism:** Unbounded persistent disk cache growth.
- **Documented impact:** Disk exhaustion and local service denial.
- **Control / review recommendation:** Upgrade; configure maximumDiskCacheSize and eviction; restrict allowed variants.
- **Limits / relationships:** Platforms with own optimizer excluded in source.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-4vq7-jqv7-j374 — Untrusted names fill process-global caches

- **Technology:** Vue SSR / JS
- **Source:** [Maintainer security advisory](https://github.com/vuejs/core/security/advisories/GHSA-4vq7-jqv7-j374); published Nov 25, 2026; consulted 2026-12-20.
- **Affected:** < 3.5.46; >= 3.6.0-alpha.1, < 3.6.0-rc.15. **Patched:** 3.5.46; 3.6.0-rc.15.
- **Actor / controlled input:** Actor whose dynamic keys become SSR props/attrs/style names
- **Flow and mechanism:** Module-level caches retain distinct names; separate method-shadowing failure in same advisory.
- **Documented impact:** Heap growth, or persistent rendering errors from adjacent shadowing.
- **Control / review recommendation:** Upgrade; finite key schemas, bounded caches.
- **Limits / relationships:** Client-only and apps never forwarding untrusted keys not affected; poisoning arm not counted again.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-59725 — Malformed polling response retains socket

- **Technology:** Engine.IO / Socket.IO
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-r635-g3xr-vw7x); published Jun 25, 2026; consulted 2026-12-20.
- **Affected:** >= 4.1.0, < 6.6.7. **Patched:** 6.6.7.
- **Actor / controlled input:** Unauthenticated established polling session; malformed binary request
- **Flow and mechanism:** Transport error reported without closing HTTP response.
- **Documented impact:** Connection/FD/server capacity exhaustion across sessions.
- **Control / review recommendation:** Upgrade; terminally close malformed requests, cap active connections and durations.
- **Limits / relationships:** Exposed affected polling transport required; actual timeouts/proxy unknown.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-44579 — Body deadlock retains connections

- **Technology:** Next.js Cache Components / JS
- **Source:** [GitHub Reviewed advisory](https://github.com/advisories/GHSA-mg66-mrh9-m8jx); published May 6, 2026; consulted 2026-12-20.
- **Affected:** >= 15.0.0, < 15.5.16; >= 16.0.0, < 16.2.5. **Patched:** 15.5.16; 16.2.5.
- **Actor / controlled input:** External server action caller; request with internal resume semantics
- **Flow and mechanism:** PPR request handling deadlock holds connections.
- **Documented impact:** Descriptor/connection exhaustion over time.
- **Control / review recommendation:** Upgrade; strip internal header, release on all exit paths.
- **Limits / relationships:** Requires Cache Components/PPR; distinct from CVE-2025-59472.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-94p7-498r-mrhp — Final-attempt error callback recursively retries itself

- **Technology:** AshOban / Elixir jobs
- **Source:** [Maintainer security advisory](https://github.com/ash-project/ash_oban/security/advisories/GHSA-94p7-498r-mrhp); published Aug 30, 2026; consulted 2026-12-20.
- **Affected:** >=0.8.0-rc.1, <0.8.14. **Patched:** 0.8.14.
- **Actor / controlled input:** Job producer/record actor inducing deterministic on_error failure
- **Flow and mechanism:** Atomic generated worker handler re-enters same final attempt without progress, retaining traces and issuing DB statements.
- **Documented impact:** Worker heap/CPU burn and repeated data-layer work.
- **Control / review recommendation:** Upgrade; terminate final error branch and bound cleanup work.
- **Limits / relationships:** Non-atomic path unaffected; establish actor/job trigger separately.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-66gq-c942-6976 — Unbounded glob matching crashes Redis

- **Technology:** Redis
- **Source:** [Maintainer security advisory](https://github.com/redis/redis/security/advisories/GHSA-66gq-c942-6976); published Oct 6, 2024; consulted 2026-12-20.
- **Affected:** >=2.2.5 / all then-supported versions. **Patched:** 6.2.16, 7.2.6, 7.4.1.
- **Actor / controlled input:** Authenticated Redis client or app forwarding long patterns
- **Flow and mechanism:** Matcher recurses until stack exhausts in supported commands.
- **Documented impact:** Redis process crash.
- **Control / review recommendation:** Upgrade; restrict command/pattern grammar/length at application boundary.
- **Limits / relationships:** No assumption that Redis is publicly reachable.
- **Evidence:** Advisory text consulted; no local reproduction.

## GHSA-626f-5vcj-8h2p — Aborted requests strand temporary files

- **Technology:** PHP CGI/FPM/LiteSpeed
- **Source:** [Maintainer security advisory](https://github.com/php/php-src/security/advisories/GHSA-626f-5vcj-8h2p); published Dec 17, 2026; consulted 2026-12-20.
- **Affected:** < 8.2.37; >= 8.3.0, < 8.3.38; >= 8.4.0, < 8.4.29; >= 8.5.0, < 8.5.14; >= 8.6.0, < 8.6.1. **Patched:** 8.2.37; 8.3.38; 8.4.29; 8.5.14; 8.6.1.
- **Actor / controlled input:** Unauthenticated requests; multipart/body buffering plus abnormal startup termination
- **Flow and mechanism:** Files created before script startup may survive hard memory/time termination; replacement workers accumulate files.
- **Documented impact:** Disk blocks/inodes exhausted over requests.
- **Control / review recommendation:** Upgrade; early request admission and disk/temp-file budgets and cleanup.
- **Limits / relationships:** Depends on SAPI and temporary volume/worker policy.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-149630 — Exception interpolation multiplies log output

- **Technology:** Symfony ErrorHandler/HttpKernel/MonologBridge
- **Source:** [Vendor security notice](https://symfony.com/blog/cve-2026-149630-exception-in-exception-messages-makes-errorlistener-and-errorhandler-log-the-whole-exception-once-per-occurrence); published December 16, 2026; consulted 2026-12-20.
- **Affected:** ErrorHandler <5.4.59; HttpKernel >=2.3 <5.4.59; 6.x <6.4.53; 7.x <7.4.27; 8.x <8.1.15; 8.2.x <8.2.2; MonologBridge branch-specific ranges in advisory. **Patched:** 5.4.59, 6.4.53, 7.4.27, 8.1.15, 8.2.2.
- **Actor / controlled input:** Caller whose untrusted text appears in logged exceptions
- **Flow and mechanism:** Logger substitutes full exception+trace for every matching context placeholder within message.
- **Documented impact:** Log amplification, resource use and disk pressure.
- **Control / review recommendation:** Upgrade; pass dynamic messages as context and bound logging/error work.
- **Limits / relationships:** Requires affected interpolation; leakage is separate.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-137904 — Peer-attributable local HTTP/2 reset not metered

- **Technology:** Apache HttpComponents Core / Java
- **Source:** [Vendor security notice](https://seclists.org/oss-sec/2026/q4/1367); published 2026-12-28; consulted 2026-12-29.
- **Affected:** 5.5.0. **Patched:** 5.5.1.
- **Actor / controlled input:** Remote unauthenticated peer, affected HTTP/2 server transport and reachable peer-attributable local resets.
- **Flow and mechanism:** Per-connection rapid-reset guard counted explicit peer resets but omitted equivalent locally generated peer-caused resets; released streams free occupancy while work repeats.
- **Documented impact:** Maintainer reports excessive application request processing on one connection; no local saturation measurement.
- **Control / review recommendation:** Upgrade; consistently account peer-attributable terminal work, enforce shared admission and closure when exhausted; distinguish independent trusted cancellation.
- **Limits / relationships:** Actual protocol/library path, worker work and independent budgets matter. Fix diff: https://github.com/apache/httpcomponents-core/commit/1dd31aad5398ec41fcfc888780216c22e8e28c94; finder Aleksandar Djordjevic.
- **Evidence:** Apache notice and fix diff 1dd31aa consulted; no reproduction.
