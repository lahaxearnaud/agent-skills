# Supply chain research corpus

54 public cases examined on 2026-12-20, not 54 observed compromises or distinct root causes. Covers PHP (11), JS (18), Dart/Flutter (3), native/mobile toolchains (7), CI (10), Web (1), cross-ecosystem (4). Group aliases/regressions and related publications (Gradle fallback, Composer bin path, polyfill, Cosign, ESLint, event-stream, Shai-Hulud) rather than count each. No malware or targets executed. Dart case SC-022 researcher's article body retrieved via index; direct open failed; secondary Safeguard report also read. No registry confirmation or victim count. Some older advisories only describe conditions; exact trigger/affected versions unknown where noted. Modern behavior requires version-specific evidence. Sources retain rights. [Structured records](cases.json), [unqualified leads](leads.md).

## Families

- [execution](cases/execution.md): 13
- [credentials](cases/credentials.md): 4
- [resolution](cases/resolution.md): 5
- [incidents](cases/incidents.md): 12
- [integrity](cases/integrity.md): 5
- [cache](cases/cache.md): 4
- [distribution](cases/distribution.md): 4
- [ci](cases/ci.md): 7

## Index

| Case | Technology | Source |
| --- | --- | --- |
| SC-001 | Composer Perforce dependency | [GHSA-rvx4-ffvw-m9q3](https://github.com/advisories/GHSA-rvx4-ffvw-m9q3) |
| SC-002 | Composer root Perforce config | [GHSA-wg36-wvj6-r67p](https://github.com/composer/composer/security/advisories/GHSA-wg36-wvj6-r67p) |
| SC-003 | composer/installers | [GHSA-cq4x-wmwc-7frq](https://github.com/composer/installers/security/advisories/GHSA-cq4x-wmwc-7frq) |
| SC-004 | Composer bin path and symlink bypass | [GHSA-96h3-5x6v-m776](https://github.com/composer/composer/security/advisories/GHSA-96h3-5x6v-m776) |
| SC-005 | Composer lock callback | [GHSA-jhfp-4ppm-crmm](https://github.com/composer/composer/security/advisories/GHSA-jhfp-4ppm-crmm) |
| SC-006 | Composer Mercurial URL | [GHSA-h5h8-pc6h-jvvx](https://github.com/composer/composer/security/advisories/GHSA-h5h8-pc6h-jvvx) |
| SC-007 | Composer command discovery | [GHSA-9hpw-685q-356f](https://github.com/composer/composer/security/advisories/GHSA-9hpw-685q-356f) |
| SC-008 | Composer verbose URL authentication | [GHSA-g6xq-892h-64w3](https://github.com/composer/composer/security/advisories/GHSA-g6xq-892h-64w3) |
| SC-009 | Composer CI token errors | [GHSA-f9f8-rm49-7jv2](https://github.com/advisories/GHSA-f9f8-rm49-7jv2) |
| SC-010 | Packagist 2023 metadata takeover | [Packagist 2023 metadata takeover 2023-05-03](https://blog.packagist.com/packagist-org-maintainer-account-takeover/) |
| SC-011 | Intercom PHP compromised tag | [GHSA-gr3r-crp5-qrrm](https://github.com/advisories/GHSA-gr3r-crp5-qrrm) |
| SC-012 | pnpm non-frozen repair | [GHSA-54hh-g5mx-jqcp](https://github.com/advisories/GHSA-54hh-g5mx-jqcp) |
| SC-013 | pnpm URL tarballs | [GHSA-7vhp-vf5g-r2fw](https://github.com/advisories/GHSA-7vhp-vf5g-r2fw) |
| SC-014 | pnpm git preparation | [GHSA-379q-355j-w6rj](https://github.com/pnpm/pnpm/security/advisories/GHSA-379q-355j-w6rj) |
| SC-015 | pnpm missing lock integrity | [GHSA-q6j5-fjx5-2mc3](https://github.com/advisories/GHSA-q6j5-fjx5-2mc3) |
| SC-016 | pnpm metadata cache | [GHSA-vm32-9rqf-rh3r](https://github.com/advisories/GHSA-vm32-9rqf-rh3r) |
| SC-017 | pnpm tarball manifest path | [GHSA-vq4v-j7r6-jq4m](https://github.com/advisories/GHSA-vq4v-j7r6-jq4m) |
| SC-018 | Turborepo Yarn detection | [GHSA-3qcw-2rhx-2726](https://github.com/vercel/turborepo/security/advisories/GHSA-3qcw-2rhx-2726) |
| SC-019 | Vite+ bootstrap | [GHSA-5qr3-w62x-jmwx](https://github.com/advisories/GHSA-5qr3-w62x-jmwx) |
| SC-020 | Dart Pub extraction | [GHSA-q739-79rh-vmvp](https://github.com/dart-lang/sdk/security/advisories/GHSA-q739-79rh-vmvp) |
| SC-021 | Dart private repository publication | [GHSA-r32f-vhjp-qhj7](https://github.com/dart-lang/sdk/security/advisories/GHSA-r32f-vhjp-qhj7) |
| SC-022 | Flutter universal_file_viewer example | [Flutter universal_file_viewer example 2026-09-08](https://www.aikido.dev/blog/compromised-flutter-package-on-pub-dev-contains-xcsset-malware) |
| SC-023 | Gradle fallback (DNS/retries/TLS) | [GHSA-mqwm-5m85-gmcv](https://github.com/gradle/gradle/security/advisories/GHSA-mqwm-5m85-gmcv) |
| SC-024 | Gradle Kotlin DSL generated accessors | [GHSA-586q-8676-p43g](https://github.com/gradle/gradle/security/advisories/GHSA-586q-8676-p43g) |
| SC-025 | Gradle SFTP trust | [GHSA-4mf6-7pm2-6wm8](https://github.com/gradle/gradle/security/advisories/GHSA-4mf6-7pm2-6wm8) |
| SC-026 | Gradle dependency verification | [GHSA-9pf5-88jw-3qgr](https://github.com/gradle/gradle/security/advisories/GHSA-9pf5-88jw-3qgr) |
| SC-027 | CocoaPods Trunk 2023 | [GHSA-52gf-m7v9-m333](https://github.com/CocoaPods/CocoaPods/security/advisories/GHSA-52gf-m7v9-m333) |
| SC-028 | CocoaPods Trunk 2021 | [GHSA-gx9h-rv35-v9hh](https://github.com/CocoaPods/trunk.cocoapods.org/security/advisories/GHSA-gx9h-rv35-v9hh) |
| SC-029 | Dependency confusion research | [Dependency confusion research 2021-02-09](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610) |
| SC-030 | event-stream / flatmap-stream | [event-stream / flatmap-stream 2018-11-27](https://blog.npmjs.org/post/180565383195/details-about-the-event-stream-incident.html) |
| SC-031 | ESLint account takeover | [ESLint account takeover 2018-07-12](https://eslint.org/blog/2018/07/postmortem-for-malicious-package-publishes/) |
| SC-032 | ua-parser-js | [GHSA-pjwm-rvh2-c87w](https://github.com/advisories/GHSA-pjwm-rvh2-c87w) |
| SC-033 | rc | [GHSA-g2q5-5433-rhrf](https://github.com/advisories/GHSA-g2q5-5433-rhrf) |
| SC-034 | debug browser campaign | [GHSA-4x49-vf9v-38px](https://github.com/advisories/GHSA-4x49-vf9v-38px) |
| SC-035 | Axios / Lightdash CLI | [GHSA-3hfp-gqgh-xc5g](https://github.com/advisories/GHSA-3hfp-gqgh-xc5g) |
| SC-036 | Solana JS library | [GHSA-jcxm-7wvp-g6p5](https://github.com/advisories/GHSA-jcxm-7wvp-g6p5) |
| SC-037 | Shai-Hulud 2025 campaign | [Shai-Hulud 2025 campaign 2025-12-23](https://github.blog/security/supply-chain-security/strengthening-supply-chain-security-preparing-for-the-next-malware-campaign/) |
| SC-038 | polyfill.io CDN (pdoc and Fides) | [GHSA-5vgj-ggm4-fg62](https://github.com/mitmproxy/pdoc/security/advisories/GHSA-5vgj-ggm4-fg62) |
| SC-039 | tj-actions changed-files | [GHSA-mrrh-fwg8-r2c3](https://github.com/advisories/GHSA-mrrh-fwg8-r2c3) |
| SC-040 | dawidd6 artifact selection | [GHSA-5xr6-xhww-33m4](https://github.com/advisories/GHSA-5xr6-xhww-33m4) |
| SC-041 | Actions artifact extraction | [GHSA-cxww-7g56-2vh6](https://github.com/advisories/GHSA-cxww-7g56-2vh6) |
| SC-042 | act local cache server | [GHSA-x34h-54cw-9825](https://github.com/advisories/GHSA-x34h-54cw-9825) |
| SC-043 | actions/attest workflow | [actions/attest workflow 2026-09-16](https://securitylab.github.com/advisories/GHSL-2026-225_actions_attest/) |
| SC-044 | Jellyfin Actions injection | [Jellyfin Actions injection 2023-06-27](https://securitylab.github.com/advisories/GHSL-2023-107_Jellyfin/) |
| SC-045 | Tautulli workflow | [Tautulli workflow 2021-02-24](https://securitylab.github.com/advisories/GHSL-2021-016-Tautulli-workflows/) |
| SC-046 | ToolJet release workflow | [GHSA-74h3-686h-cmvf](https://github.com/ToolJet/ToolJet/security/advisories/GHSA-74h3-686h-cmvf) |
| SC-047 | gh-aw cache-memory | [GHSA-gh77-fhfh-2mc5](https://github.com/github/gh-aw/security/advisories/GHSA-gh77-fhfh-2mc5) |
| SC-048 | Emissary workflow inputs | [GHSA-3g6g-gq4r-xjm9](https://github.com/NationalSecurityAgency/emissary/security/advisories/GHSA-3g6g-gq4r-xjm9) |
| SC-049 | Cosign Rekor binding regression | [GHSA-whqx-f9j3-ch6m](https://github.com/sigstore/cosign/security/advisories/GHSA-whqx-f9j3-ch6m) |
| SC-050 | Cosign predicate validation | [GHSA-w6c6-c85g-mmv6](https://github.com/sigstore/cosign/security/advisories/GHSA-w6c6-c85g-mmv6) |
| SC-051 | sigstore-java | [GHSA-q4xm-6fjc-5f6w](https://github.com/advisories/GHSA-q4xm-6fjc-5f6w) |
| SC-052 | BuildKit Git tag cache | [GHSA-9524-c648-7r6j](https://github.com/moby/buildkit/security/advisories/GHSA-9524-c648-7r6j) |
| SC-053 | Cline npm CLI unauthorized publish | [GHSA-9ppg-jx86-fqw7](https://github.com/advisories/GHSA-9ppg-jx86-fqw7) |
| SC-054 | Vite look-alike viteplugiin | [GHSA-4wx8-m8qq-j9j7](https://github.com/advisories/GHSA-4wx8-m8qq-j9j7) |
