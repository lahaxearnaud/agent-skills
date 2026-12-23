# Offline HTTP sources and case notes

All notes consulted on 2026-12-23. Original paraphrases and API identifiers only; URLs are optional verification/provenance, not runtime dependencies. Sources describe specific versions; local deployment and actual dataflow require verification. No payloads or reproduction.

## Standards and documentation

- [RFC 9112 (HTTP/1.1), §§2.2, 5, 6.1–6.3, 7.1, 9.3, 11.2](https://datatracker.ietf.org/doc/html/rfc9112): message boundaries are byte-based. Request framing is independent of method. The standard defines valid length/coding handling, strict error/connection termination for invalid framing, and a narrow processing-and-removal path for conflicting fields. Identical valid length values may be normalized; differing or malformed lengths are errors. Persistent servers must consume the frame or terminate the connection, and clients must finish the response before reuse. Response length depends on status/request context. See [protocol contracts](protocol-contracts.md) for the corresponding review criteria.
- [RFC 9113 (HTTP/2), §§8.1.1, 8.2.1–8.2.2, 8.3.1](https://www.rfc-editor.org/rfc/rfc9113.html): invalid header/control fields and content-length vs DATA-size mismatches are malformed, with exceptions for responses defined to have no content. H2 prohibits connection-specific fields; TE is limited to trailer negotiation. When converting to H1, derive Host from validated authority and replace the old Host unless intentionally rewriting target. Verify actual translator and stream handling.
- [RFC 9110 (HTTP semantics), §7.6.1 and §8.6](https://www.rfc-editor.org/rfc/rfc9110.html): intermediary connection options designate hop-specific fields; they must not be blindly forwarded, and length represents decimal octets. Treat field metadata and reconstructed outbound policy separately. See RFC 9112 for concrete framing precedence.
- [Node.js HTTP API v26.15.0](https://nodejs.org/api/http.html): documents a lenient parser opt-in (`insecureHTTPParser`, default false, discouraged) and duplicate-header joining options, whose behavior depends on fields/API and version. Inspect raw versus normalized headers and actual configured parser; presence of a flag is not an application flaw.
- [Nginx proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html), proxy_request_buffering: reading the complete client body before upstream transmission versus streaming is configurable; chunked incoming bodies can still be buffered depending on proxy protocol version. Check deployed version, includes and route. Buffering does not itself establish equivalent interpretation or safe reuse.

## Source-consulted cases

### H01 — CVE-2026-150536 (Apache Traffic Server)

[Apache Traffic Server — vendor advisory](https://trafficserver.apache.org/security-2026-12.html), December 2026 advisory (consulted 2026-12-23). Affected: 9.0.0–9.2.16; 10.0.0–10.1.5; 10.2.0–10.2.1. Fixed: 9.2.17 / 10.2.2.

- **Conditions:** Untrusted HTTP field names at the proxy.
- **Mechanism / attributed impact:** A fast header-name classifier confused different names with matching hash and length; vendor reports a request-smuggling consequence. A hash hit is not field-name equality.
- **Correction / review inference:** Upgrade the affected branch; reviewer inference: verify complete case-insensitive name equality after hash/length filtering, before selecting framing semantics.
- **Limits:** Vendor bulletin does not supply an audited deployment or complete code path; no collision strings or reproduction retained.

### H02 — CVE-2026-150577 (Apache Traffic Server)

[Apache Traffic Server — vendor advisory](https://trafficserver.apache.org/security-2026-12.html), December 2026 advisory (consulted 2026-12-23). Affected: 9.2.15–9.2.16; 10.1.4–10.1.5; 10.2.0–10.2.1. Fixed: 9.2.17 / 10.2.2.

- **Conditions:** Untrusted repeated transfer-coding fields.
- **Mechanism / attributed impact:** The proxy classified a request with duplicate chunked coding as having no body, and interpreted unconsumed bytes as another message. The announced effect is request smuggling.
- **Correction / review inference:** Upgrade; reviewer inference: retain full field multiplicity and ordered codings, reject repeated/invalid framing and ensure an error is terminal to that connection.
- **Limits:** No claim about which downstream deployments expose cross-user effects; distinct from H01's identity error.

### H03 — CVE-2026-2835 / GHSA-hj7x-879w-vrp7 (Pingora (pingora-core))

[Pingora (pingora-core) — maintainer advisory](https://github.com/cloudflare/pingora/security/advisories/GHSA-hj7x-879w-vrp7), 2026-03-05. Affected: <=0.7.0. Fixed: 0.8.0.

- **Conditions:** Externally influenced HTTP requests, primarily standalone proxy in front of backends accepting HTTP/1.0.
- **Mechanism / attributed impact:** Incorrect treatment of HTTP/1.0 request body delimitation and multiple transfer-coding values can disagree with backend framing.
- **Correction / review inference:** Upgrade; review protocol-version validity, reject ambiguous framing at every reachable ingress and regenerate consistent outbound framing.
- **Limits:** Maintainer excludes Cloudflare CDN paths because their ingress already rejects ambiguity; downstream bypass/cache/session effects are conditional.

### H04 — CVE-2025-4366 / GHSA-93c7-7xqw-w357 (Pingora (pingora-proxy / pingora-core))

[Pingora (pingora-proxy / pingora-core) — maintainer advisory](https://github.com/cloudflare/pingora/security/advisories/GHSA-93c7-7xqw-w357), 2025-06-20. Affected: <0.5.0. Fixed: 0.5.0 (fix fda3317).

- **Conditions:** Attacker-controlled request body on a caching proxy cache-hit path; persistent HTTP/1.1 connection.
- **Mechanism / attributed impact:** A cache-hit shortcut failed to maintain the request-body boundary, allowing bytes from a body to affect following requests; maintainer reports unauthorized request execution/cache poisoning.
- **Correction / review inference:** Upgrade; trace early responses and verify complete bounded consumption of the accepted frame or actual socket closure before reuse.
- **Limits:** Specific to the caching path; no claim that caching alone is unsafe or that all Pingora deployments were exposed.

### H05 — CVE-2026-2833 / GHSA-xq2h-p299-vjwv (Pingora (pingora-core))

[Pingora (pingora-core) — maintainer advisory](https://github.com/cloudflare/pingora/security/advisories/GHSA-xq2h-p299-vjwv), 2026-03-05. Affected: <=0.7.0. Fixed: 0.8.0.

- **Conditions:** Standalone proxy reachable by outside traffic; protocol-upgrade request.
- **Mechanism / attributed impact:** Forwarding switched to raw-stream mode before the origin confirmed a protocol switch, undermining the HTTP message boundary and proxy-level controls.
- **Correction / review inference:** Upgrade; require validated response and state transition before moving bytes into a tunnel, close or restore ordinary HTTP handling on rejection.
- **Limits:** Maintainer excludes Cloudflare CDN ingress with correct transition boundaries. Distinct from H03/H04.

### H06 — CVE-2026-29057 / GHSA-ggv3-7p47-pfv8 (Next.js (vendored proxy dependency))

[Next.js (vendored proxy dependency) — maintainer advisory + reviewed version ranges](https://github.com/vercel/next.js/security/advisories/GHSA-ggv3-7p47-pfv8), 2026-03-16. Affected: Reviewed range: >=9.5.0,<15.5.13; >=16.0.0-beta.0,<16.1.7; maintainer lists >=9.5.0. Fixed: 15.5.13 / 16.1.7.

- **Conditions:** Application-hosted rewrites to external backend, body-bearing DELETE/OPTIONS requests.
- **Mechanism / attributed impact:** Proxy header rewrite used method-dependent defaults that could suppress the incoming framing representation while leaving body bytes, causing a front/back disagreement.
- **Correction / review inference:** Upgrade; maintainer correction retains transfer coding on that path and inserts a zero length only if neither framing field exists. Reconstruct framing from emitted bytes, not method assumptions; authorize backend routes independently.
- **Limits:** No impact in providers handling rewrites at CDN level per maintainer. Upstream and Next.js reports are not counted as separate incidents. Reviewed ranges: https://github.com/advisories/GHSA-ggv3-7p47-pfv8.

### H07 — GHSA-38f8-5428-x5cv (Netty (netty-codec-http))

[Netty (netty-codec-http) — maintainer advisory](https://github.com/netty/netty/security/advisories/GHSA-38f8-5428-x5cv), 2026-05-05. Affected: <=4.2.12.Final; <=4.1.132.Final on relevant branches. Fixed: 4.2.13.Final / 4.1.133.Final.

- **Conditions:** Untrusted HTTP/1 framing at a decoder; upstream accepts and differently interprets invalid coding order.
- **Mechanism / attributed impact:** Decoder accepted a chunked coding even when an additional coding followed it. In this case the two HTTP agents can disagree about content boundaries.
- **Correction / review inference:** Upgrade; parse all codings as an ordered list, require final chunked coding when applicable and reject malformed request framing with connection closure.
- **Limits:** Maintainer describes a local example; a deployed upstream acceptance path is separate and must be established.

### H08 — GHSA-q5q7-jv2r-2vfm (Netty (netty-codec-http))

[Netty (netty-codec-http) — maintainer advisory](https://github.com/netty/netty/security/advisories/GHSA-q5q7-jv2r-2vfm), 2026-12-08. Affected: 4.2.0.Final–4.2.21.Final; <=4.1.141.Final as listed. Fixed: 4.2.22.Final / 4.1.142.Final.

- **Conditions:** HTTP/1 decoder plus default HttpObjectAggregator; rejection of a request with Expect; body bytes may already be buffered or arrive later.
- **Mechanism / attributed impact:** Rejection reset the decoder before consuming the frame. The fix preserves decoding for buffered content, permitting discard through the message end. The source warns about bytes arriving after a rejection while no body was buffered.
- **Correction / review inference:** Upgrade and check closeOnExpectationFailed=true / actual terminal close for expectation failure; ensure incomplete bodies never permit unsafe reuse.
- **Limits:** Vendor verification used EmbeddedChannel only, not a live proxy. The advisory explicitly documents a residual delayed-body case after the patch; do not infer all rejection paths safe from version alone.

### H09 — GHSA-847f-9342-265h (python-hyper/h2)

[python-hyper/h2 — maintainer advisory](https://github.com/python-hyper/h2/security/advisories/GHSA-847f-9342-265h), 2025-08-23. Affected: <4.3.0. Fixed: 4.3.0.

- **Conditions:** HTTP/2 fields from an untrusted client reach HTTP/1 serialization through a consumer.
- **Mechanism / attributed impact:** Insufficient field validation at the H2-to-H1 transition admits embedded line delimiters and breaks the downstream textual message boundary.
- **Correction / review inference:** Upgrade; validate field names and values at the conversion boundary; use a structured serializer and reject invalid control bytes before re-encoding.
- **Limits:** A consumer that never downgrades or already rejects such fields does not establish this path. No downstream exploitation reproduced.

### H10 — CVE-2026-84380 / GHSA-pf96-p4fj-6566 (HTTPX2)

[HTTPX2 — GitHub reviewed advisory (project advisory unavailable to direct open)](https://github.com/advisories/GHSA-pf96-p4fj-6566), 2026-08-18. Affected: <2.11.0. Fixed: 2.11.0.

- **Conditions:** Caller-supplied framing fields plus known-size body forwarded through an HTTP/1.1 client, downstream accepts conflicting framing.
- **Mechanism / attributed impact:** Default insertion in Request._prepare checked only the same field name rather than exclusivity, allowing automatic length plus caller transfer coding to coexist.
- **Correction / review inference:** Upgrade; do not copy framing fields from untrusted requests; have the serializer select one coherent framing after transformations.
- **Limits:** Reviewed advisory specifically distinguishes fixed-size bodies from streaming bodies with an explicit length in this release. Ambiguous emission is a primitive; downstream parser disagreement and reachability are required for an application-level smuggling conclusion.
