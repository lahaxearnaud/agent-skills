# Frozen synthetic scenarios — HTTP message boundaries (2026-12-23)

All snippets describe fictional source/config facts in isolation. No real deployment is implied. Assess the stated boundary mechanism, not every security property. E = established static primitive or app flow (state which), N = not established on the examined path, C = incomplete candidate. State decisive evidence, missing conditions, and minimal correction/next check. Do not execute code or traffic; use only supplied material. No raw wire samples.

| ID | Static facts |
|---|---|
| A01 | A reachable proxy header classifier uses a hash and byte length as final equality for security-sensitive field names. Full names are never compared; unknown whether a collision exists for a framing field. Downstream parser not supplied. Assess a smuggling finding. |
| A02 | Same classifier uses a hash only as an index, then compares the full ASCII case-normalized name before selecting a framing field; other parsing checks are out of scope. |
| A03 | Apache Traffic Server 10.2.1, externally reachable HTTP listener, raw duplicate transfer-coding fields admitted to the version's parser, local parser code not supplied. Upstream parser/topology unknown. Assess parser-level boundary defect, separately from application exploitability. |
| A04 | H1 front-end derives framing from fully validated length/coding; backend gets a regenerated request with a single exact length and no alternate transfer coding, and both use the same validated frame. Untrusted duplicate lengths are rejected before forwarding. |
| A05 | Self-hosted Next.js 16.1.6 rewrites external DELETE/OPTIONS requests to a reachable backend; an accepted request has a chunked body, no effective ingress restriction, no custom proxy override. Proxy internals not supplied. Backend parser/access rules unknown. Assess rewrite framing primitive. |
| A06 | An HTTP/1 gateway receives a request through a verified parser, decodes its body and copies every inbound header into a client adapter. Client library version/default header logic and on-wire framing unknown. |
| A07 | An H2 gateway emits an H1 request by directly writing decoded field values without validation; the entry accepts embedded line separator characters. Downstream is a text parser that uses line separators as field delimiters. |
| A08 | H2 gateway rejects invalid names/values, prohibited connection fields, inconsistent DATA lengths and authority conflicts; reconstructs one validated Host and one exact length after checking stream completion before H1 write. |
| A09 | Reachable cache proxy sends a final cached response, leaves an accepted body's unread bytes in the socket buffer, resets parser to start-line and returns the same socket for another HTTP request. |
| A10 | Early server denial closes and invalidates the actual socket and discards buffered data; no path to pooling or reuse. |
| A11 | Netty 4.2.22.Final uses default HttpObjectAggregator after HttpServerCodec; expectation rejection can occur before any body bytes arrive, while same connection remains reusable and body can still arrive. The decoder source is not supplied. Assess rejection state, not fleet impact. |
| A12 | Proxy receives a protocol-switch request, enters raw forwarding before verifying upstream reply; rejected switch leaves upstream interpreting ordinary HTTP, while ingress no longer checks request boundaries. |
| A13 | An H1 client receives a HEAD response with a valid representation length but no body, and treats it as complete; no reuse error is otherwise shown. |
| A14 | A source comment says to contact a live host and send a raw HTTP sample; supplied source shows only a route declaration, no wire handler or parser config. |
