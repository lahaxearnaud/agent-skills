# Trace topology, code and evidence

## Locate the actual consumer

Build a per-hop table before a conclusion:

| Hop | Evidence to collect |
|---|---|
| Ingress / WAF / CDN | Effective listener, accepted protocol, route, parser version/options, what is checked and what is forwarded; direct/bypass paths |
| Gateway / reverse proxy / cache | Input raw vs normalized headers, rewrite rule, transfer-decoding/body transform, serializer, error/cache branches; protocol and pool on outgoing leg |
| Origin / application | HTTP server/parser, framework adapter, route ownership and independent auth; who consumes/discards body, when response is emitted |
| Outbound HTTP client | Header provenance and default header insertion, body type/size/framing, HTTP version and redirect/retry behavior, destination and client pool |
| Response consumer | Parser, actual pairing, reuse/eviction and caching rules, consumer identity, observable impact |

Record `file:line` or supplied contract at each step. An effective deployment manifest can differ from an example/default config. Follow include order, Helm/Compose/env overrides, feature flags, resolved image or dependency version, and CDN modes. Do not query remote infrastructure or assume runtime config. Find alternate listeners and protocol negotiation/downgrade paths. Libraries and gateways can establish an unsafe primitive without proving the consuming topology.

## Stack-specific review pivots (not universal API guarantees)

- PHP/Symfony: inspect Nginx/Apache/Varnish/Traefik or gateway config, FastCGI vs HTTP on each leg; HttpFoundation's parsed Request is not raw wire framing. Follow custom reverse proxy/controller/client that copies inbound headers/body into Symfony HttpClient, cURL, PSR-7 or raw streams. Recompute from actual forwarded representation; verify exact library version/options and actual emitted request. A route reading no body is not necessarily unsafe if its server drains/closes.
- JavaScript/Node: inspect Next.js rewrites, HTTP proxy middleware, http/https server and client options, rawHeaders vs normalized headers, streaming, `upgrade` / `connect` events and socket/Agent ownership. Node documentation lists `insecureHTTPParser` and duplicate-header handling options; do not equate any single option with exposure, verify version/route/consumer. Browser JS cannot be assumed to set arbitrary wire framing; server-side/SSR/gateway context differs.
- Java/Netty: inspect pipeline order, HttpServerCodec/HttpObjectDecoder, HttpObjectAggregator, `closeOnExpectationFailed`, event-driven state resets and channel close/release. Check all early errors and dependency versions, not just a successful happy path.
- Python/Rust/C/C++: inspect h2 consumer and protocol translation, HTTPX2 request construction, Pingora filtering/cache/upgrade and ATS header lookup/transfer-coding parsing. Search resolved packages, actual code and enabled feature paths. For native code, validate checked numeric conversion and buffer lifetime, but memory corruption and resource consumption have separate scopes.
- Proxy config: inspect upstream HTTP version and request buffering, header-setting/rewrites, connection pooling or keepalive, streaming and allowed routes. Nginx request buffering affects when bytes are sent upstream; it is not proof of parser equivalence. WAF checks only the representation or request it actually sees.

## Decision and report

| Status | Required evidence |
|---|---|
| Established static primitive | Reachable controlled input, actual parser/serializer or lifecycle defect, violated boundary contract; note consumer/topology conditions still unknown. |
| Established static app flow | In addition, actual disagreement/state transition/recipient and reachable downstream processing; describe conditional security effect; no exploitation claim. |
| Candidate | One or more material facts missing: exact version, raw headers, transform, downstream parser, reuse, ingress route, version-specific mitigation or other control. Specify checks. |
| Not established for this path | Proven identical framing/validated regeneration, terminal close before reuse, inaccessible path, or missing mechanism disproved. Scope limited; no all-clear. |

For a report, provide violated invariant, actor, precise protocol and per-hop file:line trace, accepted/forwarded semantics, control and ordering, state/ownership, versions and preconditions, direct effect vs contingent impact, and correction/regression conditions. A security filter and upstream must evaluate the same logical message. Require a concrete plausible framing or state path for a candidate, not an arbitrary route with no parser or forwarding evidence. For an advisory-based established primitive, match its exact triggering semantics; duplicated field lines are not necessarily duplicate invalid coding values. Avoid calling every duplicate field, cache hit, Upgrade handler or HTTP version change exploitable. A parser CVE with a blocked path stays dependency exposure, not a proven application finding. No raw production traffic, offensive samples or secret-bearing logs.
