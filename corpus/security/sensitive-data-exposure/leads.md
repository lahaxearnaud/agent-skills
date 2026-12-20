# Excluded and adjacent cases

Consulted 2026-12-20; not counted in the 53-case corpus.

- [Payload field-access filtering](https://github.com/payloadcms/payload/security/advisories/GHSA-xgv3-crq2-6f69): authentication responses bypass existing property access rules; primarily authorization/BOPLA, not counted as simple serialization excess.
- [Vite .map traversal](https://github.com/advisories/GHSA-4w7w-66w2-5vf9): source maps outside allowed root can be read under specific conditions; primary path-traversal mechanism. Distinguish from public build artifact placement.
- [http-cache-semantics disputed report](https://github.com/github/advisory-database/issues/10139): disputed root cause; not considered established.
- [Flutter issue #142683](https://github.com/flutter/flutter/issues/142683): initial lead for cross-app log read; not validated as a specific Flutter disclosure.
- [Node.js proxy error report](https://github.com/advisories/GHSA-8669-428h-mj7x): unreviewed and fixed version unresolved; lead, not counted.
- [API Platform secured properties](https://advisories.gitlab.com/composer/api-platform/core/CVE-2023-25575/): authorization policy enforcement, adjacent; not independently assessed here.
- No secret validity checks, no live impacted endpoints, no copied payload or credential. Synthetic scenarios live only in maintenance.
