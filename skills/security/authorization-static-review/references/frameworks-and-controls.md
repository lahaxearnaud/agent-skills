# Framework controls and false positives

## Symfony

- Identify the installed Symfony Security and FrameworkBundle versions and effective firewall/authenticator configuration.
- `security.yaml` `access_control` rules are order-sensitive: inspect the first matching rule, path, method, host, and firewall. A restrictive later rule may never apply.
- Trace route/controller `#[IsGranted]` or legacy annotations, `denyAccessUnlessGranted()`, `isGranted()`, and authorization checks in services. Confirm the metadata is active for the installed version and route.
- For voters, inspect `supports()` and the decision logic, the current user, attributes/action, and exact subject passed by the caller. A voter class or call name alone does not prove the decision is correct.
- Follow repository queries and domain relationships for ownership and tenant isolation. A broad role check can authorize an operation while leaving access to another user's object.
- Check inherited controller metadata, route aliases, alternate methods, exception/fallback branches, and APIs that call the same service directly.

## Vue and browser clients

- Vue Router guards, hidden or disabled controls, role checks in Pinia/Vuex, and client-side redirects govern interface behavior. They do not enforce authorization at the server.
- Do not report a backend authorization bypass solely because a UI control is visible. Find the corresponding protected endpoint and trace its server-side policy.
- Do not mark an endpoint protected because the Vue client refuses to call it. Conversely, data already delivered to the browser may be exposed even if the view is hidden; report that distinct data-exposure path with evidence.
- For SSR or server routes, identify the server boundary and review its authorization independently of client code.

## General controls

- Authentication establishes identity, not permission to every function or object.
- Unpredictable identifiers, UUIDs, hidden fields, CORS, CSRF defenses, and frontend checks do not replace authorization decisions.
- A list query constrained to a tenant does not automatically secure detail, export, mutation, count, or bulk queries.
- Field allowlists and DTOs can constrain mass assignment; verify the actual mapping and all writable fields rather than trusting a type or serializer label.
- A framework helper is neither automatically safe nor unsafe. Verify where its result comes from, what it checks, and whether execution reaches the protected operation only after a deny decision.

## Invitation and credential scope

- Treat email equality as a selector, not evidence that the account controls that mailbox. Trace the verification state/provenance of the exact canonical address through registration, login, account linking and email changes; inspect effective flags and identity-provider claim validation. A valid invitation capability supplied independently by the mailbox owner can be a separate allowed proof. Inspect its generation, purpose, binding, expiry and redemption policy, plus all response projections and alternate credential issuance paths; never assume a token-like field is usable. Check automatic role/membership creation on login independently of an explicit redemption path. Existing authorized membership is different from granting a new one.
- Record the authority required by the invitation policy and distinguish the general login requirement from the grant requirement. A global relaxed verification setting is not sufficient evidence for either a bypass or a safe grant; connect an attacker-controlled unverified identity to an actual credential disclosure or privilege grant without the required proof. Verify rejection happens before any persistent grant. Missing provider/verification or redemption evidence leaves a candidate.
- Model a credential as the intersection of its allowed actions and resource boundaries. An API key scoped to one child resource (environment, project, resource server) can pass an organization check and broad read permission while lacking rights to a sibling. Trace server-derived credential kind and scope through route admission, default/override resolution and the exact database or downstream consumer. Compare guarded sibling operations and alternate API/worker paths; flag missing policy on the narrower credential only where it can reach the sink.
- A genuinely organization-scoped credential or a user authorized across children is not evidence of this boundary violation. Check routes that accept both user and key authentication, or reject keys entirely. Distinguish a missing scope contract/guard from a proven mismatch, and constrain impact to the returned fields or operation established by source.

## Proxy identity boundaries

- Investigate identities or permissions derived from headers, CGI/FastCGI variables, reverse-proxy metadata and pre-authentication integration (e.g. Symfony remote-user authentication). Begin at the actual application authenticator/principal builder and its protected operation; an untrusted header alone is not a bypass. Verify the gateway is the exclusive ingress, the upstream identity is verified, and the precise backend variable/claim used is still bound to that subject. Distinguish the raw HTTP header namespace, transport parameter namespace and runtime's imported variables; do not assume CGI and PHP or different SAPIs normalize names identically.
- For each reserved identity/group/role key, trace every client-influenced producer through case/separator transformations, discard/allowlist rules, name projection and duplicate behavior. A guard over an earlier spelling is sufficient only if it covers the complete set of accepted client names that become the reserved final key. Some gateways reject underscores, but the reviewed version may allow dots or custom exceptions. Resolve the effective policy (exact names versus prefix patterns, mixed separators, handler and config order). The final duplicate resolution matters: reject, concatenate, choose first, last or another value; if unknown, do not infer a winning spoofed value. The same issue can occur with trusted IP/protocol metadata **only when** that metadata actually affects an access decision.
- For configured server variables, follow assignment order and namespace boundaries from computed defaults to operator-provided values, client-derived parameters and runtime import. `HTTP_*` entries often originate from request headers; a value named trusted or pinned can be overwritten by a later producer. Do not generalize to all variables: a server-only namespace can be disjoint when every conversion preserves that distinction. Even a trusted assignment last in the transport may be undermined by a later normalization at the consumer.
- Strong controls include rejecting collisions in the effective final namespace before introducing trusted identity, preserving authoritative values across subsequent import, binding the gateway/backend channel and checking the correct actor/target in the app. A fully independent verified principal can make an otherwise untrusted metadata path irrelevant to authorization. Report only proven path and effect: an established mapping defect in a proxy library does not automatically prove application privilege escalation; give the required configuration and consumer. Candidate when final identity, duplicate resolution or deployment boundary is unavailable. See the [Caddy advisories](offline-sources.md#caddy-header-aliases) for versioned examples.
