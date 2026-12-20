# mobile (2 cases)

Consulted 2026-12-20. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-045 — Wire iOS

- Source: [GHSA-pj5p-96xx-hc7m](https://github.com/wireapp/wire-ios/security/advisories/GHSA-pj5p-96xx-hc7m), published Jul 3, 2025; maintainer advisory.
- Affected: 3.111.1–before 3.124.1 (description). Fixed: 3.124.1.
- Sensitive material: Visible message content.
- Flow and control defect: Invalid URL passed to OS canOpenURL causes system log to contain text.
- Actors/conditions: Physical access to unlocked device per advisory; exported app logs unaffected.
- Reported impact: Message privacy breach for OS log reader.
- Correction: Validate URLs without message data; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-046 — react-native-mmkv

- Source: [GHSA-4jh3-6jhv-2mgp](https://github.com/margelo/react-native-mmkv/security/advisories/GHSA-4jh3-6jhv-2mgp), published Jan 9, 2024; maintainer advisory.
- Affected: <2.11.0. Fixed: 2.11.0.
- Sensitive material: Database encryption key.
- Flow and control defect: Android native JS bridge logs supplied encryption key.
- Actors/conditions: Android encryption and ADB access; not iOS.
- Reported impact: Key disclosure undermines storage protection if ciphertext also accessed.
- Correction: Log boolean encryption state instead; upgrade.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.
