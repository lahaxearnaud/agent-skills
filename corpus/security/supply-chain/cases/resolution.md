# resolution

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-010 — Packagist 2023 metadata takeover

- Source: [Packagist 2023 metadata takeover 2023-05-03](https://blog.packagist.com/packagist-org-maintainer-account-takeover/); published 2023-05-03; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: 14 packages; correction URLs restored, accounts disabled.
- Actor/conditions: Inactive account access compromised.
- Mechanism: Registry package URLs pointed to forks.
- Reported/conditional impact: Unauthorized metadata changes; operator found no malicious changes distributed.
- Control and limitations: Bind origin and review URL changes; do not claim malware execution..

## SC-023 — Gradle fallback (DNS/retries/TLS)

- Source: [GHSA-mqwm-5m85-gmcv](https://github.com/gradle/gradle/security/advisories/GHSA-mqwm-5m85-gmcv); published 2026-01-16; consulted 2026-12-20; Public security advisory.
- Versions: <=8.14.3; 9–9.2.1; TLS follow-up <=8.14.5 and 9–9.8.0; correction 8.14.4/9.3.0; TLS 8.14.6/9.8.1.
- Actor/conditions: Repository fails and alternate source serves package.
- Mechanism: Certain exceptions allowed next repo instead of abort.
- Reported/conditional impact: Wrong artifact origin.
- Control and limitations: Exclusive content and upgrade; GHSA-w78c-w6vf-rw82 and GHSA-j5m7-59rp-24f5 grouped. Related: [1](https://github.com/advisories/GHSA-w78c-w6vf-rw82), [2](https://github.com/advisories/GHSA-j5m7-59rp-24f5).

## SC-025 — Gradle SFTP trust

- Source: [GHSA-4mf6-7pm2-6wm8](https://github.com/gradle/gradle/security/advisories/GHSA-4mf6-7pm2-6wm8); published 2026-11-19; consulted 2026-12-20; Public security advisory.
- Versions: <=8.14.7; 9–9.9.1; correction 8.14.8; 9.9.2.
- Actor/conditions: On-path/host impersonation of SFTP repository.
- Mechanism: Server key not checked.
- Reported/conditional impact: Credentials and arbitrary module metadata at risk.
- Control and limitations: Upgrade and verify host keys; specific SFTP mode..

## SC-029 — Dependency confusion research

- Source: [Dependency confusion research 2021-02-09](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610); published 2021-02-09; consulted 2026-12-20; Firsthand report / operator or researcher.
- Versions: Specific organizations/configs; correction Bind source/name and fail closed.
- Actor/conditions: External publisher controls matching name.
- Mechanism: Private/public namespace collision with permissive resolution.
- Reported/conditional impact: Researcher demonstrated authorized execution.
- Control and limitations: Not general resolver law or proof absent registry config..

## SC-054 — Vite look-alike viteplugiin

- Source: [GHSA-4wx8-m8qq-j9j7](https://github.com/advisories/GHSA-4wx8-m8qq-j9j7); published 2026-07-27; consulted 2026-12-20; Attributed malware advisory.
- Versions: 1.0.28; correction Remove; no fixed version.
- Actor/conditions: Malicious look-alike imported as plugin.
- Mechanism: Hostile code executes at config evaluation.
- Reported/conditional impact: Dev/CI machines at risk.
- Control and limitations: Verify identity and remove; attributed malware report, name resemblance alone not proof..
