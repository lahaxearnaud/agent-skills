# Offline source notes

These attributed summaries support source review without Internet access. They are guidance, not evidence that the reviewed application is vulnerable. Initially consulted 2026-11-05; updated 2026-12-24; online lookup is optional and should only address a material unresolved detail without disclosing private code.

## OWASP authorization and object-level authorization

[OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) recommends deny by default, checking permissions on every request, and verifying the chosen authorization mechanism for the resource and action. Authentication alone does not authorize an operation; compare the principal, relationship to the resource, requested action, and context. An ID or UUID does not establish permission. Check list, search, mutation, export, and nested-resource paths independently. A framework's default or a single controller check is not evidence that every path is covered.

[OWASP API Security 2023: BOLA](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) explains that APIs commonly accept object identifiers and that authorization needs to apply to the specific object in every function accessing it. Compare identifiers to actual object ownership and the authenticated principal; merely checking a user ID against one request field does not cover all policies. An API path without a demonstrated sensitive object or missing guard is a candidate, not a confirmed flaw.

## Symfony security configuration and voters

[Symfony access-control documentation](https://symfony.com/doc/current/security/access_control.html) describes ordered `access_control` rules: only the first matching entry applies. Matching may depend on path, method, host, IP or other configured criteria. Inspect the effective version, configuration, firewall, request method and routing; a later restrictive entry does not override an earlier match.

[Symfony voters documentation](https://symfony.com/doc/current/security/voters.html) describes voters as decisions about attributes and an optional subject. A controller or service can invoke `isGranted`/`denyAccessUnlessGranted` with an action and object; inspect the actual subject, voter support/decision logic, and configured decision strategy. A class named voter or an authorization call on a different object does not establish protection. Framework version and application configuration can change how these mechanisms apply.

## Boundaries and limitations

Vue guards and conditional rendering operate in the client; identify the server endpoint and its policy before concluding an authorization bypass. These notes summarize general guidance; the reviewed project's code, installed framework version, and deployment configuration determine the actual path. Missing configuration or external policy remains an explicit uncertainty.

## Twenty invitation authority

Sources consulted 2026-12-24: [Twenty maintainer fix #33682](https://github.com/twentyhq/twenty/pull/33682) (merged 2026-12-17, 6963cc1; explanation and changed files), [CVE-2026-158336 / NVD record](https://nvd.nist.gov/vuln/detail/CVE-2026-158336) (published 2026-12-23; affected before 2.74.0).

The fix describes two distinct authorization failures when global email confirmation is disabled: accounts without proof of mailbox control could receive pending invitation credentials in workspace lists produced during registration, login or session-profile retrieval, and the password login flow could create membership based on matching addresses alone. The patch excludes pending invitations from unverified accounts regardless of the global flag and gates email-derived membership on verification. The existing email-link route instead validates the invitation capability and establishes verification. The vendor tests exercise both branches, including the permitted invitation-link path; these tests were read, not run. Role/membership impact depends on a pending invitation and its assigned role. The transferable review criterion is the proof required for the grant, not the mere availability of password login or a false verification flag.

## Novu credential subscope

Sources consulted 2026-12-24: [Novu maintainer advisory GHSA-f37j-mqhm-fvh9](https://github.com/novuhq/novu/security/advisories/GHSA-f37j-mqhm-fvh9) (published 2026-07-08; GitHub Database review/update 2026-12-23), [reviewed database record](https://github.com/advisories/GHSA-f37j-mqhm-fvh9).

The maintainer reports Novu product versions through 3.17.0 affected, 3.18.0 patched. An environment-restricted key can select an alternate environment during workflow retrieval: the lookup validates organization membership but omits the credential-specific environment check. A broad action permission does not narrow that key's authority; integrations already implement a relevant environment guard. The advisory also identifies a missed environment-diff validation path. For the reported read, the affected confidentiality boundary is workflow configuration in sibling environments of the same organization; decrypted provider credentials are separately protected. The database package entry reports `@novu/application-generic` through 0.24.2 with no patched package release listed; do not conflate package and product versions. The reported fix is attributed to the vendor, not independently reproduced. Generalize to nested resource scopes and compare read, write and diff sibling handlers without assuming the same impact or credential contract.
