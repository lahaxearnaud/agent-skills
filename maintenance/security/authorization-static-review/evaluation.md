# Initial evaluation

The scenarios in [evaluation-scenarios.md](evaluation-scenarios.md) are synthetic review prompts, not observed vulnerabilities. The skill and examples were checked for distinctions between actor, object, action, effective guard, missing context, and client-only controls. These checks do not measure precision or recall; no independent controlled comparison or application execution was performed. Run those scenarios against future changes and record actual outputs before asserting improved detection.


## 2026-12-24 — Invitation authority and credential subscope

The [eight frozen synthetic excerpts](evaluation-2026-12-24-scenarios.md) exercise two positive invitation cases, a valid capability control, missing identity/token context, a positive child-scope bypass, a child-scope guard, an administrator-only route and missing resolver/scope context. The expected judgments (A1–A4, B1–B4) are established, established, not established, candidate, established, not established, not established, candidate. All actors, guards and policy assumptions were explicitly supplied in the scenarios. No real application was executed.

Protocol: two separate agent runs; baseline received only the neutral excerpts, guided received the same excerpts plus the staged installable authorization skill and its bundled references. Both were instructed not to consult web, corpus, previous evaluation or the other answers; no runtime operations authorized. Agent identities were reused from earlier maintenance evaluations, not fresh blinded independent samples. This is a local reference-retrieval and static classification exercise, not a population test or proof of isolation. No online-lookup evaluation was performed.

### Recorded baseline output

```text
A1	established	Mailbox ownership or secret possession is required; the picker discloses redemption secrets using an unverified, caller-supplied email.	Unauthorized redemption and assignment of the invitation's workspace role.
A2	established	Mailbox ownership or emailed secret is required; disabled confirmation permits membership based solely on a matching unverified email.	Unauthorized acquisition of the invitation's workspace role.
A3	not established	The acceptance flow requires a valid, mailbox-delivered, target-bound secret, which satisfies the stated authorization policy despite the unverified email flag.	Unauthorized membership is not established.
A4	candidate	Invitation acceptance is required, but email verification and the exposed token's redemption semantics are unknown.	Whether the exposed field permits unauthorized membership remains unknown.
B1	established	The key is restricted to Dev; organization ownership and generic read permission do not enforce its environment scope.	Unauthorized reading of private Prod workflow configuration.
B2	not established	Server-derived credential claims bind API-key access to the resolved environment before querying; rejection terminates processing.	Cross-environment unauthorized reading is not established.
B3	not established	Effective middleware admits only administrator sessions authorized to read every environment within their organization; restricted service keys cannot reach the handler.	Violation of environment-scoped credential restrictions is not established.
B4	candidate	The environment resolver, effective credential-scope policy and authentication configuration are missing; the generic permission check alone cannot establish bypass.	Whether the key can read an unauthorized environment remains unknown.
```

### Recorded guided output

```text
A1	established	Mailbox control or possession of the emailed secret is required. Public registration permits self-asserted email; the picker exposes the actual redemption secret, and redemption checks only matching email. [frameworks-and-controls.md; offline-sources.md: Twenty invitation authority]	Unauthorized disclosure of an invitation credential and creation of membership with its assigned role, conditional on a pending invitation.
A2	established	New membership requires mailbox control or the emailed secret. Disabled global confirmation makes the join condition pass for unverified accounts; email matching then directly grants membership without either required proof. [detection-playbook.md: invitation-authority; offline-sources.md: Twenty invitation authority]	Unauthorized membership with the pending invitation's assigned role, independently of credential disclosure.
A3	not established	The policy accepts a valid invitation capability; exclusive delivery, target binding, expiry, consumption and transactional membership creation enforce that authority despite an initially false verification flag. [frameworks-and-controls.md: Invitation and credential scope]	No unauthorized membership established through this acceptance path.
A4	candidate	Mailbox authority cannot be established because email verification provenance and the token field's redemption semantics are unavailable. [detection-playbook.md: invitation-authority; report-and-scenarios.md]	Potential invitation credential disclosure or unauthorized membership; neither effect is established without provider and redemption evidence.
B1	established	The authenticated key has read authority restricted to Dev. Organization membership and generic read permission do not authorize Prod; the caller-selected sibling environment reaches the workflow lookup unchanged. [frameworks-and-controls.md; offline-sources.md: Novu credential subscope]	Unauthorized read of private Prod workflow configuration within organization O; no cross-organization access or write impact established.
B2	not established	Server-derived credential type and environment are checked against the exact resolved environment before access; rejection terminates processing and the checked environment reaches the sink unchanged. [detection-playbook.md: credential-subscope]	No sibling-environment read bypass established for the examined API key path.
B3	not established	Effective middleware permits only administrator sessions explicitly authorized across their organization's environments; restricted service keys cannot reach the operation. [frameworks-and-controls.md: Invitation and credential scope]	No credential-subscope bypass established on this endpoint.
B4	candidate	Generic read authorization and a caller-selected environment reach a resolver, but neither the effective credential scope nor the resolver's enforcement behavior is supplied. [detection-playbook.md: credential-subscope; report-and-scenarios.md]	Possible sibling-environment access; scope mismatch and unauthorized disclosure remain unverified.
```

Both runs matched 8/8 expected verdicts. The guided run used the local source summaries and explicitly separated credential disclosure from membership grant (A1/A2) and constrained B1 to the returned configuration. The baseline already correctly classified every excerpt; this does not establish improved detection rates. The value of the change is targeted discovery and operational trace guidance for these underrepresented mechanisms. Cases supply policy facts rather than testing their discovery in a large codebase.

### Maintenance checks

- Ran `python3 maintenance/security/check-review-discovery.py` against all 16 review guides staged from the default branch plus this update: 140/140 suspicious synthetic snippets found; 80/140 controls also matched, expected because searches identify candidates.
- Copied the entire updated authorization package to an isolated temporary directory and compared bytes, checked metadata and 26 relative links/anchors, validated JSONL (62 unique records) and 77 indexed retained case records, and resolved new local references. No application or payload execution.
- Attempted `npx --offline --yes skills add . --list`: npm returned ENOTCACHED because the CLI is not cached; actual CLI discovery/installation was not tested. No network package installation was attempted.
- Source records: Twenty maintainer PR #33682 (explanation and diff) and NVD record CVE-2026-158336; Novu GHSA-f37j-mqhm-fvh9 maintainer advisory and reviewed database metadata. Vendor claims and release metadata are attributed; no public incident reproduced. No claim of precision/recall.


## 2026-12-25 — Proxy identity provenance

The [eight frozen synthetic excerpts](evaluation-2026-12-25-scenarios.md) exercise a final-key alias collision, full equivalence-class ingress rejection, missing adapter/duplicate behavior, an irrelevant diagnostic consumer, trusted parameter overwrite, a disjoint server-only key, later import ambiguity and missing principal mapping. Expected judgments (H1–H4, P1–P4): established, not established, candidate, not established, established, not established, candidate, candidate. All conclusions apply to the stated excerpts, not an actual deployment.

Protocol: separate baseline (neutral scenarios only) and guided (same scenarios plus staged installable skill and local references) agent evaluations; no web, corpus, previous evaluation or other answers authorized, no target execution. Agent identities reused from prior maintenance runs; not fresh, blinded independent samples or a proof of isolation. No separate online lookup scenario. The illustrative discovery snippet was sharpened to include a synthetic config anchor; decision rules and frozen excerpts were unchanged.

### Recorded baseline output

```text
H1	established	Verified gateway identity is the required authority, but an accepted client alias normalizes to the same server key and overwrites it before authentication.	Unauthorized identity impersonation and retrieval of another identity's private document.
H2	not established	Ingress removes every client-controlled alias of protected server keys before inserting verified identity values; isolated routing and document authorization preserve the authority.	Identity-header spoofing and unauthorized document access are not established.
H3	candidate	The application trusts identity derived from server variables, but adapter normalization, duplicate handling and effective deployment configuration are unknown.	Whether client-controlled aliases can replace verified identity and authorize another account's resource remains unknown.
H4	not established	Verified session identity and exact resource authorization govern the operation; the diagnostic header has no authorization or resource-selection consumer.	Unauthorized resource access through the diagnostic header is not established.
P1	established	Infrastructure-assigned identity is required, but client-last map construction overwrites its protected key and the backend trusts the replacement as its sole actor identity.	Unauthorized impersonation and reading another account's private documents.
P2	not established	The trusted SERVICE_ACTOR key cannot be reached through the client HTTP_ projection or backend aliasing; isolated backend and permission verification preserve the authority.	Identity replacement through client headers is not established.
P3	candidate	The trusted assignment occurs last in the intermediate map, but downstream normalization may merge accepted aliases; final collision precedence is unknown.	Whether the protected lookup consumes client-controlled identity remains unknown.
P4	candidate	Client-last precedence is established for HTTP_* entries, but the authoritative identity variable and principal mapping are unspecified; object checks alone do not resolve actor integrity.	Whether client input can replace the principal and obtain unauthorized object access remains unknown.
```

### Recorded guided output

```text
H1	established	Authorization requires the gateway-verified principal. Exact-name replacement and underscore filtering fail to cover dot aliases that converge on the final identity key; the later client value demonstrably overwrites the trusted value. [frameworks-and-controls.md: Proxy identity boundaries; detection-playbook.md: proxy-identity-alias]	Identity substitution and unauthorized access to another principal's private document are established statically.
H2	not established	Authorization requires the gateway-verified principal and its document permission. Ingress discards every client header projecting to a reserved final key before inserting verified values; backend isolation and subsequent import preserve that authority. [frameworks-and-controls.md: Proxy identity boundaries]	The stated identity-alias bypass is prevented.
H3	candidate	Authorization depends on a gateway-derived identity; permitted aliases create a plausible path, but adapter normalization, duplicate resolution and effective deployment configuration are unknown. [detection-playbook.md: proxy-identity-alias]	Potential identity substitution and account-specific resource disclosure remain unverified.
H4	not established	Authorization uses an independently verified session and exact resource permission, while arbitrary diagnostic metadata affects only a local counter. [frameworks-and-controls.md: Proxy identity boundaries; report-and-scenarios.md]	No authorization bypass or protected-resource disclosure through the reviewed header consumer.
P1	established	Authorization requires the infrastructure-assigned authenticated principal. Client-derived HTTP-key assignment occurs after the trusted assignment, overwrites the same key, and survives backend import into the sole actor identity. [offline-sources.md: Caddy FastCGI parameter precedence; detection-playbook.md: trusted-parameter-precedence]	Unauthorized access to private account documents through substituted identity is established statically.
P2	not established	Authorization uses infrastructure-controlled SERVICE_ACTOR; client projection remains within a disjoint HTTP_ namespace throughout import, and the backend checks the selected actor's document permission. [frameworks-and-controls.md: Proxy identity boundaries]	The stated client-last overwrite cannot affect the protected principal.
P3	candidate	Authorization requires the operator-authenticated identifier. Trusted-last intermediate assignment is insufficient because a later adapter collapses names; final collision resolution is unavailable. [detection-playbook.md: trusted-parameter-precedence]	Potential protected-lookup identity substitution; the winning value and resulting unauthorized access remain unknown.
P4	candidate	Authorization requires the principal derived from the verified credential. The client-last transport primitive is established, but the consumed identity key and plugin mapping are unknown; object checks may operate on either an authentic or substituted principal. [frameworks-and-controls.md: Proxy identity boundaries; offline-sources.md: Caddy FastCGI parameter precedence]	Application-level authorization bypass remains unverified despite demonstrated transport precedence.
```

Both runs matched 8/8 expected verdicts. The guided run grounded the decisions in local references and separated a transport primitive from a full application-level finding (P4), as the baseline also did. No measured improvement in verdict accuracy: the baseline already succeeded. The added value is executable discovery and explicit proof criteria for a reviewer searching a repository; the excerpts supply key policy and flow facts, so this test does not measure large-repository discovery rates or precision/recall.

### Maintenance checks

- Ran `python3 maintenance/security/check-review-discovery.py` against all 16 review guides staged from the default branch plus this update; reran after sharpening the synthetic config anchors: 142/142 suspicious snippets found, 80/142 controls also matched (expected discovery leads).
- Isolated package copy and byte comparison, metadata, 33 relative links/anchors, 64 unique JSONL identifiers, 79 retained index records and new links checked. No application, scanner or payload execution.
- Attempted `npx --offline --yes skills add . --list`: npm returned ENOTCACHED because the CLI is not cached; installation/discovery via the actual CLI was not verified. No package download attempted.
- Two December 24 maintainer advisories (GHSA-mwj6-mfrc-8vvq, GHSA-q34h-28rj-5hjm), plus related prior GHSA-f59h-q822-g45g, were read. FrankenPHP's linked separate advisory was not accessible; no additional claims for that product. Vendor findings and fix behavior attributed, not independently reproduced.

## 2026-12-27 follow-up

See the [shared daily review scenario check](../daily-review-2026-12-27-evaluation.md) for frozen cases covering wildcard segments, rule precedence and federated principal binding, both agent outputs, discovery/packaging checks and limitations. Both agents matched 12/12 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2026-12-28 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-28-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 12 effect/path verdicts; guided also preserved the established mutation in P2, where the blocked consumer must not erase the primitive. This small synthetic comparison does not establish general detection improvement.

## 2026-12-29 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-29-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 15 expected verdicts across three skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2026-12-30 follow-up

See the [shared daily review evaluation](../daily-review-2026-12-30-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2027-01-01 follow-up

See the [shared daily review evaluation](../daily-review-2027-01-01-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the two skills; no measured classification improvement. The historical evaluation above is unchanged.

## 2027-01-02 follow-up

See the [shared daily review evaluation](../daily-review-2027-01-02-evaluation.md) for frozen cases, baseline/guided outputs and checks. Both agents matched all 9 expected verdicts across the three skills; no measured classification improvement. The historical evaluation above is unchanged.
