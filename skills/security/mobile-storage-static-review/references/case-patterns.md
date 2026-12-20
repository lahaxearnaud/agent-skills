# Published storage patterns (offline)

Consulted 2026-12-20. Original summaries of reports and maintainer fixes, not proof about audited code. A release fix is not a CVE; local/backup/script access and actual copies must be established. Transfer non-Flutter cases only if equivalent mechanism and platform conditions are supported.

## Flutter file_selector_android and image_picker_android

[CVE-2024-54461 / CVE-2024-54462](https://github.com/flutter/packages/security/advisories/GHSA-r465-vhm9-7r5h) (maintainer advisory; affected file_selector_android 0.5.1–0.5.1+11; image_picker_android 0.8.5+6–0.8.12+17; fixed 0.5.1+12 / 0.8.12+18). Provider filename unsanitized when constructing cache path; internal cache files may be overwritten. Cache integrity defect, not demonstrated disclosure or code execution. Upgrade both impacted packages; generate/validate names and constrain destination. Limits: Related same-mechanism advisories grouped; no inference all internal files accessible.

## flutter_secure_storage iOS/macOS readAll/deleteAll

[FSS-9.2.2-all](https://pub.dev/packages/flutter_secure_storage/changelog) (maintainer release fix; affected prior affected versions unspecified; fixed 9.2.2). Maintainer fixed malfunction of bulk read/delete. Possible residual items or incomplete inventory, no reported unauthorized read. Upgrade; trace deletion results and exact namespaces; handle failures. Limits: No CVE; changelog does not specify exact affected range or item condition.

## flutter_secure_storage iOS synchronizable deletion and accessibility migration

[FSS-9.2.4-sync-delete](https://pub.dev/packages/flutter_secure_storage/changelog) (maintainer release fix; affected prior affected versions unspecified; issue #849 reports 9.2.3 residual item; fixed 9.2.4; also noted in 10.0.0). Delete/deleteAll fix for synchronizable setting and migration fix for existing item with different accessibility. Potential retention or failed migration; no evidence of unauthorized reader, remote exploit or that #849 same root cause. Verify both old/new item attributes, delete scoped items and test migration separately. Limits: No CVE; group release notes because related Keychain lookup lifecycle; issue report not independently confirmed.

## flutter_secure_storage Android namespace wrapped key migration

[FSS-2482e34](https://github.com/juliansteenbakker/flutter_secure_storage/commit/2482e34e377cae7e6e082c0c0c867c2d5857a531) (maintainer code fix; affected switch legacy sharedPreferencesName to storageNamespace before fix; exact range not specified; fixed 11.1.0; related namespace recovery fixes 11.2.0). Data and markers remained while wrapped AES key stayed in old location; fix migrates/re-wraps key when target empty and retains source for rollback. Reads silently returned null; old data/key may still exist during migration, not proven disclosure. Verify old/new namespace, recovery copies and retirement/rollback policy. Limits: No CVE; retained source intentional; inability to read is not deletion.

## flutter_secure_storage Android cross-instance wipe

[FSS-PR-1266](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1266) (maintainer code fix; affected pre-fix shared file with separate prefixes, exact range unknown; fixed 11.2.0). Whole preferences file cleared and instance cache omitted prefix; fix scopes cleanup and cache key to prefix. Unrelated logical store data lost; integrity/availability, not disclosure. Upgrade; confirm all clear/reset paths scoped to account and namespace; no destructive broad cleanup. Limits: No CVE; no observed attack.

## flutter_secure_storage Darwin accessibility lookup

[FSS-PR-1269](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1269) (maintainer code fix; affected Darwin 0.3.x strict lookup per linked issue; package range unspecified; fixed flutter_secure_storage 11.2.0). Strict accessibility filter fails to find older item; fix checks classes. Missing read result despite retained item; logout/migration may miss old keys if relying on query. Inspect exact read/delete implementation and old classes; scoped migration/cleanup. Limits: No CVE; fix proves lookup issue, not unauthorized read or delete behavior.

## flutter_secure_storage Web asynchronous readAll

[FSS-web-2.1.1-readAll](https://pub.dev/packages/flutter_secure_storage_web/changelog) (maintainer release fix; affected prior range unspecified; fixed 2.1.1). Index iteration could skip entries; fix first snapshots keys. Incomplete inventory can affect migration or application cleanup relying on enumeration; no evidence deleteAll affected. Upgrade; snapshot keys and handle concurrent updates and failed operations; confirm deletion separately. Limits: No CVE; cleanup impact is reviewer inference.

## Mindwtr mobile

[GHSA-8x25-76x5-jgmr (CVE-2026-107857)](https://github.com/dongdongbh/Mindwtr/security/advisories/GHSA-8x25-76x5-jgmr) (maintainer advisory; affected <1.1.5; fixed 1.1.5). Cloud bearer token and WebDAV password written unencrypted to AsyncStorage SQLite. Token could permit read/write cloud tasks/attachments as reported. Upgrade; move secrets to suitable platform store; migrate and clear old representation. Limits: No claim arbitrary application reads sandbox or every backup is unencrypted.

## react-native-mmkv on Android

[GHSA-4jh3-6jhv-2mgp / CVE-2024-21668](https://github.com/margelo/react-native-mmkv/security/advisories/GHSA-4jh3-6jhv-2mgp) (maintainer advisory; affected <2.11.0; fixed 2.11.0). JS/native bridge logs encryption key. Key storage protection undermined if attacker obtains DB and key. Upgrade; never log key; rotate exposed key if appropriate, remove retained copies. Limits: Not iOS; ADB log access and DB access must be traced.

## react-native-keys

[CVE-2025-45001](https://github.com/advisories/GHSA-fj44-h6xw-896g) (GitHub Reviewed advisory; affected <=0.7.11; fixed none listed). Cipher information and encoded chunks are present together in native binary. Secret recovery reported through static inspection; backend impact conditional on credential privileges. Do not deliver privileged shared secrets; use server-held credentials, rotate/revoke exposed values. Limits: No actual binary analysis; public IDs not secrets.

## Datadog Android

[CVE-2026-47362](https://github.com/advisories/ghsa-98h7-6m49-37qg) (CVE record via unreviewed GHSA; affected unknown; fixed unknown). Room notification and recent-search SQLite stores lack application encryption per advisory. Operational metadata and sensitive query contents potentially readable; advisory calls it hardening. Minimize cache, enforce retention and backup exclusions; encrypt where threat policy requires with separately protected key. Limits: No fix/version or ordinary sandbox bypass reported; distinguish storage hardening from exploit.

## Gallagher Command Centre Mobile Client Android/iOS

[CVE-2025-47147](https://www.security.gallagher.com/en-GB/Security-Advisories/CVE-2025-47147) (vendor advisory; affected <9.40.123; fixed 9.40.123 threshold). Session token stored cleartext; vendor does not specify backend. Token extraction and limited-duration access reported possible; no active exploitation known to vendor. Upgrade; use correct credential store and bounded lifetime/revocation. Limits: Exact file path/backend not specified.

## Tasks.org Android

[CVE-2022-39349 / GHSA-8x58-cg74-8jg8](https://github.com/tasks/tasks/security/advisories/GHSA-8x58-cg74-8jg8) (maintainer advisory; affected before 12.7.1 and 13.0.1 in affected branches; fixed 12.7.1 / 13.0.1). Unvalidated file path caused copying private files to external storage. Sensitive notes/preferences, encrypted CalDAV credential material accessible under conditions. Upgrade; validate URI/source and copy destination, constrain share mechanisms. Limits: Android OS/target version affects external access; encrypted credential material not equivalent to plaintext.

## Nextcloud Android account removal

[CVE-2021-32658 / GHSA-g5gf-rmhm-wpxw](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-g5gf-rmhm-wpxw) (maintainer advisory; affected <3.16.1; fixed 3.16.1). Incomplete removal of sensitive material including E2EE keys. Residual local secrets; no automatic unauthorized remote access. Upgrade; await deletion, handle timeout and verify old account cache/key lifecycle. Limits: Exact residual file/reader unspecified.

## Nextcloud Android preferences sharing

[CVE-2021-32695 / GHSA-25m9-cf6c-qf2c](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-25m9-cf6c-qf2c) (maintainer advisory; affected <3.16.1; fixed 3.16.1). Sharing flow exposes private preference data to recipient. Limited private fields including push tokens and account name. Upgrade; restrict roots and URI grants; do not share preference files. Limits: Push token not necessarily account bearer; user interaction required.

## AliasVault app

[CVE-2026-2974](https://nvd.nist.gov/vuln/detail/cve-2026-2974) (CVE record plus reported issue; affected <=0.25.3; fixed 0.26.0). Authentication metadata and API tokens in preferences not excluded by backup rules. Exposure of session data; vendor says master password still required to decrypt vault. Upgrade; exclude specific secret-bearing file and verify cloud/device transfer rules, protect tokens. Limits: Android-specific XML issue; do not transpose to iOS or claim vault plaintext.

## Samsung Smart Switch

[CVE-2025-21060](https://nvd.nist.gov/vuln/detail/cve-2025-21060) (CVE record; affected <3.7.67.2; fixed 3.7.67.2). Backup copies of application data stored cleartext in transfer utility. Access to backup data reported possible. Upgrade utility; app review should exclude sensitive representations and evaluate actual backup destination. Limits: OS/utility defect, not proof app code at fault; backend details unknown.

## Keeper Password & Data Vault iOS

[Fox-IT-2013-Keeper-5.3](https://blog.fox-it.com/2013/04/05/security-advisory-unencrypted-storage-of-confidential-information-in-keeper-password-data-vault-v5-3-for-ios/) (firsthand research; affected 5.3 tested; earlier versions unknown; fixed 6.0 vendor-reported, not verified by researcher). TLS request data including master password and vault entries persisted unencrypted in native cache SQLite and WAL files across reboot. Confidentiality of local cache lost under filesystem access. Avoid caching sensitive responses/requests, purge existing copies, upgrade and rotate exposed credentials where warranted. Limits: Researcher did not verify fix/other platforms; OS behavior historical.

## Firefox ESR private IndexedDB

[CVE-2024-4767](https://www.mozilla.org/en-US/security/advisories/mfsa2024-22/) (vendor advisory; affected affected ESR before 115.11 with autostart private browsing option; exact introduction unknown; fixed ESR 115.11; related Firefox 126). Window close did not clear encrypted IndexedDB files; bug report says key in RAM only. Retention breach; recovering plaintext separately requires key/access conditions. Update browser; app must not rely solely on exit/UI for lifecycle. Limits: Browser implementation bug, not Flutter flaw; retained ciphertext not plaintext.

## Firefox iOS private browsing

[CVE-2020-12414](https://www.mozilla.org/en-US/security/advisories/mfsa2020-23/) (vendor advisory; affected before iOS app 27 (introduction unspecified); fixed 27). WKWebViewConfiguration lifecycle used incorrectly; private instance not discarded, IndexedDB persists. Private-mode data retained. Upgrade; review actual WebView data-store construction and teardown when persistence in scope. Limits: Not blanket WebView audit, no cross-origin breach shown.

## OpenC3 COSMOS open-source edition

[CVE-2024-47529 / GHSA-4xqv-47rm-37mm](https://github.com/advisories/ghsa-4xqv-47rm-37mm) (GitHub Reviewed advisory; affected <5.19.0; fixed 5.19.0). User password stored unencrypted in browser localStorage. Potential password disclosure through same-origin script access. Upgrade; never persist user password in script-readable storage. Limits: Enterprise edition excluded; separate XSS not inferred in Flutter Web.

## freeCodeCamp browser JWT

[GHSA-qf62-hv7h-v8m8](https://github.com/freeCodeCamp/freeCodeCamp/security/advisories/GHSA-qf62-hv7h-v8m8) (maintainer advisory; affected staging/production (no version); fixed staging/production per advisory; exact release unknown). JWT access token accessible in session storage/cookie; HttpOnly and Secure absent per report. Conditional session token theft; no direct XSS from storage. Use appropriate server-managed Secure/HttpOnly cookie where architecture permits; CSRF and expiry separately. Limits: No exact version or demonstrated generic XSS; cookie and Web Storage differ.

## Angular service worker

[CVE-2026-50184 / GHSA-95qp-cmmw-mgqv](https://github.com/advisories/GHSA-95qp-cmmw-mgqv) (GitHub Reviewed advisory; affected <=18.2.14; 19/20/21 next.0 to <19.2.23/20.3.22/21.2.15; 22 next.0 to <22.0.0-rc.2; fixed 19.2.23 / 20.3.22 / 21.2.15 / 22.0.0-rc.2; none listed for <=18). Request reconstruction drops credentials/cache mode; private response may persist in client cache. Potential post-logout private state, plus unintended credentials under separate conditions. Upgrade, exclude sensitive dynamic responses from worker cache, invalidate scoped storage. Limits: Applicability to Flutter Web relies on actual worker, not Angular installed elsewhere.
