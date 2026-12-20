# telemetry (4 cases)

Consulted 2026-12-20. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-010 — OpenTelemetry Java JDBC instrumentation

- Source: [GHSA-rwqx-fvqh-6wm4](https://github.com/advisories/GHSA-rwqx-fvqh-6wm4), published Jun 9, 2026; GitHub Reviewed advisory.
- Affected: <2.28.0-alpha. Fixed: 2.28.0-alpha.
- Sensitive material: DB password.
- Flow and control defect: SQL CONNECT sanitization misses double-quoted password; span export.
- Actors/conditions: Affected instrumentation, statement and span reader.
- Reported impact: Credential exposure through traces.
- Correction: Upgrade; sanitize before export.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-016 — OpenTelemetry JS instrumentation-http

- Source: [GHSA-3v2p-hm54-8qcq](https://github.com/advisories/GHSA-3v2p-hm54-8qcq), published Nov 9, 2026; GitHub Reviewed advisory.
- Affected: 0.204.0–<0.222.0. Fixed: 0.222.0.
- Sensitive material: Signed URL query credentials.
- Flow and control defect: Inbound spans record query values; redactedQueryParams only applied outgoing.
- Actors/conditions: Instrumented service receives credentials in query; trace reader.
- Reported impact: Signed URL access while valid.
- Correction: Upgrade; redact incoming queries, verify custom names.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-044 — Sentry JavaScript SDKs

- Source: [GHSA-6465-jgvq-jhgp](https://github.com/getsentry/sentry-javascript/security/advisories/GHSA-6465-jgvq-jhgp), published Nov 24, 2025; maintainer advisory.
- Affected: 10.11.0–<10.27.0. Fixed: 10.27.0.
- Sensitive material: Authorization and Cookie headers.
- Flow and control defect: Node instrumentation includes headers in spans when sendDefaultPii enabled; server scrubbing shares faulty matcher.
- Actors/conditions: SDK configuration enabled plus trace backend/readers.
- Reported impact: Unintended credential transfer; scope and lifetime depend on data.
- Correction: Upgrade SDKs; disable flag if necessary; scrub client-side.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-050 — OpenTelemetry Go exporter

- Source: [GHSA-8wmf-6v46-5gfg](https://github.com/open-telemetry/opentelemetry-go/security/advisories/GHSA-8wmf-6v46-5gfg), published Sep 2, 2026; maintainer advisory.
- Affected: 1.5.0–1.44.0. Fixed: 1.45.0.
- Sensitive material: Collector config, credentials in Zipkin URL.
- Flow and control defect: TracerProvider INFO log serializes exporter configuration including complete Zipkin URL.
- Actors/conditions: Custom internal INFO logger plus unauthorized log reader; default logger does not emit.
- Reported impact: Collector address and embedded URL credentials visible; not OTLP headers, keys or span data.
- Correction: Strip URL-sensitive parts; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.
