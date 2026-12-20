# key — 1 records

Original summaries, source consulted 2026-12-20; no target or reproduction executed. [Index](../README.md).

## MS-012 — react-native-mmkv on Android

- Source: [GHSA-4jh3-6jhv-2mgp / CVE-2024-21668](https://github.com/margelo/react-native-mmkv/security/advisories/GHSA-4jh3-6jhv-2mgp) (maintainer advisory; publication 2024-01-09; consulted 2026-12-20). 
- Evidence: Published description, versions, conditions and impact consulted where present; not reproduced.
- Affected: <2.11.0. Fixed: 2.11.0.
- Actor/conditions: Optional encryption enabled; attacker can access ADB logs, enabled and authorized as required.
- Mechanism: JS/native bridge logs encryption key.
- Attributed effect: Key storage protection undermined if attacker obtains DB and key.
- Control: Upgrade; never log key; rotate exposed key if appropriate, remove retained copies.
- Limits: Not iOS; ADB log access and DB access must be traced.
- Transfer: Transfer to Flutter native only via equivalent plugin/native data flow and platform conditions, not same affected product.
