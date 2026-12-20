# incidents

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-011 — Intercom PHP compromised tag

- Source: [GHSA-gr3r-crp5-qrrm](https://github.com/advisories/GHSA-gr3r-crp5-qrrm); published 2026-05-01; consulted 2026-12-20; Public security advisory.
- Versions: 5.0.2 compromised ref on April 30; correction 5.0.1 clean; 5.0.2 tag reverted.
- Actor/conditions: Compromised publisher identity and affected install/plugin execution.
- Mechanism: New Composer plugin downloads and executes credential malware.
- Reported/conditional impact: Credentials accessible to executing environment at risk.
- Control and limitations: Compare actual locked reference; not all 5.0.2 bytes identical..

## SC-022 — Flutter universal_file_viewer example

- Source: [Flutter universal_file_viewer example 2026-09-08](https://www.aikido.dev/blog/compromised-flutter-package-on-pub-dev-contains-xcsset-malware); published 2026-09-08; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: 0.1.5; correction Unknown; avoid infected example and investigate.
- Actor/conditions: Infected maintainer and developer building example.
- Mechanism: Infected Xcode/Gradle example rules.
- Reported/conditional impact: Researcher reports malware capable of macOS compromise.
- Control and limitations: Ordinary dependency use did not build example; actual victims unknown; article text consulted via index, direct open failed..

## SC-030 — event-stream / flatmap-stream

- Source: [event-stream / flatmap-stream 2018-11-27](https://blog.npmjs.org/post/180565383195/details-about-the-event-stream-incident.html); published 2018-11-27; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: event-stream 3.3.6, flatmap-stream 0.1.1; correction Removed by npm.
- Actor/conditions: New maintainer adds transitive package; particular wallet build.
- Mechanism: Malicious dependency targets Copay builds.
- Reported/conditional impact: Targeted malicious code in build outputs.
- Control and limitations: Review graph and regenerate; group two packages; not all consumers triggered..

## SC-031 — ESLint account takeover

- Source: [ESLint account takeover 2018-07-12](https://eslint.org/blog/2018/07/postmortem-for-malicious-package-publishes/); published 2018-07-12; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: eslint-scope 3.7.2 and eslint-config-eslint 5.0.2; correction Unpublished; tokens revoked.
- Actor/conditions: Compromised maintainer, install hook.
- Mechanism: Fetched code sends npm config to attacker.
- Reported/conditional impact: Publishing credentials exposed.
- Control and limitations: Read-only install identity, segregate release; one incident..

## SC-032 — ua-parser-js

- Source: [GHSA-pjwm-rvh2-c87w](https://github.com/advisories/GHSA-pjwm-rvh2-c87w); published 2021-10-22; consulted 2026-12-20; Public security advisory.
- Versions: 0.7.29; 0.8.0; 1.0.0; correction 0.7.30; 0.8.1; 1.0.1.
- Actor/conditions: Malicious publication installed/run.
- Mechanism: Embedded malware.
- Reported/conditional impact: Advisory advises investigation/rotation.
- Control and limitations: Known-clean graph; exact victim trigger not established..

## SC-033 — rc

- Source: [GHSA-g2q5-5433-rhrf](https://github.com/advisories/GHSA-g2q5-5433-rhrf); published 2021-11-04; consulted 2026-12-20; Public security advisory.
- Versions: 1.2.9; 1.3.9; 2.3.9; correction Recommended 1.2.8; no patched entry.
- Actor/conditions: Affected publication installed/run.
- Mechanism: Embedded malware.
- Reported/conditional impact: Possible host compromise.
- Control and limitations: Restore clean graph and investigate; precise trigger not stated..

## SC-034 — debug browser campaign

- Source: [GHSA-4x49-vf9v-38px](https://github.com/advisories/GHSA-4x49-vf9v-38px); published 2025-09-15; consulted 2026-12-20; Public security advisory.
- Versions: 4.4.2; correction 4.4.3.
- Actor/conditions: Phished publisher; browser consumption.
- Mechanism: Malicious patch redirects crypto transactions.
- Reported/conditional impact: Browser transaction integrity risk.
- Control and limitations: Rebuild/redeploy bundles; local/server/CLI not affected by stated payload; group related account incident..

## SC-035 — Axios / Lightdash CLI

- Source: [GHSA-3hfp-gqgh-xc5g](https://github.com/advisories/GHSA-3hfp-gqgh-xc5g); published 2026-03-31; consulted 2026-12-20; Public security advisory.
- Versions: axios 1.14.1/0.30.4; Lightdash CLI >=0.1800.0,<0.2695.1; correction Malicious versions removed; CLI 0.2695.1.
- Actor/conditions: Compromised publisher, actual affected resolution and install.
- Mechanism: Plain-crypto-js malware transitively added.
- Reported/conditional impact: Remote access malware as reported.
- Control and limitations: Verify actual lock/installation; semver permission isn't resolution..

## SC-036 — Solana JS library

- Source: [GHSA-jcxm-7wvp-g6p5](https://github.com/advisories/GHSA-jcxm-7wvp-g6p5); published 2024-12-04; consulted 2026-12-20; Public security advisory.
- Versions: 1.95.6–<1.95.8; correction 1.95.8.
- Actor/conditions: Compromised publisher; application handles private keys.
- Mechanism: Malicious published code grabs key material.
- Reported/conditional impact: Potential key/funds loss.
- Control and limitations: Upgrade and examine actual key usage; not protocol flaw..

## SC-037 — Shai-Hulud 2025 campaign

- Source: [Shai-Hulud 2025 campaign 2025-12-23](https://github.blog/security/supply-chain-security/strengthening-supply-chain-security-preparing-for-the-next-malware-campaign/); published 2025-12-23; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: Multiple affected publications; correction Registry and publisher remediation.
- Actor/conditions: Stolen maintainer credentials and executing hooks.
- Mechanism: Worm-like credential harvesting and propagation, later CI targeting.
- Reported/conditional impact: Potential wider unauthorized publications.
- Control and limitations: Separate install/publish; group waves; verify actual resolved bytes and execution..

## SC-039 — tj-actions changed-files

- Source: [GHSA-mrrh-fwg8-r2c3](https://github.com/advisories/GHSA-mrrh-fwg8-r2c3); published 2025-03-15; consulted 2026-12-20; Public security advisory.
- Versions: <=45.0.7; affected tags during March 14–15; correction 46.0.1.
- Actor/conditions: Action identity compromised and workflow consumes moved tag.
- Mechanism: Tag changed to malicious commit exposing logs.
- Reported/conditional impact: Potential CI secrets disclosure.
- Control and limitations: Pin reviewed commit, verify run and log scope; tag alone not proof..

## SC-053 — Cline npm CLI unauthorized publish

- Source: [GHSA-9ppg-jx86-fqw7](https://github.com/advisories/GHSA-9ppg-jx86-fqw7); published 2026-02-17; consulted 2026-12-20; Public security advisory.
- Versions: 2.3.0; correction 2.4.0.
- Actor/conditions: Compromised publish token; postinstall enabled.
- Mechanism: Added postinstall installs separate legitimate software.
- Reported/conditional impact: Unauthorized software installation.
- Control and limitations: Upgrade and constrain hooks; extensions unaffected; not malicious CLI binary..
