# transport (18 cases)

Initial records consulted 2026-12-20; later follow-ups include their own dates. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-017 — canto-saas-api PHP

- Source: [GHSA-37pm-83g7-r22v](https://github.com/advisories/GHSA-37pm-83g7-r22v), published Jun 18, 2026; GitHub Reviewed advisory.
- Affected: <=2.0.0. Fixed: 3.0.0.
- Sensitive material: OAuth app credentials.
- Flow and control defect: Token request encodes credentials in URI; Guzzle failure includes URI.
- Actors/conditions: Intermediary or logging/monitoring retains URLs.
- Reported impact: App-secret disclosure.
- Correction: Upgrade to body transport and safe errors.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-029 — Nhost

- Source: [GHSA-g2qj-prgh-4g9r](https://github.com/nhost/nhost/security/advisories/GHSA-g2qj-prgh-4g9r), published Mar 31, 2026; maintainer advisory.
- Affected: <0.47.0 (metadata). Fixed: 0.48.0.
- Sensitive material: One-use refresh token.
- Flow and control defect: OAuth callback puts token in redirect query.
- Actors/conditions: Reader of integrated logs/history or URL recipient before consumption.
- Reported impact: Possible session hijack, not unconditional replay.
- Correction: Avoid bearer token in redirect; one-shot exchange bound to intended flow.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately. Source range and patched release leave 0.47.0 status unresolved.

## SDE-030 — Portainer

- Source: [GHSA-jvp4-q659-95mj](https://github.com/advisories/GHSA-jvp4-q659-95mj), published May 10, 2026; GitHub Reviewed advisory.
- Affected: 2.33.0–<2.33.8; 2.39.0–<2.39.2; 2.40.0–<2.41.0. Fixed: 2.33.8; 2.39.2; 2.41.0.
- Sensitive material: JWT.
- Flow and control defect: Middleware accepts bearer token in query in addition to header.
- Actors/conditions: Query actually used; reader of captured URL; referrer policy matters.
- Reported impact: Privilege replay until expiry.
- Correction: Use Authorization header; avoid recording credential-bearing URI.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-031 — Guzzle

- Source: [GHSA-h95v-h523-3mw8](https://github.com/guzzle/guzzle/security/advisories/GHSA-h95v-h523-3mw8), published Jul 18, 2026; maintainer advisory.
- Affected: <7.15.1. Fixed: 7.15.1.
- Sensitive material: URI fragment containing login secret.
- Flow and control defect: Optional redirect referer code copies fragment into generated header.
- Actors/conditions: Referer option enabled, fragment has secret, destination sees header.
- Reported impact: Disclosure of normally local fragment.
- Correction: Strip fragment; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-032 — follow-redirects

- Source: [GHSA-r4q5-vmmm-2653](https://github.com/follow-redirects/follow-redirects/security/advisories/GHSA-r4q5-vmmm-2653), published Apr 13, 2026; maintainer advisory.
- Affected: <=1.15.11. Fixed: 1.16.0.
- Sensitive material: Custom authentication headers.
- Flow and control defect: Redirect strips standard auth headers but forwards custom ones.
- Actors/conditions: Node client follows cross-domain redirect with custom credentials.
- Reported impact: Potential credential replay.
- Correction: Classify all sensitive headers, constrain redirects.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-033 — urllib (Node)

- Source: [GHSA-hq3h-g68c-hp78](https://github.com/node-modules/urllib/security/advisories/GHSA-hq3h-g68c-hp78), published Jun 13, 2026; maintainer advisory.
- Affected: 4.0.0–4.9.0; <=2.44.0. Fixed: 4.9.1; 2.44.1.
- Sensitive material: Credential headers.
- Flow and control defect: Recursive redirect reuses options and credential headers.
- Actors/conditions: Authenticated request follows untrusted cross-origin redirect.
- Reported impact: Recipient obtains unintended headers.
- Correction: Strip credentials on changed origin.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-034 — MCP TypeScript SDK

- Source: [GHSA-6prh-2h8m-c8cw](https://github.com/modelcontextprotocol/typescript-sdk/security/advisories/GHSA-6prh-2h8m-c8cw), published Oct 2, 2026; maintainer advisory.
- Affected: 2.0.0–<2.3.0; @modelcontextprotocol/sdk <1.32.0. Fixed: 2.3.0; 1.32.0.
- Sensitive material: Custom headers, session ID, OAuth body.
- Flow and control defect: External redirect carries custom headers; 307/308 can replay body.
- Actors/conditions: MCP/auth server redirects and affected data sent.
- Reported impact: Token/session disclosure; modern fetch strips Authorization, not all other values.
- Correction: Limit redirect origins/headers/body.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-035 — PHP HTTP stream wrapper

- Source: [GHSA-fpwc-w8rq-cr92](https://github.com/php/php-src/security/advisories/GHSA-fpwc-w8rq-cr92), published Sep 24, 2026; maintainer advisory.
- Affected: respective 8.2/8.3/8.4/8.5 branches below fixes. Fixed: 8.2.34; 8.3.35; 8.4.26; 8.5.11.
- Sensitive material: Explicit Authorization, Cookie, Proxy-Authorization.
- Flow and control defect: Wrapper carries header context through redirect, including scheme/port changes.
- Actors/conditions: Credentialed stream API and automatic external redirect.
- Reported impact: Destination receives credentials.
- Correction: Compare full origin; strip auth.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-036 — Dio HTTP/2 adapter (Dart)

- Source: [GHSA-cr65-55v9-xhvv](https://github.com/advisories/GHSA-cr65-55v9-xhvv), published Aug 15, 2026; GitHub Reviewed advisory.
- Affected: 1.0.0–2.7.1. Fixed: 2.8.0.
- Sensitive material: Sensitive HTTP headers.
- Flow and control defect: HTTP/2 adapter copies option headers on redirect recursion.
- Actors/conditions: Http2Adapter with credentials and redirects enabled to new origin.
- Reported impact: Credentials delivered to redirected server.
- Correction: Upgrade; constrain sensitive headers.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-037 — Dart SDK dart:io

- Source: [GHSA-c8mh-jj22-xg5h](https://github.com/dart-lang/sdk/security/advisories/GHSA-c8mh-jj22-xg5h), published Feb 3, 2022; maintainer advisory.
- Affected: Dart <2.16.0; Flutter <2.10.0. Fixed: Dart 2.16.0; Flutter 2.10.0.
- Sensitive material: Explicit auth/cookie headers.
- Flow and control defect: HttpClient automatically follows cross-origin redirect with explicit secret headers.
- Actors/conditions: Native Dart client; relevant headers and hostile redirect recipient.
- Reported impact: Possible session impersonation.
- Correction: Upgrade or manually handle redirect without forwarding credentials.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-038 — electron-builder builder-util-runtime

- Source: [GHSA-p2f4-r6v6-j797](https://github.com/advisories/GHSA-p2f4-r6v6-j797), published Jun 16, 2026; GitHub Reviewed advisory.
- Affected: <9.7.0. Fixed: 9.7.0.
- Sensitive material: GitLab PAT and mixed-case Authorization.
- Flow and control defect: Redirect removes only exact lowercase auth key.
- Actors/conditions: Authenticated update check redirected cross-origin.
- Reported impact: Credential disclosure dependent on scope.
- Correction: Normalize header names, remove all sensitive headers.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-039 — PinchTab

- Source: [GHSA-mrqc-3276-74f8](https://github.com/advisories/GHSA-mrqc-3276-74f8), published Mar 22, 2026; GitHub Reviewed advisory.
- Affected: 0.7.8–<0.8.4. Fixed: 0.8.4.
- Sensitive material: API bearer token.
- Flow and control defect: API accepts token in URL; intermediaries/client tooling may retain URI.
- Actors/conditions: Configured token, query transport actually used, reader of captured URL.
- Reported impact: Credential exposure, not direct auth bypass.
- Correction: Use header; purge/rotate as applicable.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-040 — rclone WebDAV

- Source: [GHSA-h4mf-4v27-hggj](https://github.com/rclone/rclone/security/advisories/GHSA-h4mf-4v27-hggj), published Jul 31, 2026; maintainer advisory.
- Affected: <=1.74.0. Fixed: 1.75.0.
- Sensitive material: Basic credentials, Cookie.
- Flow and control defect: Same-host HTTPS to HTTP redirect replays credentials over plaintext.
- Actors/conditions: Unsafe redirect and on-path actor.
- Reported impact: Credential recovery and potential WebDAV access.
- Correction: Reject downgrade; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-053 — Next.js App Router platform credential headers

- Source: [GHSA-4f2j-f7g9-g3gf](https://github.com/vercel/next.js/security/advisories/GHSA-4f2j-f7g9-g3gf), published Dec 15, 2026; maintainer advisory.
- Affected: 16.0.0–16.5.1; 13.0.0–15.5.29. Fixed: 16.5.2; 15.5.31.
- Sensitive material: Platform OIDC and cache credentials.
- Flow and control defect: Server Action first redirects internally then route redirects externally; headers travel along chain.
- Actors/conditions: Vercel-hosted app with affected redirect chain to attacker-controlled origin.
- Reported impact: Potential theft/cache abuse within platform credential scope.
- Correction: Upgrade; bind internal headers to intended destination.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-054 — Symfony BrowserKit HttpBrowser / HttpClient GuzzleHttpHandler

- Source: [CVE-2026-151723](https://symfony.com/blog/cve-2026-151723-httpbrowser-sends-the-default-credentials-of-its-client-to-other-origins-on-redirects), published Dec 16, 2026; maintainer advisory, consulted 2026-12-21. Related: [CVE-2026-151740](https://symfony.com/blog/cve-2026-151740-guzzlehttphandler-sends-the-default-credentials-of-its-client-to-other-origins-on-long-redirect-chains).
- Affected: BrowserKit >=4.3,<5.4.59; >=6,<6.4.53; >=7,<7.4.27; >=8,<8.1.15; >=8.2,<8.2.2. Related CVE-2026-151740: HttpClient >=8.1,<8.1.15; >=8.2,<8.2.2. Fixed: BrowserKit 5.4.59; 6.4.53; 7.4.27; 8.1.15; 8.2.2, with HttpClient able to honor skipped-default-credential option (5.4.57; 6.4.51; 7.4.24; 8.1.12 or corresponding newer branch). Guzzle handler: 8.1.15; 8.2.2.
- Sensitive material: Default client credentials and authentication options.
- Flow and control defect: A wrapper constructs a new request after a redirect; credentials removed at an earlier hop are reintroduced by client defaults. BrowserKit owns redirects (including enabled meta refresh); Guzzle/Symfony can hand off from inner redirect handling to outer middleware.
- Actors/conditions: Affected adapter/version, configured credential defaults, reachable redirect to unauthorized origin and no effective scope restriction. BrowserKit advisory excludes correctly scoped forBaseUri clients.
- Reported impact: Credentials reach an unintended origin; further impact depends on credential privileges and lifetime.
- Correction: Upgrade cooperating components; bind credentials to intended origin through the final per-hop request and do not reapply defaults outside that scope.
- Limit: Two separately published advisories grouped as a shared default-credential remerge mechanism, not two independent root classes. No runtime test. Confirm exact adapter, versions, scope and destination in consumer. CVE-2026-151740 is cited as related.

## SDE-055 — Symfony CachingHttpClient / HttpClientKernel

- Source: [CVE-2026-149631](https://symfony.com/blog/cve-2026-149631-cachinghttpclient-sends-the-credentials-of-urls-to-other-origins-on-redirects), published Dec 16, 2026; maintainer advisory, consulted 2026-12-21.
- Affected: As listed: <5.4.59; >=6,<6.4.51; >=7,<7.4.24; >=8,<8.1.12. Advisory prose states the HttpCache-backed route no longer exists from 8.0; exact 8.x implementation exposure requires checking. Fixed: 5.4.59; 6.4.51; 7.4.24; 8.1.12 (listed fixes).
- Sensitive material: Credentials in URL userinfo / base_uri.
- Flow and control defect: HttpCache-backed request conversion maps URI userinfo into server-auth metadata, then copies it into outgoing nonstandard headers. Conventional redirect header stripping does not cover that representation.
- Actors/conditions: Manually constructed cache client with store and credential-bearing URL/base URI, bodyless GET/HEAD/OPTIONS, affected conversion path and redirect to another origin. Standard FrameworkBundle wiring is excluded by advisory.
- Reported impact: User/password representation delivered to redirected server; exact further access depends on credential scope.
- Correction: Upgrade; use origin-scoped authentication rather than userinfo; constrain output headers across adapter and redirect boundary.
- Limit: Advisory affected range includes 8.x while description says the HttpCache-backed implementation changed from 8.0; preserve that inconsistency rather than infer the described path there. No independent reproduction.

## SDE-056 — ARTEX legacy LLM settings

- Source: [CVE-2026-162830](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-vcmh-866g-f4x2), published Dec 30, 2026; maintainer advisory, consulted 2027-01-01. [Correction](https://github.com/BaaRai/ARTEX/commit/b9eff992c37f768f28336bd7851a4d42a8ac21a5) consulted.
- Affected: <=0.7.2. Fixed: 0.7.3.
- Sensitive material: Stored provider API credential.
- Flow and control defect: Legacy setLLM format-dependent guard permits route change; profile merge retains omitted key; active profile sends key to new effective endpoint.
- Actors/conditions: Authenticated operator allowed configuration but not reading stored key; existing credential; change to unapproved destination; actual active profile consumer.
- Reported impact: Credential delivered to unintended provider endpoint; prompt disclosure and further access depend on actual requests/key scope.
- Correction: Enforce credential recipient scope on persistent route changes and use; clear or require explicit replacement when incompatible.
- Limit: v0.7.2 normal chat/task path, test endpoint behavior described on then-main only. Reporter 0xluk3. No reproduction.

## SDE-058 — php-http/message CookiePlugin integration

- Source: [CVE-2026-163755 / GHSA-3586-q26c-8wh6](https://github.com/php-http/message/security/advisories/GHSA-3586-q26c-8wh6), published Dec 28, 2026; maintainer advisory, consulted 2027-01-02 (CVE January 1). [Correction](https://github.com/php-http/message/commit/c504ec151dc50d32f9f86af18caa37bd4b3b5bf4) and [release](https://github.com/php-http/message/releases/tag/1.17.0) consulted.
- Affected: Maintainer <=1.16.2; CNA <1.17.0. Fixed: Maintainer lists 1.16.3, CNA 1.17.0; release 1.17.0 confirms fix; 1.16.3 release not independently verified.
- Sensitive material: Stored session or other sensitive cookies.
- Flow and control defect: Cookie domain matcher accepts textual suffix at word boundary rather than dot-delimited DNS-label boundary; selecting cookies for a different host can rematerialize Cookie header.
- Actors/conditions: Affected client uses CookiePlugin or matchDomain to choose cookies; populated same jar, matching path/scheme/lifetime, request/redirect to unintended host; no independent recipient restriction.
- Reported impact: Sensitive cookie sent to unintended host; further effect depends on cookie contents, scope and validity.
- Correction: Upgrade verified fixed code; enforce canonical exact or eligible DNS-label suffix domain matching, host-only and other cookie constraints at actual per-hop attachment; isolate jar where appropriate.
- Limit: Reporter Zachariah Mithani; remediation David Buchmann. Maintainer/CNA version mismatch retained. No actual cookie values or requests; no browser-wide claim.
