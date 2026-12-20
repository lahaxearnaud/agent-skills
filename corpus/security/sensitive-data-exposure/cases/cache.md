# cache (10 cases)

Consulted 2026-12-20. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-018 — Angular HttpTransferCache

- Source: [GHSA-q6f4-qqrg-jv6x](https://github.com/angular/angular/security/advisories/GHSA-q6f4-qqrg-jv6x), published May 28, 2026; maintainer advisory.
- Affected: 22 prerelease <22.0.0-rc.2; 21 <21.2.15; 20 <20.3.22; 19 <19.2.23; <=18.2.14. Fixed: 22.0.0-rc.2; 21.2.15; 20.3.22; 19.2.23.
- Sensitive material: User-specific API responses.
- Flow and control defect: SSR transfer-state ignores credential flag/cookie; serialized HTML can be held by shared cache.
- Actors/conditions: SSR/hydration plus credentialed request and shared HTML caching.
- Reported impact: Cross-user response exposure.
- Correction: Exclude authenticated data from transfer/shared cache.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-019 — Hono

- Source: [GHSA-6wqw-2p9w-4vw4](https://github.com/advisories/GHSA-6wqw-2p9w-4vw4), published Jan 27, 2026; GitHub Reviewed advisory.
- Affected: <4.11.7. Fixed: 4.11.7.
- Sensitive material: Private authenticated response.
- Flow and control defect: Middleware ignores private/no-store on runtimes relying on its decision.
- Actors/conditions: Affected shared cache of personalized response.
- Reported impact: Cross-user disclosure; platform-level enforcement may prevent.
- Correction: Honor privacy semantics.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-020 — Flask

- Source: [GHSA-68rp-wp8r-4726](https://github.com/advisories/GHSA-68rp-wp8r-4726), published Feb 19, 2026; GitHub Reviewed advisory.
- Affected: <3.1.3. Fixed: 3.1.3.
- Sensitive material: Session-dependent response.
- Flow and control defect: Session membership access fails to mark access for Vary Cookie.
- Actors/conditions: Response varies by session, lacks other private defense and shared cache reuse.
- Reported impact: Conditional cross-user disclosure.
- Correction: Upgrade; session-aware private response policy.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-021 — Netty

- Source: [GHSA-8c42-7qj2-3j46](https://github.com/advisories/GHSA-8c42-7qj2-3j46), published Aug 7, 2026; GitHub Reviewed advisory.
- Affected: 4.2.0.Final–4.2.16.Final; <=4.1.136.Final. Fixed: 4.2.17.Final; 4.1.137.Final.
- Sensitive material: Authenticated response.
- Flow and control defect: CorsHandler replaces earlier Vary values.
- Actors/conditions: Cacheable personalized endpoint relies on Vary and shared proxy.
- Reported impact: Cross-user response.
- Correction: Merge Vary; ensure isolation.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-022 — Next.js

- Source: [GHSA-68g3-v927-f742](https://github.com/advisories/GHSA-68g3-v927-f742), published Jul 21, 2026; GitHub Reviewed advisory.
- Affected: 13–<15.5.21; 16–<16.2.11. Fixed: 15.5.21; 16.2.11.
- Sensitive material: Body-dependent response.
- Flow and control defect: Server fetch cache confuses distinct bodies when Request initialization differs from fetch init.
- Actors/conditions: App Router with affected server fetch usage, private body-dependent data.
- Reported impact: Wrong response for same URL; Pages Router excluded.
- Correction: Upgrade; avoid sensitive POST response cache.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-023 — Undici redirect/cache composition

- Source: [GHSA-4w7w-5xrc-9h26](https://github.com/nodejs/undici/security/advisories/GHSA-4w7w-5xrc-9h26), published Oct 15, 2026; maintainer advisory.
- Affected: 7.0.0–<7.30.1; 8.0.0–<8.12.2. Fixed: 7.30.1; 8.12.2.
- Sensitive material: Private redirected response.
- Flow and control defect: Key constructed before redirect; final response stored under original URL.
- Actors/conditions: Originless Agent, composed interceptors, shared cache; affected redirect.
- Reported impact: Cross-user leakage or poisoning.
- Correction: Upgrade; preserve actual origin/credential context.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-024 — Nuxt runtime payload cache

- Source: [GHSA-wm8w-6qjm-cv43](https://github.com/advisories/GHSA-wm8w-6qjm-cv43), published Jul 27, 2026; GitHub Reviewed advisory.
- Affected: 4.4.0–4.5.0. Fixed: 4.5.1.
- Sensitive material: Private SSR hydration payload.
- Flow and control defect: Shared path-only payload storage returns entry before middleware.
- Actors/conditions: Page cache/swr/isr route, authenticated user primes payload, other requester.
- Reported impact: Private SSR data across users or anonymously.
- Correction: Disable private page caching; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-025 — Undici qualified directive parser

- Source: [GHSA-pr7r-676h-xcf6](https://github.com/advisories/GHSA-pr7r-676h-xcf6), published Jun 17, 2026; GitHub Reviewed advisory.
- Affected: 7.0.0–<7.28.0; 8.0.0–<8.5.0. Fixed: 7.28.0; 8.5.0.
- Sensitive material: Authenticated response.
- Flow and control defect: Whitespace around qualified private/no-cache field names prevents auth-field matching.
- Actors/conditions: Shared interceptor, matching key.
- Reported impact: Private body to subsequent caller.
- Correction: Upgrade; avoid shared authenticated caching.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-042 — Symfony HttpCache Set-Cookie

- Source: [GHSA-h7vf-5wrv-9fhv](https://github.com/symfony/symfony/security/advisories/GHSA-h7vf-5wrv-9fhv), published Feb 1, 2023; maintainer advisory.
- Affected: 2.0.0–<4.4.50; 5.0–<5.4.20; 6.0–<6.0.20; 6.1–<6.1.12; 6.2–<6.2.6. Fixed: 4.4.50; 5.4.20; 6.0.20; 6.1.12; 6.2.6.
- Sensitive material: Session cookie.
- Flow and control defect: HTTP cache stores response cookie introduced through session listener.
- Actors/conditions: HttpCache used and cached response reused by different client.
- Reported impact: Victim session can reach another client.
- Correction: Private-header stripping defaults to Set-Cookie; check overrides, purge.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-051 — Symfony HttpCache default_ttl

- Source: [GHSA-83g4-qcjw-vqpp](https://github.com/symfony/symfony/security/advisories/GHSA-83g4-qcjw-vqpp), published Dec 16, 2026; maintainer advisory.
- Affected: <5.4.59; 6–<6.4.53; 7–<7.4.27; 8–<8.1.15; 8.2–<8.2.2. Fixed: 5.4.59; 6.4.53; 7.4.27; 8.1.15; 8.2.2.
- Sensitive material: Private response.
- Flow and control defect: Nonzero default_ttl applies s-maxage to private response, causing shared storage.
- Actors/conditions: Custom auth (not Cookie/Authorization), no explicit lifetime, matching URL and shared cache.
- Reported impact: Other client served authenticated data without app invocation.
- Correction: Upgrade and purge HttpCache/upstream stores.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.
