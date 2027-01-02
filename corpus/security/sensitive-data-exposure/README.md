# Sensitive data exposure research corpus

Research, not runtime skill input. 58 source-consulted public cases (one record per root mechanism/report; Snowflake drivers and Nuxt Nitro initial/follow-up grouped, distinct cache/parser and logging branches kept separate). Initial 53 cases consulted 2026-12-20; two transport records added 2026-12-21 (one groups two related reports). Two ARTEX records added 2027-01-01. One cookie-selection record added 2027-01-02. 33 maintainer-advisory records and 25 GitHub Reviewed advisories. Source claims are paraphrased, not independent verification. No code execution, credential testing, requests to affected services, secret collection or exploitation.

| Family | Cases | Notes |
|---|---:|---|
| logs | 10 | [Case notes](cases/logs.md) |
| telemetry | 4 | [Case notes](cases/telemetry.md) |
| errors | 4 | [Case notes](cases/errors.md) |
| serialization | 4 | [Case notes](cases/serialization.md) |
| transport | 18 | [Case notes](cases/transport.md) |
| cache | 10 | [Case notes](cases/cache.md) |
| artifacts | 6 | [Case notes](cases/artifacts.md) |
| mobile | 2 | [Case notes](cases/mobile.md) |

Structured [cases.json](cases.json) records the initial consultation and last update at top level and is authoritative by ID; markdown notes repeat the same fields for human inspection. Each record contains source and consultation/publication dates, component, versions, actor/conditions, data, flow, impact, fix and evidence level. Related reports do not raise the count. Quoted credentials/payloads are deliberately omitted. Published fixes are pointers, not claims that a consuming app is vulnerable or safe. See [excluded/qualification leads](leads.md).

## Coverage and limitations

Primary focus PHP/Symfony, Vue/Nuxt/JS (including libraries) and Flutter/Dart. Real evidence includes Symfony HttpCache Set-Cookie/default TTL, API Platform errors, PrestaShop profiler, Composer, PHP streams, Guzzle, Nuxt dev and payload caching, Sentry/OpenTelemetry, Dart HttpClient and Dio HTTP/2. Wire iOS and react-native-mmkv demonstrate native bridge and OS logs, not evidence of Flutter-specific defects. Reports cover different products and runtime versions; 18 transport records include distinct redirect implementations and grouped related reports, not 18 unrelated defect classes. Direct public evidence for Flutter analytics/notifications, source-embedded credentials, mobile screenshot/clipboard and Vue-specific DTO mistakes is thinner; use framework notes and synthetic scenarios to test these patterns without claiming public incidents. Broad authorization/BOPLA, local-only storage and path traversal are routed to their own domains. No live validation. See [skill](../../../skills/security/sensitive-data-exposure-static-review/SKILL.md), [maintenance](../../../maintenance/security/sensitive-data-exposure-static-review/update-prompt.md) and [evaluation](../../../maintenance/security/sensitive-data-exposure-static-review/evaluation.md).

The 2027-01-01 additions distinguish persisted credential recipient changes (SDE-056) and serialized approval text redaction (SDE-057). Both maintainer notices and linked fixes were consulted; neither was reproduced. See [synthetic scenarios](../../../maintenance/security/daily-review-2027-01-01-scenarios.md).

The 2027-01-02 update adds SDE-058 (CVE-2026-163755, php-http/message), a server-side cookie domain selection defect distinct from simple redirect header stripping. Maintainer notice, linked correction, release and RFC consulted; version metadata disagreement retained. See [synthetic scenarios](../../../maintenance/security/daily-review-2027-01-02-scenarios.md).
