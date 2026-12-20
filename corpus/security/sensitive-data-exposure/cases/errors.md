# errors (4 cases)

Consulted 2026-12-20. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-011 — API Platform Core

- Source: [GHSA-rfw5-cqjj-7v9r](https://github.com/api-platform/core/security/advisories/ghsa-rfw5-cqjj-7v9r), published Apr 3, 2025; maintainer advisory.
- Affected: 3.2.0–3.2.4 (description; metadata lists 3.2.0). Fixed: 3.2.5.
- Sensitive material: Exception detail.
- Flow and control defect: JSON Problem normalizer hides trace but returns exception message.
- Actors/conditions: Client triggering non-HTTP exception containing sensitive data, even production.
- Reported impact: Internal message may reach caller.
- Correction: Upgrade; map internal exceptions to safe public messages.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-012 — PrestaShop

- Source: [GHSA-cw6r-fp2q-93mx](https://github.com/PrestaShop/PrestaShop/security/advisories/GHSA-cw6r-fp2q-93mx), published Dec 17, 2026; maintainer advisory.
- Affected: 9.0.0–<9.2.2. Fixed: 9.2.2.
- Sensitive material: DB credentials, signing secrets, request profiles.
- Flow and control defect: Debug profiler and toolbar reachable anonymously; exposes profile/config.
- Actors/conditions: Debug mode enabled and anonymous access.
- Reported impact: Vendor reports credential disclosure and possible Admin API compromise/code execution chain.
- Correction: Upgrade; disable deployed debug, rotate.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-013 — Flight PHP

- Source: [GHSA-qrch-52m5-vv85](https://github.com/advisories/GHSA-qrch-52m5-vv85), published Apr 29, 2026; GitHub Reviewed advisory.
- Affected: <3.18.1. Fixed: 3.18.1.
- Sensitive material: Exception messages, paths, potentially credentials.
- Flow and control defect: Default 500 renderer writes raw message/code/trace without debug gating.
- Actors/conditions: Remote caller inducing uncaught exception; secrets depend on exception content.
- Reported impact: Path/module disclosure; credential disclosure conditional.
- Correction: Generic production error, opt-in local debug.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-049 — Kirby

- Source: [GHSA-rf2p-vh74-7vvh](https://github.com/getkirby/kirby/security/advisories/GHSA-rf2p-vh74-7vvh), published Jul 15, 2026; maintainer advisory.
- Affected: <=4.9.4; 5.0.0–5.5.1. Fixed: 4.9.5; 5.5.2.
- Sensitive material: Server filesystem path.
- Flow and control defect: REST error converter exposes full deployment path.
- Actors/conditions: REST API enabled; attacker triggers relevant PHP error.
- Reported impact: Internal path; further attacks separately conditional.
- Correction: Return safe error response; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.
