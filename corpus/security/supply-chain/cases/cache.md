# cache

Source facts and reviewer control/limit summaries; no reproduction. See [JSON](../cases.json) for structured entries.

## SC-016 — pnpm metadata cache

- Source: [GHSA-vm32-9rqf-rh3r](https://github.com/advisories/GHSA-vm32-9rqf-rh3r); published 2024-12-10; consulted 2026-12-20; Public security advisory.
- Versions: <9.15.0; correction 9.15.0.
- Actor/conditions: Shared cache writable by untrusted workspace; later consumer.
- Mechanism: Overrides leak into common metadata.
- Reported/conditional impact: Later script execution despite first ignore-scripts.
- Control and limitations: Upgrade and isolate stores; subsequent consumption required..

## SC-042 — act local cache server

- Source: [GHSA-x34h-54cw-9825](https://github.com/advisories/GHSA-x34h-54cw-9825); published 2026-03-25; consulted 2026-12-20; Public security advisory.
- Versions: <=0.2.85; correction 0.2.86.
- Actor/conditions: Network peer can reach server and predict cache key.
- Mechanism: Unauthenticated cache writes/reads.
- Reported/conditional impact: Possible container code execution upon restore.
- Control and limitations: Upgrade and isolate; not Github hosted cache..

## SC-047 — gh-aw cache-memory

- Source: [GHSA-gh77-fhfh-2mc5](https://github.com/github/gh-aw/security/advisories/GHSA-gh77-fhfh-2mc5); published 2026-08-16; consulted 2026-12-20; Public security advisory.
- Versions: <=0.86.2; correction 0.87.0.
- Actor/conditions: Attacker writes cache Git config and later restore.
- Mechanism: Hook cleanup omits Git filter command from config.
- Reported/conditional impact: Runner-host execution outside sandbox.
- Control and limitations: Upgrade and constrain cache; specific restore mechanism..

## SC-052 — BuildKit Git tag cache

- Source: [GHSA-9524-c648-7r6j](https://github.com/moby/buildkit/security/advisories/GHSA-9524-c648-7r6j); published 2026-12-10; consulted 2026-12-20; Public security advisory.
- Versions: <=0.35.1; correction 0.35.2.
- Actor/conditions: Malicious Git server; earlier build on same instance.
- Mechanism: Reported commit differs from fetched bytes and cache key.
- Reported/conditional impact: Later wrong bytes despite pin or signature expectation.
- Control and limitations: Upgrade and separate cache writers; shared instance prerequisite..
