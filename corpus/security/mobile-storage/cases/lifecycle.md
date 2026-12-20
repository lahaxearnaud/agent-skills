# lifecycle — 11 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-004 — flutter_secure_storage iOS/macOS readAll/deleteAll

- Source: [FSS-9.2.2-all](https://pub.dev/packages/flutter_secure_storage/changelog) (maintainer release fix; publication date not specified in entry; consulted 2026-12-20). 
- Evidence: Maintainer changelog entry consulted; not a vulnerability advisory.
- Affected: prior affected versions unspecified. Fixed: 9.2.2.
- Actor/conditions: App relies on readAll/deleteAll for inventory or deletion.
- Mechanism: Maintainer fixed malfunction of bulk read/delete.
- Attributed effect: Possible residual items or incomplete inventory, no reported unauthorized read.
- Control: Upgrade; trace deletion results and exact namespaces; handle failures.
- Limits: No CVE; changelog does not specify exact affected range or item condition.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-005 — flutter_secure_storage iOS synchronizable deletion and accessibility migration

- Source: [FSS-9.2.4-sync-delete](https://pub.dev/packages/flutter_secure_storage/changelog) (maintainer release fix; publication date not specified in entry; consulted 2026-12-20). [Related source 1](https://github.com/juliansteenbakker/flutter_secure_storage/issues/849). 
- Evidence: Maintainer changelog entry consulted; not a vulnerability advisory.
- Affected: prior affected versions unspecified; issue #849 reports 9.2.3 residual item. Fixed: 9.2.4; also noted in 10.0.0.
- Actor/conditions: App uses synchronizable Keychain items and/or updates same key with changed accessibility.
- Mechanism: Delete/deleteAll fix for synchronizable setting and migration fix for existing item with different accessibility.
- Attributed effect: Potential retention or failed migration; no evidence of unauthorized reader, remote exploit or that #849 same root cause.
- Control: Verify both old/new item attributes, delete scoped items and test migration separately.
- Limits: No CVE; group release notes because related Keychain lookup lifecycle; issue report not independently confirmed.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-006 — flutter_secure_storage Web prefix-aware deletion

- Source: [FSS-web-prefix-5.0.0-beta.4](https://pub.dev/packages/flutter_secure_storage/changelog) (maintainer release fix; publication date not specified in entry; consulted 2026-12-20). 
- Evidence: Maintainer changelog entry consulted; not a vulnerability advisory.
- Affected: earlier Web beta; exact range unknown. Fixed: 5.0.0-beta.4.
- Actor/conditions: Caller deletes prefixed stored value using affected implementation.
- Mechanism: Removal omitted storage prefix; maintainer added correct prefix.
- Attributed effect: Item could remain after logical deletion.
- Control: Upgrade; verify actual keys cleared in chosen storage and namespaces.
- Limits: No CVE or actual access event; backend-specific.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-007 — flutter_secure_storage Android namespace wrapped key migration

- Source: [FSS-2482e34](https://github.com/juliansteenbakker/flutter_secure_storage/commit/2482e34e377cae7e6e082c0c0c867c2d5857a531) (maintainer code fix; publication 2026-09-10 (release); consulted 2026-12-20). 
- Evidence: Maintainer merged change and release notes consulted.
- Affected: switch legacy sharedPreferencesName to storageNamespace before fix; exact range not specified. Fixed: 11.1.0; related namespace recovery fixes 11.2.0.
- Actor/conditions: Changing storage namespace with same name and existing encrypted entries.
- Mechanism: Data and markers remained while wrapped AES key stayed in old location; fix migrates/re-wraps key when target empty and retains source for rollback.
- Attributed effect: Reads silently returned null; old data/key may still exist during migration, not proven disclosure.
- Control: Verify old/new namespace, recovery copies and retirement/rollback policy.
- Limits: No CVE; retained source intentional; inability to read is not deletion.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-008 — flutter_secure_storage Android cross-instance wipe

- Source: [FSS-PR-1266](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1266) (maintainer code fix; publication 2026-09-14; consulted 2026-12-20). 
- Evidence: Maintainer merged change and release notes consulted.
- Affected: pre-fix shared file with separate prefixes, exact range unknown. Fixed: 11.2.0.
- Actor/conditions: Multiple logical stores share preference filename/namespace with distinct key prefixes; deleteAll or reset/algorithm mismatch.
- Mechanism: Whole preferences file cleared and instance cache omitted prefix; fix scopes cleanup and cache key to prefix.
- Attributed effect: Unrelated logical store data lost; integrity/availability, not disclosure.
- Control: Upgrade; confirm all clear/reset paths scoped to account and namespace; no destructive broad cleanup.
- Limits: No CVE; no observed attack.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-009 — flutter_secure_storage Darwin accessibility lookup

- Source: [FSS-PR-1269](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1269) (maintainer code fix; publication 2026-09-14; consulted 2026-12-20). [Related source 1](https://github.com/juliansteenbakker/flutter_secure_storage/issues/1158). 
- Evidence: Maintainer merged change and release notes consulted.
- Affected: Darwin 0.3.x strict lookup per linked issue; package range unspecified. Fixed: flutter_secure_storage 11.2.0.
- Actor/conditions: Read existing item with different accessibility class from query.
- Mechanism: Strict accessibility filter fails to find older item; fix checks classes.
- Attributed effect: Missing read result despite retained item; logout/migration may miss old keys if relying on query.
- Control: Inspect exact read/delete implementation and old classes; scoped migration/cleanup.
- Limits: No CVE; fix proves lookup issue, not unauthorized read or delete behavior.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-010 — flutter_secure_storage Web asynchronous readAll

- Source: [FSS-web-2.1.1-readAll](https://pub.dev/packages/flutter_secure_storage_web/changelog) (maintainer release fix; publication date not specified in entry; consulted 2026-12-20). 
- Evidence: Maintainer changelog entry consulted; not a vulnerability advisory.
- Affected: prior range unspecified. Fixed: 2.1.1.
- Actor/conditions: Storage modified concurrently while async decryption loops over entries.
- Mechanism: Index iteration could skip entries; fix first snapshots keys.
- Attributed effect: Incomplete inventory can affect migration or application cleanup relying on enumeration; no evidence deleteAll affected.
- Control: Upgrade; snapshot keys and handle concurrent updates and failed operations; confirm deletion separately.
- Limits: No CVE; cleanup impact is reviewer inference.
- Transfer: Direct Flutter plugin behavior; establish resolved target backend and caller.

## MS-019 — Nextcloud Android account removal

- Source: [CVE-2021-32658 / GHSA-g5gf-rmhm-wpxw](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-g5gf-rmhm-wpxw) (maintainer advisory; publication 2021-06-08; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <3.16.1. Fixed: 3.16.1.
- Actor/conditions: Account removal hits timeout during cleanup.
- Mechanism: Incomplete removal of sensitive material including E2EE keys.
- Attributed effect: Residual local secrets; no automatic unauthorized remote access.
- Control: Upgrade; await deletion, handle timeout and verify old account cache/key lifecycle.
- Limits: Exact residual file/reader unspecified.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-026 — Firefox ESR private IndexedDB

- Source: [CVE-2024-4767](https://www.mozilla.org/en-US/security/advisories/mfsa2024-22/) (vendor advisory; publication 2024-05-14; consulted 2026-12-20). [Related source 1](https://bugzilla.mozilla.org/show_bug.cgi?id=1878577). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: affected ESR before 115.11 with autostart private browsing option; exact introduction unknown. Fixed: ESR 115.11; related Firefox 126.
- Actor/conditions: Private browsing autostart enabled, non-default; local forensic access.
- Mechanism: Window close did not clear encrypted IndexedDB files; bug report says key in RAM only.
- Attributed effect: Retention breach; recovering plaintext separately requires key/access conditions.
- Control: Update browser; app must not rely solely on exit/UI for lifecycle.
- Limits: Browser implementation bug, not Flutter flaw; retained ciphertext not plaintext.
- Transfer: Transfer to Flutter Web only if same storage API/worker/browser mechanism and conditions are present.

## MS-027 — Firefox iOS private browsing

- Source: [CVE-2020-12414](https://www.mozilla.org/en-US/security/advisories/mfsa2020-23/) (vendor advisory; publication 2020-06-25; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: before iOS app 27 (introduction unspecified). Fixed: 27.
- Actor/conditions: User exits private browsing.
- Mechanism: WKWebViewConfiguration lifecycle used incorrectly; private instance not discarded, IndexedDB persists.
- Attributed effect: Private-mode data retained.
- Control: Upgrade; review actual WebView data-store construction and teardown when persistence in scope.
- Limits: Not blanket WebView audit, no cross-origin breach shown.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-033 — Firefox file-print preference retention

- Source: [CVE-2021-29960](https://www.mozilla.org/en-US/security/advisories/mfsa2021-23/) (vendor advisory; publication 2021-06-01; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: before Firefox 89; introduction unspecified. Fixed: 89.
- Actor/conditions: Printing from private browsing; filename suggested from page title.
- Mechanism: Last filename persisted in preferences irrespective of private mode.
- Attributed effect: Private page title may be written to disk.
- Control: Upgrade; track derived metadata and prevent private-session persistence.
- Limits: Not proof of actual title access nor Flutter app flaw.
- Transfer: Transfer to Flutter Web only if same storage API/worker/browser mechanism and conditions are present.
