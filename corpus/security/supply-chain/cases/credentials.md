# credentials

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-008 — Composer verbose URL authentication

- Source: [GHSA-g6xq-892h-64w3](https://github.com/composer/composer/security/advisories/GHSA-g6xq-892h-64w3); published 2026-07-01; consulted 2026-12-20; Public security advisory.
- Versions: 2.3–<2.10.2; 1–<2.2.29; correction 2.10.2; 2.2.29.
- Actor/conditions: Credential in username portion; verbose log reader.
- Mechanism: Redaction covered password not username.
- Reported/conditional impact: Credential exposure.
- Control and limitations: Upgrade; proper auth storage; scope and expiry matter..

## SC-009 — Composer CI token errors

- Source: [GHSA-f9f8-rm49-7jv2](https://github.com/advisories/GHSA-f9f8-rm49-7jv2); published 2026-05-13; consulted 2026-12-20; Public security advisory.
- Versions: 2.3–<2.9.8; 2.0–<2.2.28; 1–<1.10.28; correction 2.9.8; 2.2.28; 1.10.28.
- Actor/conditions: Rejected token configured, stderr accessible.
- Mechanism: Exception included rejected OAuth token.
- Reported/conditional impact: Potential token exposure.
- Control and limitations: Upgrade; verify masking, token TTL and scope; job token often expires on failure..

## SC-021 — Dart private repository publication

- Source: [GHSA-r32f-vhjp-qhj7](https://github.com/dart-lang/sdk/security/advisories/GHSA-r32f-vhjp-qhj7); published 2021-12-08; consulted 2026-12-20; Public security advisory.
- Versions: SDK <2.15.0; correction 2.15.0.
- Actor/conditions: Malicious third-party publish target.
- Mechanism: Pub forwards OAuth intended for pub.dev.
- Reported/conditional impact: Temporary impersonation, possible uploader permission.
- Control and limitations: Upgrade; per-origin tokens; publishing only..

## SC-027 — CocoaPods Trunk 2023

- Source: [GHSA-52gf-m7v9-m333](https://github.com/CocoaPods/CocoaPods/security/advisories/GHSA-52gf-m7v9-m333); published 2024-07-01; consulted 2026-12-20; Public security advisory.
- Versions: Hosted service before October 2023; correction Server fixed and sessions reset.
- Actor/conditions: Attacker influences owner session verification.
- Mechanism: Session hijack.
- Reported/conditional impact: Potential manipulation of pod specs; no confirmed exploitation.
- Control and limitations: Protect publisher identity; server-side, not client CVE; operator report https://blog.cocoapods.org/CocoaPods-Trunk-RCEs-2023/. Related: [1](https://blog.cocoapods.org/CocoaPods-Trunk-RCEs-2023/).
