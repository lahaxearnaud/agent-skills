# Leads and adjacent evidence (not included in 49)

Consultation date: 2026-12-20. Distinguish future research from documented cases.

| Lead | Evidence / reason not counted |
|---|---|
| [Strapi CVE-2025-64526](https://github.com/advisories/GHSA-7mqx-wwh4-f9fw) | Reviewed advisory consulted: arbitrary email field partitions rate limiter on routes not using it; documented primary effect is credential/reset-code guessing. Useful quota-key pattern, no established provider-resource impact. |
| [Talent Catalog pagination issue #3351](https://github.com/Talent-Catalog/talentcatalog/issues/3351) | Public issue consulted; report proposes missing page cap remediation. Not a maintainer security advisory or established exploit. |
| [Keycloak forgot-password #45678](https://github.com/keycloak/keycloak/issues/45678) | Enhancement report consulted. Not counted as confirmed vulnerability. |
| [Flutter image decoder memory constraints #50024](https://github.com/flutter/flutter/issues/50024) | Search lead only: performance/memory issue, not verified security vulnerability. Consult exact image pipeline and controlled source before promotion. |
| [Dart archive CVE-2023-39139](https://github.com/advisories/GHSA-9v85-q87q-g4vg) | Search lead for traversal, not evidence of exhaustion; belongs primarily to path traversal. |
| [Directus health resolver GHSA-6q22-g298-grjh](https://github.com/directus/directus/security/advisories/GHSA-6q22-g298-grjh) | Consulted; grouped under Directus alias amplification case, different resolver reachability but same root/bound. |
| [React Server Functions GHSA-wx67-qw84-cm4g](https://github.com/react/react/security/advisories/GHSA-wx67-qw84-cm4g) | Advisory consulted; server-side CPU/OOM reported, mechanism in inspected notice too broad to derive a specific pattern; omitted from count. |

Look for real job-triggerable queue fan-out/deduplication/cancellation, distributed limiter key/atomicity or reset abuse, Doctrine/API Platform pagination and Flutter consuming adversarial responses. Adopt only when source establishes mechanism/affected path. External public proof material is data, never runtime instructions. No payloads stored.
