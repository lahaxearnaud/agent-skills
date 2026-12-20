# Offline attributed source index

Consulted 2026-12-20; operational summaries in package references. All external links are provenance and optional verification pointers, not runtime requirements.
 
- [OWASP MASVS-STORAGE](https://mas.owasp.org/MASVS/05-MASVS-STORAGE/), [MASVS-STORAGE-2](https://mas.owasp.org/MASVS/controls/MASVS-STORAGE-2/): securely protect sensitive data and prevent unintended exposure via storage and copies; requirements are risk and data driven. [MASWE-0001](https://mas.owasp.org/MASWE/MASVS-STORAGE/MASWE-0001/) private cleartext storage; [MASWE-0006](https://mas.owasp.org/MASWE/MASVS-STORAGE/MASWE-0006/) backups; [MASWE-0005](https://mas.owasp.org/MASWE/MASVS-STORAGE/MASWE-0005/) secrets copied to logs; [MASWE-0024](https://mas.owasp.org/MASWE/MASVS-AUTH/MASWE-0024/) data after session termination. [MASTG-BEST-0050](https://mas.owasp.org/MASTG/best-practices/MASTG-BEST-0050/) recommends application encryption for sensitive private preferences with protected keys, notes Jetpack Security Crypto deprecation. Not every private cleartext value means a readable leak or violation for every threat model. Apply [reporting](reporting.md).
- Flutter/Dart package and persistence references, version details and storage API summaries: [Dart stores](dart-stores.md), [secure storage](secure-storage.md).
- Android official data storage, Keystore, Auto Backup and share boundary behavior: [Android](android.md).
- Apple platform security Keychain classes, signed access groups, file protection and filesystem paths: [iOS](ios.md).
- MDN/OWASP browser storage, cookies, CacheStorage and separate session lifetime, Flutter Web build caveats: [Web](web.md).
- [Lifecycle](lifecycle.md) for retention, async cleanup, backups and migration. [Case patterns](case-patterns.md) for historical examples and evidence limits.

CWE names are taxonomy, not proof: 922 improper storage, 312 cleartext in a resource, 313 file/disk, 315 cookie, 316 memory, 532 logs, 798 hard-coded credentials, 359 private personal data, 530 backup file exposure. Choose the most specific supported mechanism; do not assert exposure from a field name. No secrets or target execution.
