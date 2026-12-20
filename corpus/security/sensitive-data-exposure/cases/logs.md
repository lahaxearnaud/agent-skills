# logs (10 cases)

Consulted 2026-12-20. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-001 — hashi-vault-js

- Source: [GHSA-5pq8-3ffp-7w5m](https://github.com/advisories/GHSA-5pq8-3ffp-7w5m), published Jun 10, 2026; GitHub Reviewed advisory.
- Affected: <=0.5.1. Fixed: 0.5.2.
- Sensitive material: Vault token, submitted secrets.
- Flow and control defect: Raw Axios error retains headers and request body and is thrown to consumer.
- Actors/conditions: Consumer logs caught error; log/APM reader.
- Reported impact: Credential access while valid.
- Correction: Sanitize error before throwing.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-002 — RustFS

- Source: [GHSA-r54g-49rx-98cr](https://github.com/advisories/GHSA-r54g-49rx-98cr), published Feb 3, 2026; GitHub Reviewed advisory.
- Affected: 1.0.0-alpha.13–alpha.81. Fixed: 1.0.0-alpha.82.
- Sensitive material: STS keys and session token.
- Flow and control defect: Generated credentials emitted at INFO.
- Actors/conditions: Reader of log destination.
- Reported impact: Service impersonation within credential lifetime.
- Correction: Remove credentials from logs.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-003 — n8n-mcp

- Source: [GHSA-pfm2-2mhg-8wpx](https://github.com/advisories/GHSA-pfm2-2mhg-8wpx), published Apr 20, 2026; GitHub Reviewed advisory.
- Affected: <2.47.11. Fixed: 2.47.11.
- Sensitive material: Bearer token, request metadata.
- Flow and control defect: HTTP transport records metadata even on rejected authentication.
- Actors/conditions: HTTP mode and log access; stdio excluded.
- Reported impact: Credentials retained despite correct 401.
- Correction: Upgrade and minimize metadata before every exit.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-004 — Hermes

- Source: [GHSA-jm5j-jfrm-hm23](https://github.com/advisories/GHSA-jm5j-jfrm-hm23), published Jan 12, 2026; GitHub Reviewed advisory.
- Affected: 0.8.1–0.9.0. Fixed: 0.9.1.
- Sensitive material: Deposit API token.
- Flow and control defect: CLI override values copied into log.
- Actors/conditions: Log reader; automated artifact upload not present at report time.
- Reported impact: Token exposure.
- Correction: Mask all override values.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-005 — Snowflake drivers (umbrella report)

- Source: [GHSA-qqj6-54q6-cxv6](https://github.com/advisories/GHSA-qqj6-54q6-cxv6), published Sep 10, 2026; GitHub Reviewed advisory.
- Affected: Node <3.3.0; Python <4.7.3; Go <2.2.0; JDBC <4.3.4; PHP PDO/ODBC see notice. Fixed: Node 3.3.0; Python 4.7.3; Go 2.2.0; JDBC 4.3.4; PHP PDO 4.2.0; ODBC 3.20.0.
- Sensitive material: Tokens, signed URLs, encryption keys, assertions.
- Flow and control defect: Incomplete diagnostic redaction across drivers.
- Actors/conditions: Reader of diagnostic logs or CI artifact.
- Reported impact: Valid scoped credentials or cloud objects could be accessed.
- Correction: Upgrade drivers; rotate and remove old logs subject to retention.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-006 — Apache Kafka

- Source: [GHSA-wf66-mphr-4c4r](https://github.com/advisories/GHSA-wf66-mphr-4c4r), published Apr 20, 2026; GitHub Reviewed advisory.
- Affected: 0.11.0–3.9.1; 4.0.0. Fixed: 3.9.2; 4.0.1.
- Sensitive material: Sensitive protocol messages.
- Flow and control defect: NetworkClient DEBUG records complete messages.
- Actors/conditions: DEBUG enabled; log reader.
- Reported impact: Protocol material disclosed beyond intended receiver.
- Correction: Upgrade; avoid whole-message recording.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-007 — Sentry Slack integration

- Source: [GHSA-c2g2-gx4j-rj3j](https://github.com/advisories/GHSA-c2g2-gx4j-rj3j), published May 31, 2024; GitHub Reviewed advisory.
- Affected: 24.3.0–<24.5.0. Fixed: 24.5.0.
- Sensitive material: Slack verification token, request body.
- Flow and control defect: Integration logs received body and legacy token.
- Actors/conditions: Log access and legacy token auth config.
- Reported impact: Possible forged integration requests.
- Correction: Upgrade; use Slack signing secret instead.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-008 — Composer

- Source: [GHSA-f9f8-rm49-7jv2](https://github.com/composer/composer/security/advisories/GHSA-f9f8-rm49-7jv2), published May 13, 2026; maintainer advisory.
- Affected: 2.3.0–<2.9.8; 2.0.0–<2.2.28; 1.0–<1.10.28. Fixed: 2.9.8; 2.2.28; 1.10.28.
- Sensitive material: GitHub OAuth/Actions token.
- Flow and control defect: Format error echoes full token to stderr after new token format introduced.
- Actors/conditions: CI stderr reader; job cancellation often expires Actions token promptly.
- Reported impact: Potential repo-scoped access while valid.
- Correction: Upgrade; sanitize errors.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-009 — Composer

- Source: [GHSA-g6xq-892h-64w3](https://github.com/composer/composer/security/advisories/GHSA-g6xq-892h-64w3), published Jul 1, 2026; maintainer advisory.
- Affected: 2.3.0–<2.10.2; 1.0–<2.2.29. Fixed: 2.10.2; 2.2.29.
- Sensitive material: PAT in URI userinfo.
- Flow and control defect: Verbose display masks password but not username.
- Actors/conditions: Debug verbosity plus token in username and output reader.
- Reported impact: Token exposure within scope.
- Correction: Mask userinfo; use auth.json/env.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-043 — Sentry self-hosted

- Source: [GHSA-6cjm-4pxw-7xp9](https://github.com/advisories/GHSA-6cjm-4pxw-7xp9), published Apr 18, 2024; GitHub Reviewed advisory.
- Affected: 24.3.0–<24.4.1. Fixed: 24.4.1.
- Sensitive material: Superuser password.
- Flow and control defect: Login validation log contains cleartext password.
- Actors/conditions: Self-hosted superuser username/password login and log reader.
- Reported impact: Possible superuser login.
- Correction: Upgrade; reset exposed credentials.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.
