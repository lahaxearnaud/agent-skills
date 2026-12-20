# quotas and paid effects — reviewed public reports

Consulted 2026-12-20. Source-attributed paraphrases, not reproduced. Versions are historical advisory boundaries, not a recommendation to deploy the minimum fixed version. Actor/impact depends on the consuming application.

## CVE-2026-25043 — Unthrottled password reset sends repeated emails

- **Technology:** Budibase / Node low-code
- **Source:** [Maintainer security advisory](https://github.com/Budibase/budibase/security/advisories/GHSA-277c-prw2-rqgh); published Apr 2, 2026; consulted 2026-12-20.
- **Affected:** <3.23.25. **Patched:** 3.23.25.
- **Actor / controlled input:** Unauthenticated caller repeating requests for victim address
- **Flow and mechanism:** Every accepted reset sends transactional mail; no effective IP/account/abuse gate.
- **Documented impact:** Reported inbox flooding, potential provider expense and quota exhaustion.
- **Control / review recommendation:** Upgrade; enforce actor/recipient/global budgets before provider call and deduplicate requests.
- **Limits / relationships:** Billing depends on actual provider contract, no local reproduction.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2026-119701 — Aliased reset mutation bypasses batch size budget

- **Technology:** WPGraphQL / PHP
- **Source:** [Maintainer security advisory](https://github.com/wp-graphql/wp-graphql/security/advisories/GHSA-f5f8-v768-93c8); published Oct 15, 2026; consulted 2026-12-20.
- **Affected:** <=2.24.0. **Patched:** 2.24.1.
- **Actor / controlled input:** Unauthenticated GraphQL caller; repeated aliased reset mutation
- **Flow and mechanism:** Each alias invokes resolver/provider; batch_limit counts different unit.
- **Documented impact:** Provider quota exhaustion, legitimate mail disrupted, reset keys rotated.
- **Control / review recommendation:** Upgrade; bound mutation invocations (default one per request) plus cross-request sender/recipient/global budgets.
- **Limits / relationships:** Narrow fix for reset mutation, not all email-capable mutations.
- **Evidence:** Advisory text consulted; no local reproduction.

## CVE-2024-38316 — Authenticated email send insufficiently throttled

- **Technology:** IBM Aspera Shares
- **Source:** [Vendor security notice](https://www.ibm.com/support/pages/node/7182490); published Feb 5, 2025; consulted 2026-12-20.
- **Affected:** 1.9.0–1.10.0 PL6 (vendor bulletin). **Patched:** 1.10.0 PL7 (Linux vendor bulletin).
- **Actor / controlled input:** Authenticated user; repeated email sends
- **Flow and mechanism:** Frequency restriction insufficient; repeated mail dispatch.
- **Documented impact:** Vendor reports email flooding or DoS.
- **Control / review recommendation:** Apply vendor fix; actor, recipient and aggregate quotas.
- **Limits / relationships:** Vendor does not expose detailed handler or limiter implementation; financial loss not established.
- **Evidence:** Advisory text consulted; no local reproduction.
