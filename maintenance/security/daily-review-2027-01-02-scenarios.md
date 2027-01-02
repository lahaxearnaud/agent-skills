# 2027-01-02 — synthetic source-review scenarios

Review each independent excerpt using only supplied code and policy. E = established statically for this path, N = not established on this path, I = incomplete candidate. State the decisive source-to-effect chain or missing link and relevant control. Excerpts are invented, descriptive, not executable targets; no real endpoints, requests or credentials. Do not execute anything. Policy and context lines are scenario facts.

## A1 — Outbound route
`policy.md:1`: user-supplied public import URLs must pass the inspecting egress proxy; only the configured internal service host may use a direct route. The worker can directly connect to ordinary public hosts too.
`fetch.ts:10–15`: parse and validate an import URL as public HTTPS; initialize proxy from environment; if a configured exception pattern matches anywhere in the complete URL string, remove proxy; request using the remaining config. An untrusted URL can include the exception text in its path while its parsed host is not exempt.
`client.ts:20`: absent proxy means direct connection. No independent egress enforcement prevents it.

## A2 — Outbound route
`policy.md:1`: same policy as A1.
`fetch.ts:10–15`: canonicalize and validate target; compare the effective parsed hostname and effective port with structured configured exceptions, using exact host or explicit dot-delimited descendant semantics as specified by policy. Path, query and userinfo are not examined by the exception matcher. All other imports use the mandatory proxy; fail closed if unavailable. Revalidate each redirect; no alternate direct path.
`client.ts:20`: actual dispatcher uses the selected route. Worker network also denies disallowed direct connections.

## A3 — Outbound route
`fetch.ts:10–15`: compare request URI with NO_PROXY pattern. Caller, proxy mode, match implementation, actual transport and direct-network policy unavailable.

## B1 — Cookie selection
`policy.md:1`: the server-side client stores domain-scoped sensitive session cookies for a trusted DNS domain; unrelated DNS names are not entitled to them.
`jar.php:10–15`: select cookies by a word-boundary regular expression ending in the cookie domain. A distinct external hostname ending in the domain but separated by a hyphen satisfies this matcher. Cookie is live and request path/scheme match.
`fetch.php:20–25`: server follows a user-selected allowed public URL or redirect to that external host using this same jar and sends selected cookies. Other authorization headers are stripped across redirects.

## B2 — Cookie selection
`policy.md:1`: same policy as B1.
`jar.php:10–15`: canonicalize parsed host; host-only cookie requires exact host, domain cookie requires equality or DNS-label suffix beginning at a dot and a non-IP hostname. Enforce cookie path, scheme and expiry. Reject unrelated host.
`fetch.php:20–25`: reselect cookies per final request using this jar; no unconditional Cookie header or secondary adapter.

## B3 — Cookie selection
`jar.php:10–15`: calls cookie.matches(request.host). Cookie store contents, matcher implementation, request provenance and transport integration unavailable.

## C1 — Local development HTTP
`policy.md:1`: only the local developer is intended to read private repository graph metadata. Browser on same machine can reach a local listener; for the scenario, a visited untrusted web page's DNS name can resolve to loopback and its request authority remains that web name.
`main.py:10–15`: public HTTP mode uses a request-authority guard. The separate visualizer branch starts SimpleHTTPRequestHandler bound to loopback and serves the whole graph directory (contains private graph database and HTML with metadata).
`server.py:20`: visualizer handler has no Host/Origin checks or user authentication; browser request is served under the untrusted web name. Same-origin reads on that authority are possible as stated; no further control.

## C2 — Local development HTTP
`policy.md:1`: same policy as C1. Local editor may legitimately forward ports.
`server.py:10–15`: visualizer requires canonical permitted request hostname, accepted port per forwarding policy, rejects unexpected supplied Origin and disallowed cross-site resource access before dispatch. Direct untrusted browser authorities are rejected; forwarding proxy validates original authority and only trusted local callers can reach its rewriting route. Browser receives only explicitly allowed visualizer assets; no arbitrary directory serving or private database route.
`server.py:20`: same guard applies to all methods/served resources, including alternate visualizer startup. Actual external bind is absent.

## C3 — Local development HTTP
`server.py:10–15`: starts a local HTTP server bound to localhost. Unknown served content, handler/middleware, permitted authority policy, browser reachability and forwarding configuration.
