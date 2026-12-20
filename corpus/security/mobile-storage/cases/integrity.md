# integrity — 3 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-001 — Flutter shared_preferences_android

- Source: [GHSA-3hpf-ff72-j67p](https://github.com/flutter/packages/security/advisories/GHSA-3hpf-ff72-j67p) (maintainer advisory; publication 2024-12-06; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: 2.3.3. Fixed: 2.3.4.
- Actor/conditions: Local actor with high privileges able to replace preference file; special serialized prefixes processed when loaded.
- Mechanism: Unsafe deserialization of preference values into classes.
- Attributed effect: Code execution reported with local file replacement; not a plaintext credential disclosure.
- Control: Upgrade; treat persisted data as untrusted and avoid unsafe typed deserialization.
- Limits: No claim ordinary app can overwrite sandbox.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-002 — Flutter file_selector_android and image_picker_android

- Source: [CVE-2024-54461 / CVE-2024-54462](https://github.com/flutter/packages/security/advisories/GHSA-r465-vhm9-7r5h) (maintainer advisory; publication 2024-12; consulted 2026-12-20). [Related source 1](https://github.com/flutter/packages/security/advisories/GHSA-98v2-f47x-89xw). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: file_selector_android 0.5.1–0.5.1+11; image_picker_android 0.8.5+6–0.8.12+17. Fixed: 0.5.1+12 / 0.8.12+18.
- Actor/conditions: Malicious document provider installed locally; user selects a file/image.
- Mechanism: Provider filename unsanitized when constructing cache path; internal cache files may be overwritten.
- Attributed effect: Cache integrity defect, not demonstrated disclosure or code execution.
- Control: Upgrade both impacted packages; generate/validate names and constrain destination.
- Limits: Related same-mechanism advisories grouped; no inference all internal files accessible.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-003 — Flutter file_picker Android

- Source: [CVE-2026-38093](https://github.com/advisories/GHSA-r2rg-pm28-j8gw) (CVE record via unreviewed GHSA; publication 2026-08-28; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: through 10.3.10 per description. Fixed: unknown.
- Actor/conditions: Malicious local document provider returns unsafe display name to Android copy code.
- Mechanism: Cache destination path constructed from provider display name; can create outside intended cache within internal storage; existing file check prevents overwrite.
- Attributed effect: Unauthorized file creation, storage integrity; no arbitrary overwrite or disclosure demonstrated.
- Control: Use fixed build if established; choose safe generated filename, check normalized destination; review later readers.
- Limits: Advisory package metadata unknown; no independent code execution.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.
