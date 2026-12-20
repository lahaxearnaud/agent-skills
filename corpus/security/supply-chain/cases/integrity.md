# integrity

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-012 — pnpm non-frozen repair

- Source: [GHSA-54hh-g5mx-jqcp](https://github.com/advisories/GHSA-54hh-g5mx-jqcp); published 2026-05-28; consulted 2026-12-20; Reviewed unsafe-default advisory.
- Versions: <10.34.0; 11–<11.4.0; correction 10.34.0; 11.4.0.
- Actor/conditions: Registry can replace metadata and tarball; non-frozen install.
- Mechanism: Hash mismatch triggers resolution repair.
- Reported/conditional impact: Altered content accepted and lock rewritten.
- Control and limitations: Upgrade and enforce reviewed frozen inputs; source questions classification as vulnerability..

## SC-013 — pnpm URL tarballs

- Source: [GHSA-7vhp-vf5g-r2fw](https://github.com/advisories/GHSA-7vhp-vf5g-r2fw); published 2026-01-07; consulted 2026-12-20; Public security advisory.
- Versions: <10.26.0; correction 10.26.0.
- Actor/conditions: Tarball host can change bytes.
- Mechanism: Direct URL tarball locked without digest.
- Reported/conditional impact: Different bytes on installs.
- Control and limitations: Upgrade; require trusted expected hash; not every registry package..

## SC-015 — pnpm missing lock integrity

- Source: [GHSA-q6j5-fjx5-2mc3](https://github.com/advisories/GHSA-q6j5-fjx5-2mc3); published 2026-05-28; consulted 2026-12-20; Public security advisory.
- Versions: <10.34.1; 11–<11.4.0; correction 10.34.1; 11.4.0.
- Actor/conditions: Attacker modifies lock and serves changed tarball.
- Mechanism: Extractor skips integrity check when field absent even frozen.
- Reported/conditional impact: Altered package accepted.
- Control and limitations: Upgrade; require digest, both attacker conditions matter..

## SC-019 — Vite+ bootstrap

- Source: [GHSA-5qr3-w62x-jmwx](https://github.com/advisories/GHSA-5qr3-w62x-jmwx); published 2026-11-09; consulted 2026-12-20; Public security advisory.
- Versions: <=1.5.0 metadata; narrower tested series in prose; correction 1.5.1.
- Actor/conditions: Repo controls .npmrc; new/updated bootstrap.
- Mechanism: Pinned pnpm downloaded and executed without expected digest.
- Reported/conditional impact: Execution before script approval.
- Control and limitations: Upgrade; bind bootstrap bytes and origin; not ordinary Vite..

## SC-026 — Gradle dependency verification

- Source: [GHSA-9pf5-88jw-3qgr](https://github.com/gradle/gradle/security/advisories/GHSA-9pf5-88jw-3qgr); published 2022-02-10; consulted 2026-12-20; Public security advisory.
- Versions: 6.2–7.3.3; correction 7.4.
- Actor/conditions: Shared dependencies; disabled verification resolved first.
- Mechanism: Verification skipped in later nominally verified configuration.
- Reported/conditional impact: Untrusted bytes accepted.
- Control and limitations: Upgrade; no mixed verification; requires overlap/order..
