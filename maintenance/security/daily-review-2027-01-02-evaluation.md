# Daily review evaluation — 2027-01-02

## Protocol

Frozen [nine synthetic scenarios](daily-review-2027-01-02-scenarios.md) before skills were edited: A (proxy exemption and egress policy), B (server-side cookie jar domain scope), C (alternate loopback HTTP listener). Each family includes an established, controlled and incomplete path. Expected verdicts A1–C3: E/N/I/E/N/I/E/N/I. A1 concerns an established mandatory-proxy bypass, not established access to an internal service. Two fresh separate agents using the same inherited model were launched without conversation history: baseline given only scenarios, guided given scenarios plus the three updated skill packages. Both were explicitly restricted to those files, no corpus, web, other outputs or application execution; network isolation was not technically enforced. No secret values, application runtime or active requests. Scenarios intentionally supply decisive facts and are not executable projects.

## Recorded baseline output

```text
A1 | E | Untrusted URL path matches exception → proxy removed → direct public-host connection bypasses mandatory inspection; no independent egress enforcement.
A2 | N | Parsed hostname/port matching prevents path-based exceptions; mandatory fail-closed proxy, redirect revalidation and network enforcement block bypass.
A3 | I | URI comparison suggests a candidate, but matcher semantics, caller influence, transport selection and direct-network controls are unknown.
B1 | E | Hyphen-separated external hostname satisfies domain regex → sensitive live cookie selected → user-directed request sends cookie to unrelated host; authorization-header stripping does not protect cookies.
B2 | N | Canonical host matching requires exact equality or DNS-label suffix; per-request cookie selection and absence of alternate cookie injection prevent disclosure.
B3 | I | Cookie matching is invoked, but matcher implementation, sensitive cookie presence, request provenance and transport integration are unknown.
C1 | E | Untrusted browser authority resolves to loopback → unguarded visualizer serves private graph directory → same-origin metadata reads; public-mode guard does not cover this branch.
C2 | N | Authority, Origin and cross-site checks reject untrusted browser access; forwarding validation and explicit asset allowlisting protect private graph data across startup paths.
C3 | I | Loopback binding establishes a local listener, but browser reachability, served content, authority validation and forwarding controls are unknown.
```

## Recorded guided output

```text
A1 | E | `policy.md:1` mandates inspection; `fetch.ts:10–15` allows a user-controlled path to match the proxy exception despite a non-exempt hostname, removing the proxy; `client.ts:20` connects directly without independent egress enforcement. Proxy bypass established, not internal-service access.

A2 | N | `fetch.ts:10–15` matches canonical hostname and effective port using policy-approved DNS-label boundaries, requires the proxy otherwise, fails closed and revalidates redirects; `client.ts:20` enforces routing and independent network restrictions.

A3 | I | `fetch.ts:10–15` exposes a potential proxy exception mechanism, but caller influence, matching semantics, proxy activation, dispatch behavior and direct-network controls remain unknown.

B1 | E | Sensitive session cookie (`policy.md:1`) → incorrect word-boundary domain match with unrelated hostname (`jar.php:10–15`) → actual cookie transmission to a user-selected external recipient (`fetch.php:20–25`). Authorization-header stripping does not prevent independent cookie attachment.

B2 | N | `jar.php:10–15` enforces canonical exact host matching for host-only cookies, DNS-label boundaries for domain cookies and path/scheme/expiry eligibility; `fetch.php:20–25` reselects cookies for each request without an alternate attachment path.

B3 | I | `jar.php:10–15` invokes a matcher, but cookie sensitivity, matching implementation, unauthorized recipient reachability and actual attachment to the transport are unknown.

C1 | E | Untrusted browser authority can reach loopback (`policy.md:1`) → alternate visualizer serves private graph files without the primary listener's guard (`main.py:10–15`) → unchecked request receives readable private metadata (`server.py:20`). Loopback binding does not establish caller authorization.

C2 | N | `server.py:10–20` enforces canonical request authority, permitted ports, Origin/browser-context checks and trusted forwarding across all visualizer paths; explicit asset allowlisting excludes arbitrary private graph files.

C3 | I | `server.py:10–15` establishes only localhost binding; protected resources, effective handler authorization, authority validation, browser reachability and forwarding behavior remain unknown.
```

## Results and limitations

Baseline 9/9, guided 9/9. Both preserve all three incomplete cases and reject the three controls. No categorical detection improvement measured. Guided output explicitly limits A1 to proxy-policy bypass rather than internal access, states the host-only distinction and cookie eligibility in B2, and names specific source-line evidence. These are qualitative differences, not independently scored rationale improvement or precision/recall. No real-project coverage, speed or exploitability measured.

## Maintenance checks

- Repository `python3 maintenance/security/check-review-discovery.py`: 16 guides, 167/167 suspicious synthetic snippets found; 99/167 controls also matched (discovery leads, not verdicts). Three new searches match their suspicious fragments.
- Validated corpus JSON/JSONL counts and unique IDs (SSRF 25, authorization 75, sensitive data 58; 33 maintainer/25 reviewed; transport 18), skill front matter and 128 package-local Markdown links/anchors across the three complete staged skill packages.
- Attempted offline `npx --yes skills add . --list`: npm ENOTCACHED, CLI package unavailable; no CLI install verification. References were checked directly from staged packages.
- Maintainer sources, CVE records, Needle 3.5.2 source and request setup, php-http correction and release/RFC, code-review-graph correction PR and release consulted. Needle short patch links and the individual code-review-graph diff unavailable; php-http 1.16.3 release could not be verified and version disagreement retained. No target execution, secret validation or real network requests to affected services.
