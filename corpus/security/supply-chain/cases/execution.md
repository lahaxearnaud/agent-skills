# execution

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-001 — Composer Perforce dependency

- Source: [GHSA-rvx4-ffvw-m9q3](https://github.com/advisories/GHSA-rvx4-ffvw-m9q3); published 2026-08-27; consulted 2026-12-20; Public security advisory.
- Versions: 2.3–<2.10.3; 1–<2.2.30; correction 2.10.3; 2.2.30.
- Actor/conditions: Dependency metadata controlled; p4 installed; source checkout selected.
- Mechanism: Perforce address interpreted as command-like input.
- Reported/conditional impact: Code execution as installer.
- Control and limitations: Restrict source driver and upgrade; Packagist public does not allow this metadata..

## SC-002 — Composer root Perforce config

- Source: [GHSA-wg36-wvj6-r67p](https://github.com/composer/composer/security/advisories/GHSA-wg36-wvj6-r67p); published 2026-04-14; consulted 2026-12-20; Public security advisory.
- Versions: 2.3–<2.9.6; 1–<2.2.27; correction 2.9.6; 2.2.27.
- Actor/conditions: Untrusted root/global VCS config.
- Mechanism: Connection settings interpolated in shell.
- Reported/conditional impact: Installer command execution even without p4.
- Control and limitations: Upgrade; dependency manifests do not contribute repository definitions..

## SC-003 — composer/installers

- Source: [GHSA-cq4x-wmwc-7frq](https://github.com/composer/installers/security/advisories/GHSA-cq4x-wmwc-7frq); published 2026-12-14; consulted 2026-12-20; Public security advisory.
- Versions: <2.4.0; correction 2.4.0.
- Actor/conditions: Transitive package author; custom installer used.
- Mechanism: Install name resolves outside intended destination.
- Reported/conditional impact: Writes/deletion outside project; later execution conditional.
- Control and limitations: Upgrade and limit write scope; works even with no-scripts..

## SC-004 — Composer bin path and symlink bypass

- Source: [GHSA-96h3-5x6v-m776](https://github.com/composer/composer/security/advisories/GHSA-96h3-5x6v-m776); published 2026-08-27; consulted 2026-12-20; Public security advisory.
- Versions: 2.3–<2.10.3; 1–<2.2.30; correction 2.10.3; 2.2.30.
- Actor/conditions: Malicious package; accessible outside target.
- Mechanism: Package bin path and links escape directory; bypass of GHSA-gjfg-22fp-rrxx.
- Reported/conditional impact: Changes permissions and creates wrapper; not direct RCE.
- Control and limitations: Upgrade through follow-up; group initial and bypass. Related: [1](https://github.com/advisories/GHSA-gjfg-22fp-rrxx).

## SC-005 — Composer lock callback

- Source: [GHSA-jhfp-4ppm-crmm](https://github.com/composer/composer/security/advisories/GHSA-jhfp-4ppm-crmm); published 2026-11-10; consulted 2026-12-20; Public security advisory.
- Versions: 2.10–<2.11.2; correction 2.11.2.
- Actor/conditions: Untrusted lock or installed.json; install/update invoked.
- Mechanism: Serialized download option interpreted as callback before check.
- Reported/conditional impact: Commands as installer.
- Control and limitations: Upgrade; flags no-scripts/no-plugins do not stop affected path..

## SC-006 — Composer Mercurial URL

- Source: [GHSA-h5h8-pc6h-jvvx](https://github.com/composer/composer/security/advisories/GHSA-h5h8-pc6h-jvvx); published 2021-04-27; consulted 2026-12-20; Public security advisory.
- Versions: <1.10.22; 2.0–<2.0.13; correction 1.10.22; 2.0.13.
- Actor/conditions: URL controllable; hg installed.
- Mechanism: Missing CLI argument separation.
- Reported/conditional impact: Command injection.
- Control and limitations: Upgrade and constrain VCS origins; specific driver..

## SC-007 — Composer command discovery

- Source: [GHSA-9hpw-685q-356f](https://github.com/composer/composer/security/advisories/GHSA-9hpw-685q-356f); published 2026-12-09; consulted 2026-12-20; Public security advisory.
- Versions: 2.9.6–<2.11.4; correction 2.11.4.
- Actor/conditions: Untrusted project and affected discovery/abbreviated command.
- Mechanism: Registration loads project classes despite disabled scripts/plugins.
- Reported/conditional impact: Local code execution.
- Control and limitations: Upgrade; full install/update/validate names with flags not affected by this specific issue..

## SC-014 — pnpm git preparation

- Source: [GHSA-379q-355j-w6rj](https://github.com/pnpm/pnpm/security/advisories/GHSA-379q-355j-w6rj); published 2026-01-07; consulted 2026-12-20; Public security advisory.
- Versions: >10.0.0 <10.26.0; correction 10.26.0.
- Actor/conditions: Untrusted git package and preparation path.
- Mechanism: Git preparation scripts bypass v10 dependency build restriction.
- Reported/conditional impact: Build host execution.
- Control and limitations: Upgrade; check actual git source/trigger..

## SC-017 — pnpm tarball manifest path

- Source: [GHSA-vq4v-j7r6-jq4m](https://github.com/advisories/GHSA-vq4v-j7r6-jq4m); published 2026-08-02; consulted 2026-12-20; Public security advisory.
- Versions: <10.34.5; 11–<11.11.0; correction 10.34.5; 11.11.0.
- Actor/conditions: Malicious tarball controls name and contents.
- Mechanism: Linker uses name as filesystem path.
- Reported/conditional impact: Outside file overwrite, possible later execution.
- Control and limitations: Upgrade; restrict write scope; ignore-scripts insufficient..

## SC-018 — Turborepo Yarn detection

- Source: [GHSA-3qcw-2rhx-2726](https://github.com/vercel/turborepo/security/advisories/GHSA-3qcw-2rhx-2726); published 2026-05-14; consulted 2026-12-20; Public security advisory.
- Versions: turbo >=1.1.0; codemod/workspaces >=2.3.4 before 2.9.14; correction 2.9.14.
- Actor/conditions: Untrusted yarnPath and tool command.
- Mechanism: Detection executes project-controlled Yarn rather than reading metadata.
- Reported/conditional impact: Developer/CI execution.
- Control and limitations: Upgrade; do not invoke detection in untrusted repo..

## SC-020 — Dart Pub extraction

- Source: [GHSA-q739-79rh-vmvp](https://github.com/dart-lang/sdk/security/advisories/GHSA-q739-79rh-vmvp); published 2026-02-23; consulted 2026-12-20; Public security advisory.
- Versions: Dart <3.11.0 Flutter <3.41.0; correction Dart 3.11.0 Flutter 3.41.0.
- Actor/conditions: Malicious archive publisher; pub extracts.
- Mechanism: Symlink/path traversal bypasses lexical checks.
- Reported/conditional impact: Write outside destination in PUB_CACHE.
- Control and limitations: Upgrade; isolate caches; no general host RCE proven..

## SC-024 — Gradle Kotlin DSL generated accessors

- Source: [GHSA-586q-8676-p43g](https://github.com/gradle/gradle/security/advisories/GHSA-586q-8676-p43g); published 2026-12; consulted 2026-12-20; Public security advisory.
- Versions: Affected precompiled Kotlin DSL plugin builds; matrix in advisory; correction 9.9.4 and 8.14.9 OSS; subscription backports.
- Actor/conditions: JAR publisher on precompiled build logic classpath.
- Mechanism: Descriptor value inserted into generated Kotlin.
- Reported/conditional impact: Build execution.
- Control and limitations: Upgrade; ordinary build.gradle.kts plugin block alone not affected..

## SC-028 — CocoaPods Trunk 2021

- Source: [GHSA-gx9h-rv35-v9hh](https://github.com/CocoaPods/trunk.cocoapods.org/security/advisories/GHSA-gx9h-rv35-v9hh); published 2021-04-19; consulted 2026-12-20; Public security advisory.
- Versions: Server 2015–April 2021; correction Server April 19 2021.
- Actor/conditions: Publisher controls validation data.
- Mechanism: Unsanitized Git CLI input.
- Reported/conditional impact: Commands on registry server.
- Control and limitations: Registry patched; no client update required or consumer compromise established..
