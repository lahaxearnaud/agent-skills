# boundary — 5 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-017 — Tasks.org Android

- Source: [CVE-2022-39349 / GHSA-8x58-cg74-8jg8](https://github.com/tasks/tasks/security/advisories/GHSA-8x58-cg74-8jg8) (maintainer advisory; publication 2022-10-24; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: before 12.7.1 and 13.0.1 in affected branches. Fixed: 12.7.1 / 13.0.1.
- Actor/conditions: Malicious same-device app can submit attachment share intent; external reader has relevant permission.
- Mechanism: Unvalidated file path caused copying private files to external storage.
- Attributed effect: Sensitive notes/preferences, encrypted CalDAV credential material accessible under conditions.
- Control: Upgrade; validate URI/source and copy destination, constrain share mechanisms.
- Limits: Android OS/target version affects external access; encrypted credential material not equivalent to plaintext.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-018 — Element Android

- Source: [CVE-2024-26132 / GHSA-8wj9-cx7h-pvm4](https://github.com/element-hq/element-android/security/advisories/GHSA-8wj9-cx7h-pvm4) (maintainer advisory; publication 2024-02-20; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: >=0.91.0 <1.6.12 per metadata; prose includes 1.6.12. Fixed: 1.6.12 per patch section.
- Actor/conditions: Local malicious app invokes exported sharing activity.
- Mechanism: Private app files shared into attacker-chosen Matrix room by mishandled sharing.
- Attributed effect: Disclosure of stored files; many encrypted, reducing impact.
- Control: Upgrade and check exported/share activity plus authorized file roots.
- Limits: Version wording conflicts at 1.6.12; inspect commit; nonexported forks excluded.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-020 — Nextcloud Android preferences sharing

- Source: [CVE-2021-32695 / GHSA-25m9-cf6c-qf2c](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-25m9-cf6c-qf2c) (maintainer advisory; publication 2021-06-17; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <3.16.1. Fixed: 3.16.1.
- Actor/conditions: Victim selects malicious installed app during sharing.
- Mechanism: Sharing flow exposes private preference data to recipient.
- Attributed effect: Limited private fields including push tokens and account name.
- Control: Upgrade; restrict roots and URI grants; do not share preference files.
- Limits: Push token not necessarily account bearer; user interaction required.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-021 — Nextcloud News Android

- Source: [CVE-2021-41256 / GHSA-2q9v-q3cc-h9f3](https://securitylab.github.com/advisories/GHSL-2021-1033_Nextcloud_News_for_Android/) (firsthand research; publication 2021-11-30; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: tested 0.9.9.62. Fixed: fixed 2021-10-26 per report; exact release range unknown.
- Actor/conditions: Malicious app sends intent to exported settings component.
- Mechanism: Reflected intent grants access to nonexported provider and broad external root; caches/offline files affected.
- Attributed effect: Read/write on external storage through victim permissions; not proof of arbitrary internal DB read.
- Control: Apply fix; avoid reflecting untrusted intents, limit provider roots and URI grants.
- Limits: Report PoC not reproduced; runtime permission model matters.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.

## MS-024 — Security Camera CZ Android

- Source: [CVE-2019-12763](https://nvd.nist.gov/vuln/detail/cve-2019-12763) (CVE record; publication 2019-06; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: through 1.6.8. Fixed: unknown.
- Actor/conditions: Other application able to read shared/external storage under historical Android behavior.
- Mechanism: Recorded sensitive videos reside in external data storage.
- Attributed effect: Video confidentiality loss under access conditions.
- Control: Use private app storage or deliberately shared encrypted export under current permissions.
- Limits: Historical Android behavior not blanket rule for modern scoped storage.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.
