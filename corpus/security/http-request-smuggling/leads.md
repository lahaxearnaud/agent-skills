# Adjacent and incomplete sources — 2026-12-23

Not counted as case records. These are useful future research directions, not an established desync finding.

- [Akamai CVE-2025-54142](https://www.akamai.com/newsroom/security-advisory/advisory-cve-2025-54142-http-request-smuggling-via-options-body): vendor search excerpt describes origins failing to consume a body on OPTIONS and connection termination mitigation. Direct page unavailable in this run; verify full notice and its deployment constraints before promotion.
- [h2 GHSA-6hr6-w5qg-qmwg / CVE-2026-71554](https://github.com/python-hyper/h2/security/advisories/GHSA-6hr6-w5qg-qmwg): maintainer advisory read, duplicate Host lines reach application in h2 <=4.4.0, fixed 4.4.1. If a consumer translates to H1 it may emit conflicting authority metadata; this is a related parsing/routing primitive, not by itself proof of a message-count disagreement.
- [Pingora CVE-2026-105298 / GHSA-mgg9-6xw2-jfgp](https://github.com/cloudflare/pingora/security/advisories/GHSA-mgg9-6xw2-jfgp): maintainer advisory read, <0.9.0, fixed 0.9.0. Inconsistent H2 authority and Host between filters/cache and upstream can create a virtual-host routing/cache mismatch. Requires those decisions and distinct upstream content for poisoning; adjacent authorization/cache behavior, not established framing desync.
- AWS/CDN/load balancer, WebSocket, HTTP/3, and proxy cache interactions require actual versioned contracts. Do not infer cross-hop behavior from an application API.
