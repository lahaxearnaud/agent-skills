# gadget — 7 public records

Original summaries, sources consulted 2026-12-20 and 2026-12-28. The evidence is reported by the cited sources, not independently reproduced. Read package-specific version ranges in the linked source. [Index](../README.md).

## PP-054 — Handlebars runtime partial resolution

- Source: [GHSA-2qvq-rjwj-gvw9](https://github.com/advisories/GHSA-2qvq-rjwj-gvw9) (GitHub Reviewed advisory; published Mar 26, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 4.0.0–<4.7.9. Fixed: 4.7.9.
- Actor/input: separate prototype pollution already controls a referenced partial name
- Mechanism: Plain lookup on options.partials accepts inherited body, warning does not stop rendering.
- Scope: existing shared pollution consumed
- Attributed effect: Unescaped partial output may lead to XSS when rendered; no independent source.
- Control: Upgrade and require own partial lookup; fix writer separately.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-055 — Axios HTTP adapter read-side

- Source: [GHSA-q8qp-cvcw-x6jj](https://github.com/axios/axios/security/advisories/GHSA-q8qp-cvcw-x6jj) (maintainer advisory; published Apr 24, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: >=1.0.0 (metadata; upgrade threshold). Fixed: >=1.15.2.
- Actor/input: separate prototype mutation in process then affected outbound request
- Mechanism: Direct config property reads accept inherited options; selective own helper did not cover all reads.
- Scope: existing shared pollution consumed
- Attributed effect: Request/credential/options integrity effects reported; callback injection needs callable value, not generic JSON.
- Control: Upgrade; build own validated config, remove writer.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-056 — DOMPurify USE_PROFILES

- Source: [GHSA-cj63-jhhr-wcxv](https://github.com/advisories/GHSA-cj63-jhhr-wcxv) (GitHub Reviewed advisory; published Apr 1, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=3.3.1. Fixed: 3.3.2.
- Actor/input: prior Array.prototype pollution plus USE_PROFILES sanitizer and DOM rendering
- Mechanism: Allowlist is recreated as an array; inherited property is treated as allowed attribute.
- Scope: existing Array.prototype pollution consumed
- Attributed effect: Sanitizer bypass and XSS shown conditionally; not independent writer.
- Control: Upgrade; validate own allowlist members, remove pollution source.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-057 — protobufjs generated code gadget

- Source: [GHSA-75px-5xx7-5xc7](https://github.com/protobufjs/protobuf.js/security/advisories/GHSA-75px-5xx7-5xc7) (maintainer advisory; published May 12, 2026; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: <=7.5.5; 8.0.0–8.0.1. Fixed: 7.5.6; 8.0.2.
- Actor/input: separate Object.prototype write, then affected encoder/decoder generation
- Mechanism: Inherited type-table entry influences generated code.
- Scope: existing shared pollution consumed
- Attributed effect: Arbitrary execution reported given prior primitive, property and generation conditions; not standalone.
- Control: Upgrade; fix primitive and use own/null tables.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-058 — Vue I18n optimized AST consumption

- Source: [GHSA-9r9m-ffp6-9x4v](https://github.com/intlify/vue-i18n/security/advisories/GHSA-9r9m-ffp6-9x4v) (maintainer advisory; published Nov 28, 2024; consulted 2026-12-20). 
- Evidence: Advisory description, affected/patched versions and impact consulted where present; no reproduction.
- Affected: 9.3.0–10.0.4; package ranges differ. Fixed: 9.14.2; 10.0.5.
- Actor/input: prior prototype contamination + affected translation AST path
- Mechanism: Optimized message AST property resolved via polluted prototype and rendered unsafely in report.
- Scope: prior shared pollution consumed
- Attributed effect: Vendor reports XSS; dependency alone insufficient, normal precompiled AST may contain own field.
- Control: Upgrade; validate trusted AST and prevent upstream pollution.
- Limits: Source-reported mechanism; application exposure, runtime, exact own/inherited reads and secondary effects must be established locally; no target execution.

## PP-061 — Nodemailer forced message restriction merge

- Source: [GHSA-cmwp-c7pw-77gh](https://github.com/nodemailer/nodemailer/security/advisories/GHSA-cmwp-c7pw-77gh) (maintainer advisory; published 2026-12-25; consulted 2026-12-28).
- Evidence: Advisory's mechanism, version ranges and conditions read; no execution.
- Affected: <=11.0.0. Fixed: 11.0.1.
- Actor/input: Separate prior shared prototype write with relevant restriction value, then affected message processing.
- Mechanism: Inherited membership triggers forced copy over message policy and suppresses defaults restoration.
- Scope: existing shared pollution consumed; inherited value becomes own option
- Attributed effect: Maintainer reports possible weakening of file/URL access and recipient restrictions when gated paths are reachable.
- Control: Upgrade; own validated option presence and final trusted monotonic restriction enforcement; fix writer separately.
- Limits: Own trusted transport restriction shadows inherited setting; direct MailComposer outside this merge. Reporter tested 10.6.8; application input, attachment read/delivery and recipient effects require local evidence.

## PP-062 — Nodemailer connection URL restriction parser

- Source: [GHSA-hx48-g5f7-gf47](https://github.com/nodemailer/nodemailer/security/advisories/GHSA-hx48-g5f7-gf47) (maintainer advisory; published 2026-12-26; consulted 2026-12-28).
- Evidence: Advisory's parser, version ranges and conditions read; no execution.
- Affected: >=3.0.0, <=11.3.0. Fixed: 11.3.1.
- Actor/input: Separate prior pollution before transport construction; trusted restriction expressed via connection URL.
- Mechanism: Inherited key satisfies duplicate membership check, suppressing explicit restriction despite prototype-key filtering.
- Scope: existing shared pollution consumed at separate configuration construction stage
- Attributed effect: Maintainer reports bypass of restriction options in URL configuration; downstream consequence depends on consumed flags and operation.
- Control: Upgrade; own presence/safe record construction; restrict URL option schema and enforce trusted restrictions across all config forms.
- Limits: Distinct read-side stage from PP-061, not independent writer. Report tests 11.0.0–11.3.0; earlier ranges source-reported. Own trusted typed config avoids this path; file/network/delivery or TLS consequence must be proved separately.
