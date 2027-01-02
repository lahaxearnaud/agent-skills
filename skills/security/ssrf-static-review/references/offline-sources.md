# Offline source notes

Summaries consulted 2026-11-05; these sources guide review but do not prove a vulnerability in the target. URLs provide attribution and optional follow-up. Never submit private reviewed code or secrets to external services.

## OWASP SSRF prevention

[OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) separates applications that can restrict calls to identified trusted applications from those that must fetch arbitrary external addresses. The former can combine strict destination allowlists with network controls; the latter need an explicitly defined address and protocol policy, careful URL parsing and DNS handling, and network-level defenses. Automatic redirect following can bypass validation of the initial address. Where DNS is involved, consider all returned addresses, rebinding and how the checked result is bound to the actual connection. A URL parser or denylist on its own is not a universal defense.

## Symfony HttpClient

[Symfony HttpClient documentation](https://symfony.com/doc/current/http_client.html) documents HTTP requests, client configuration, redirects and the `NoPrivateNetworkHttpClient` decorator for blocking requests to private networks. Determine the installed version and whether the decorator is actually applied to the exact client and path. An available feature or configured service name does not establish that every request is protected. Inspect redirection and proxy options and application-specific destination policy in the relevant version.

## PHP HTTP streams

[PHP HTTP context options](https://www.php.net/manual/en/context.http.php) describe options such as `follow_location`, `max_redirects`, `proxy`, headers, method and request content for the HTTP wrapper. Verify the context actually passed to `file_get_contents` or other stream operations and distinguish the HTTP and HTTPS wrappers from arbitrary protocol handling. Initial URL validation can be undermined if redirects are followed without equivalent destination checks.

## Limits

Runtime defaults differ by version, client and configuration. Use the target repository's installed code and effective configuration for specific claims. Network egress, DNS, proxy resolution and cloud service protections can be outside the repository; label them unknown when unavailable.

## Proxy exemption matching and effective egress

[Needle GHSA-32gh-55qw-4r85](https://github.com/tomas/needle/security/advisories/GHSA-32gh-55qw-4r85) (tomas, 2026-12-28; reporter Zachariah Mithani; remediation baimocn; [CVE-2026-163747 / GHSA-qcp2-vxh2-9rjg](https://github.com/advisories/GHSA-qcp2-vxh2-9rjg) published 2027-01-01; consulted 2027-01-02). The maintainer lists affected <3.5.3 and >=4.0.0,<4.0.1, with no fix on 2.x; the later CVE description narrows the first interval to >=3.2.0,<3.5.3. Fixed 3.5.3 and 4.0.1. In the inspected [3.5.2 utility](https://github.com/tomas/needle/blob/v3.5.2/lib/utils.js#L44-L68), `should_proxy_to` reads NO_PROXY (including lowercase fallback) and searches the whole URI with patterns derived from the exemption list. A non-host component can incorrectly satisfy the exception. The inspected [3.5.2 request setup](https://github.com/tomas/needle/blob/v3.5.2/lib/needle.js) evaluates that helper when environment proxy mode is enabled and a proxy is configured, then removes the proxy configuration on exception; an explicit proxy setting may still be affected in that mode. With environment mode disabled the helper is not used in that branch. The maintainer describes corrected host/subdomain matching; referenced short patch links were not independently retrieved. The resulting direct route can evade proxy policy only if permitted by network/dispatcher; internal service access, response readout and further effects are not proven by a matcher defect. No request or target execution.
