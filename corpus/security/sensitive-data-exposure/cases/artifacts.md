# artifacts (6 cases)

Consulted 2026-12-20. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-026 — Nuxt Nitro server build artifacts (initial + follow-up)

- Source: [GHSA-648h-gw55-m2g7](https://github.com/nuxt/nuxt/security/advisories/GHSA-648h-gw55-m2g7), published Oct 27, 2026; maintainer advisory. Related follow-up: [advisory](https://github.com/nuxt/nuxt/security/advisories/GHSA-h5xj-x893-p5f7).
- Affected: 3.x; 4.x <4.6.3 initial; 4.x <4.7.0 follow-up. Fixed: 4.6.3 initial; 4.7.0 follow-up.
- Sensitive material: Private build-time runtime config.
- Flow and control defect: Vite allowlist serves development bundle; follow-up serves left-over production/prerender bundles.
- Actors/conditions: Exposed dev server with resolved values; prior build for follow-up.
- Reported impact: Private secrets exposed; impact depends on values.
- Correction: Upgrade to full follow-up fix; exclude server bundles.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately. Nuxt 3 is listed affected without a separate fixed 3.x release in the consulted notices; Nitro 3 dev bundle is not affected by initial mechanism; unusual output directories/symlinks outside fix scope remain configuration-dependent. Follow-up published 2026-11-24.

## SDE-027 — Nuxt generated appSecret

- Source: [GHSA-3xf4-9g3c-4h4w](https://github.com/nuxt/nuxt/security/advisories/GHSA-3xf4-9g3c-4h4w), published Oct 27, 2026; maintainer advisory.
- Affected: 4.6.0–<4.6.3. Fixed: 4.6.3.
- Sensitive material: Generated development secret.
- Flow and control defect: Separate generated secret file stored in Vite-served build directory.
- Actors/conditions: No configured secret; HTTP access to dev server.
- Reported impact: Derived session secret may enable forged dev sessions.
- Correction: Upgrade; restrict artifact serving.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-028 — Cloudflare Vite plugin

- Source: [GHSA-4pfg-2mw5-f8jx](https://github.com/advisories/GHSA-4pfg-2mw5-f8jx), published Jul 7, 2025; GitHub Reviewed advisory.
- Affected: <1.6.0. Fixed: 1.6.0.
- Sensitive material: Project root secrets.
- Flow and control defect: Default local dev server serves root secret-bearing files.
- Actors/conditions: Network-exposed dev server and sensitive files present.
- Reported impact: Unintended config disclosure; not all production deployments.
- Correction: Upgrade; isolate dev server.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-041 — Onetime Secret

- Source: [GHSA-4762-j652-x2mx](https://github.com/onetimesecret/onetimesecret/security/advisories/GHSA-4762-j652-x2mx), published Aug 12, 2026; maintainer advisory.
- Affected: <=0.26.3. Fixed: 0.26.4.
- Sensitive material: Third-party provisioning API key.
- Flow and control defect: HTML bootstrap JSON includes backend provider key.
- Actors/conditions: Anonymous visitor to affected hosted custom domain.
- Reported impact: Reported live key disclosure; broader scope depends on provider permissions.
- Correction: Remove key from client bootstrap; rotate.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-047 — Astro

- Source: [GHSA-49w6-73cw-chjr](https://github.com/withastro/astro/security/advisories/GHSA-49w6-73cw-chjr), published Dec 19, 2024; maintainer advisory.
- Affected: <=5.0.7; <=4.16.17. Fixed: 5.0.8; 4.16.18.
- Sensitive material: Server source code.
- Flow and control defect: Build copies server source maps into public client output if sourcemaps enabled.
- Actors/conditions: Affected build option and public artifact.
- Reported impact: Anonymous source disclosure; secret presence not guaranteed.
- Correction: Keep server maps private; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-048 — SvelteKit

- Source: [GHSA-m9j8-jcmv-hp69](https://github.com/advisories/GHSA-m9j8-jcmv-hp69), published Oct 29, 2026; GitHub Reviewed advisory.
- Affected: 3.0.0–3.1.0 (advisory package range). Fixed: 3.1.1.
- Sensitive material: Server-only imports and secrets.
- Flow and control defect: Build guard fails for imports via src/params.js; server values can enter client bundle.
- Actors/conditions: Affected import path and build includes secret.
- Reported impact: Possible public exposure of inlined secret.
- Correction: Exclude server-only values from client dependency graph.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.
