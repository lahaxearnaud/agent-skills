# Corpus de stockage et persistance mobile

Snapshot au 2026-12-20 : **33 cas publics documentés**, dont 10 Flutter/Dart/plugins, 18 Android/iOS natifs ou frameworks mobiles transposables, 5 Web/navigateur. Sept cas Flutter sont des correctifs de cycle de vie documentés par le mainteneur (pas sept CVE), notamment suppression, requête Keychain, migration/namespace et énumération. Trois cas Flutter sont des rapports de sécurité sur l'intégrité de la persistance et des caches ; les deux CVE similaires file_selector/image_picker sont regroupées. Le corpus comprend des avis éditeurs/mainteneurs/recherche, des enregistrements CVE et quelques avis non reviewed dont la description matérielle a été consultée ; ils ne sont pas assimilés à des correctifs vérifiés. Les sources exactes, versions connues et lacunes sont conservées.

Le nombre de publications spécialisées Flutter sur confidentialité locale est limité. Ne pas inventer d'incident Flutter ; les cas Android/iOS/Web apportent un mécanisme à vérifier sur la frontière native ou Web effective. Certains cas historiques concernent l'OS/navigateur et non un bug d'application : ils montrent les limites d'une hypothèse de protection et ne prouvent pas de CVE Flutter. Le cas Datadog est une observation de durcissement selon l'avis, pas un contournement du sandbox. Les accès privilégiés restent des préconditions, non des présupposés.

| Famille | Cas | Fiches |
|---|---:|---|
| integrity | 3 | [Fiches](cases/integrity.md) |
| lifecycle | 11 | [Fiches](cases/lifecycle.md) |
| cleartext | 5 | [Fiches](cases/cleartext.md) |
| key | 1 | [Fiches](cases/key.md) |
| embedded | 2 | [Fiches](cases/embedded.md) |
| boundary | 5 | [Fiches](cases/boundary.md) |
| backup | 2 | [Fiches](cases/backup.md) |
| cache | 3 | [Fiches](cases/cache.md) |
| logs | 1 | [Fiches](cases/logs.md) |

- [Données JSON](cases.json) : identifiant, source, niveau de preuve, dates, versions, acteur, représentation/mécanisme, impact attribué, contrôle, limites, justification de transfert.
- [Pistes et cas voisins non comptés](leads.md).
- [Skill autonome](../../../skills/security/mobile-storage-static-review/SKILL.md) ; [maintenance](../../../maintenance/security/mobile-storage-static-review/update-prompt.md) ; [scénarios](../../../maintenance/security/mobile-storage-static-review/evaluation-scenarios.md) ; [bilan](../../../maintenance/security/mobile-storage-static-review/evaluation.md).
- [Provenance](../../../PROVENANCE.md). Aucun secret réel, charge, extraction, décompilation ou exécution d'application. Sources paraphrasées; pas de mesures d'exploitation.

## Index par cas

| ID | Technologie | Source | Catégorie |
|---|---|---|---|
| MS-001 | Flutter shared_preferences_android | [GHSA-3hpf-ff72-j67p](https://github.com/flutter/packages/security/advisories/GHSA-3hpf-ff72-j67p) | integrity / flutter |
| MS-002 | Flutter file_selector_android and image_picker_android | [CVE-2024-54461 / CVE-2024-54462](https://github.com/flutter/packages/security/advisories/GHSA-r465-vhm9-7r5h) | integrity / flutter |
| MS-003 | Flutter file_picker Android | [CVE-2026-38093](https://github.com/advisories/GHSA-r2rg-pm28-j8gw) | integrity / flutter |
| MS-004 | flutter_secure_storage iOS/macOS readAll/deleteAll | [FSS-9.2.2-all](https://pub.dev/packages/flutter_secure_storage/changelog) | lifecycle / flutter |
| MS-005 | flutter_secure_storage iOS synchronizable deletion and accessibility migration | [FSS-9.2.4-sync-delete](https://pub.dev/packages/flutter_secure_storage/changelog) | lifecycle / flutter |
| MS-006 | flutter_secure_storage Web prefix-aware deletion | [FSS-web-prefix-5.0.0-beta.4](https://pub.dev/packages/flutter_secure_storage/changelog) | lifecycle / flutter |
| MS-007 | flutter_secure_storage Android namespace wrapped key migration | [FSS-2482e34](https://github.com/juliansteenbakker/flutter_secure_storage/commit/2482e34e377cae7e6e082c0c0c867c2d5857a531) | lifecycle / flutter |
| MS-008 | flutter_secure_storage Android cross-instance wipe | [FSS-PR-1266](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1266) | lifecycle / flutter |
| MS-009 | flutter_secure_storage Darwin accessibility lookup | [FSS-PR-1269](https://github.com/juliansteenbakker/flutter_secure_storage/pull/1269) | lifecycle / flutter |
| MS-010 | flutter_secure_storage Web asynchronous readAll | [FSS-web-2.1.1-readAll](https://pub.dev/packages/flutter_secure_storage_web/changelog) | lifecycle / flutter |
| MS-011 | Mindwtr mobile | [GHSA-8x25-76x5-jgmr (CVE-2026-107857)](https://github.com/dongdongbh/Mindwtr/security/advisories/GHSA-8x25-76x5-jgmr) | cleartext / native |
| MS-012 | react-native-mmkv on Android | [GHSA-4jh3-6jhv-2mgp / CVE-2024-21668](https://github.com/margelo/react-native-mmkv/security/advisories/GHSA-4jh3-6jhv-2mgp) | key / native |
| MS-013 | react-native-keys | [CVE-2025-45001](https://github.com/advisories/GHSA-fj44-h6xw-896g) | embedded / native |
| MS-014 | Datadog Android | [CVE-2026-47362](https://github.com/advisories/ghsa-98h7-6m49-37qg) | cleartext / native |
| MS-015 | Gallagher Command Centre Mobile Client Android/iOS | [CVE-2025-47147](https://www.security.gallagher.com/en-GB/Security-Advisories/CVE-2025-47147) | cleartext / native |
| MS-016 | Gardyn mobile app | [CVE-2025-10681](https://github.com/cisagov/CSAF/blob/develop/csaf_files/OT/white/2026/icsa-26-055-03.json) | embedded / native |
| MS-017 | Tasks.org Android | [CVE-2022-39349 / GHSA-8x58-cg74-8jg8](https://github.com/tasks/tasks/security/advisories/GHSA-8x58-cg74-8jg8) | boundary / native |
| MS-018 | Element Android | [CVE-2024-26132 / GHSA-8wj9-cx7h-pvm4](https://github.com/element-hq/element-android/security/advisories/GHSA-8wj9-cx7h-pvm4) | boundary / native |
| MS-019 | Nextcloud Android account removal | [CVE-2021-32658 / GHSA-g5gf-rmhm-wpxw](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-g5gf-rmhm-wpxw) | lifecycle / native |
| MS-020 | Nextcloud Android preferences sharing | [CVE-2021-32695 / GHSA-25m9-cf6c-qf2c](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-25m9-cf6c-qf2c) | boundary / native |
| MS-021 | Nextcloud News Android | [CVE-2021-41256 / GHSA-2q9v-q3cc-h9f3](https://securitylab.github.com/advisories/GHSL-2021-1033_Nextcloud_News_for_Android/) | boundary / native |
| MS-022 | AliasVault app | [CVE-2026-2974](https://nvd.nist.gov/vuln/detail/cve-2026-2974) | backup / native |
| MS-023 | Samsung Smart Switch | [CVE-2025-21060](https://nvd.nist.gov/vuln/detail/cve-2025-21060) | backup / native |
| MS-024 | Security Camera CZ Android | [CVE-2019-12763](https://nvd.nist.gov/vuln/detail/cve-2019-12763) | boundary / native |
| MS-025 | Keeper Password & Data Vault iOS | [Fox-IT-2013-Keeper-5.3](https://blog.fox-it.com/2013/04/05/security-advisory-unencrypted-storage-of-confidential-information-in-keeper-password-data-vault-v5-3-for-ios/) | cache / native |
| MS-026 | Firefox ESR private IndexedDB | [CVE-2024-4767](https://www.mozilla.org/en-US/security/advisories/mfsa2024-22/) | lifecycle / web |
| MS-027 | Firefox iOS private browsing | [CVE-2020-12414](https://www.mozilla.org/en-US/security/advisories/mfsa2020-23/) | lifecycle / native |
| MS-028 | Apple CFNetwork private browsing cache | [CVE-2014-4460](https://support.apple.com/en-la/103651) | cache / native |
| MS-029 | OpenC3 COSMOS open-source edition | [CVE-2024-47529 / GHSA-4xqv-47rm-37mm](https://github.com/advisories/ghsa-4xqv-47rm-37mm) | cleartext / web |
| MS-030 | freeCodeCamp browser JWT | [GHSA-qf62-hv7h-v8m8](https://github.com/freeCodeCamp/freeCodeCamp/security/advisories/GHSA-qf62-hv7h-v8m8) | cleartext / web |
| MS-031 | Angular service worker | [CVE-2026-50184 / GHSA-95qp-cmmw-mgqv](https://github.com/advisories/GHSA-95qp-cmmw-mgqv) | cache / web |
| MS-032 | region PAY Android | [CVE-2025-52580](https://github.com/advisories/GHSA-6wqx-xqgf-x98m) | logs / native |
| MS-033 | Firefox file-print preference retention | [CVE-2021-29960](https://www.mozilla.org/en-US/security/advisories/mfsa2021-23/) | lifecycle / web |
