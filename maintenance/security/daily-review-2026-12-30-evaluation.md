# Daily static review evaluation — 2026-12-30

## Scope and evidence

The [nine frozen synthetic excerpts](daily-review-2026-12-30-scenarios.md) cover three distinct mechanisms: credential-origin authorization after conversion (2FAuth CVE-2026-161360, new CVE publication of a November 23 notice), per-caller tool capability during child delegation (Langroid CVE-2026-161362, new CVE publication of a November 28 notice), and exact structural signature binding after decryption (Net::SAML2 CVE-2026-160917, CPAN Security Group December 28 announcement). Two existing skills were extended; no change to the review scope or packaging layout. Source versions and preconditions are in the package-local notes and corpus. Exact patches were not independently reviewed; the Net::SAML2 changelog was unavailable. No issue was reproduced.

Compared existing authorization policies, credential scopes, delegated API resource binding and retained handles, and cryptographic representation/authenticated-context rules on `main` at `e54ae830d7e882e289f428630770673736f03191`. The specific origin loss across credential issuance, user-origin child handler grant and actual XML signature reference/coverage after decryption were not covered by dedicated recipes. Excluded repeated XSS transformation and SSRF redirect patterns and related hierarchy/HTTP2 resource cases rather than adding every news item. No open PR was found at initial review.

## Scenario protocol

Frozen before writing the new guidance. Baseline received only the nine excerpts and a generic static review request; guided received the same excerpts plus both staged skill packages with their local references. Two separate agent contexts were reused from previous evaluations, not fresh or blinded independent samples. Both were explicitly instructed not to consult network, corpus, other answers or prior evaluation; no network lookup was requested or reported for the exercise, but network isolation was not technically enforced. No optional-online-source evaluation or execution of reviewed code. Labels concern only the specified path. Positive cases include all required evidence; incomplete cases deliberately omit material facts.

| Case | Expected | Baseline | Guided |
| --- | --- | --- | --- |
| A1 | established | established | established |
| A2 | not established | not established | not established |
| A3 | candidate | candidate | candidate |
| B1 | established | established | established |
| B2 | not established | not established | not established |
| B3 | candidate | candidate | candidate |
| C1 | established | established | established |
| C2 | not established | not established | not established |
| C3 | candidate | candidate | candidate |

**9/9 exact rubric agreement for both agents.** The guided result explicitly separates unauthorized export execution from unproved delivery in B1 and excludes primitive break/key compromise in C1 (baseline also excludes a primitive break). No measured classification improvement. The added mechanism-specific searches and trace criteria improve the available guidance, not demonstrated general recall, precision or severity calibration. No independent holdout or application-level test.

### Baseline response

```text
A1	established	Disallowed PAT authenticates the exchange, which issues a WebSession credential accepted by the private endpoint; the credential-kind transition bypasses the policy and permits access to the token subject's private data.	Enforce credential policy and independent first-party session proof at exchange.
A2	not established	An independently authenticated matching first-party session and credential-policy check are mandatory; possession of the disallowed PAT cannot satisfy these conditions.	Retain session proof and policy enforcement.
A3	candidate	The framework exchange may create another credential kind, but its version, effective middleware, accepted inputs and issued credentials are unknown; bypass is unestablished.	Inspect effective exchange registration and authentication guards.
B1	established	Delegation rebuilds the child's tool permissions from user-selected registered tools without preserving the parent's restriction; final dispatch invokes the forbidden export handler under service authority.	Intersect trusted actor grants and parent policy, then enforce them again at dispatch.
B2	not established	The trusted user grant excludes export, child registration intersects all applicable permissions, and nested dispatch independently enforces the effective actor's grant.	Retain authorization at every delegation and dispatch boundary.
B3	candidate	User-selected tools reach child configuration, but origin policy, registry resolution, handler dispatch and authorization are unknown; forbidden export invocation is unestablished.	Trace accepted task requests through effective child grants and final handler checks.
C1	established	A valid signature over a child can satisfy verification while the unsigned parent supplies the consumed subject; login therefore accepts an identity not authenticated by that signature.	This is a structural signature-binding failure, not a cryptographic primitive break; verify and consume the exact expected authenticated assertion.
C2	not established	Verification authenticates the exact schema-allowed assertion consumed by login and rejects ambiguous identifiers, unexpected structure and invalid signatures.	Retain node identity checks and consume only verified content.
C3	candidate	A separately selected assertion supplies login identity, but signature coverage, reference resolution, XML structure and encryption handling are unknown; subject substitution is unestablished.	Inspect the verification contract and require the consumed assertion to be the exact authenticated node.
```

### Guided response

```text
A1	established	Previously issued valid but disallowed PAT reaches the exchange, which issues a WebSession cookie accepted by the private endpoint; its kind-based middleware no longer enforces the original restriction. Unauthorized private-data access is established statically.	Enforce current credential policy at exchange and consumption; require independently eligible first-party authentication before session issuance.
A2	not established	Independent first-party session authentication, subject matching and credential-policy enforcement prevent the PAT alone from obtaining an eligible session.	Retain those requirements across issuance and consuming routes.
A3	candidate	The framework registers an exchange surface, but its version, effective middleware, accepted credential kinds and issued session semantics are unknown. PAT-to-session bypass remains unverified.	Inspect the resolved framework routes, exchange implementation and resulting credential provenance.
B1	established	The user-controlled tool selection is re-enabled in the child despite the parent's restrictions; dispatch reaches the protected export handler under service authority without independent authorization. Unauthorized export execution is established, but delivery of the records to any particular recipient is not specified.	Intersect requested tools with trusted actor grants and inherited policy; enforce authorization at actual handler invocation.
B2	not established	The trusted user grant excludes export, child registration intersects effective permissions, and direct and nested dispatch enforce the verified origin and grant. Service-only workflow authority is separate.	Preserve origin validation and effective per-handler authorization throughout delegation.
B3	candidate	User-influenced tool selection suggests a plausible escalation, but route reachability, authenticated origin, registry resolution, actual dispatch and handler permission checks are unavailable. Unauthorized export remains unverified.	Trace accepted request origins through child registration and handler authorization.
C1	established	Signature-binding defect: reference existence and successful verification of an unrelated nested signed node do not authenticate the selected parent assertion. The reachable decrypted XML path accepts an unsigned parent subject and uses it for login; relying-party identity substitution is established statically, not signature forgery or key compromise.	Verify the exact expected structural node and reference after decryption; reject ambiguous structure and consume only authenticated subject data.
C2	not established	The verifier authenticates and returns the precise schema-allowed assertion consumed by login; node identity, unique IDs, signature validity and structural checks enforce the required binding.	Preserve exact authenticated-node consumption in all encrypted and plaintext paths.
C3	candidate	The Boolean verification result is not linked by available evidence to the selected assertion's subject; reference resolution, XML structure, encryption behavior and actual coverage are unknown. Neither an authenticity defect nor login bypass is established.	Inspect the verifier's precise coverage contract and selection/decryption paths; consume the verified node rather than an independently selected assertion.
```

## Structural check results and limitations

- `python3 maintenance/security/check-review-discovery.py` on all 16 current review guides: 158/158 suspicious excerpts located; 93/158 contrasts also matched as expected. Each of the three new recipes matched its suspicious and control excerpts. These commands locate candidates, not vulnerabilities.
- JSON/JSONL parsed; 72 unique authorization source records with 87 retained index entries (including 15 initial discovery entries); 49 unique crypto records and 49 index entries (19 signatures, 7 encryption, 8 entropy, 9 passwords, 6 side-channel records). Source classes: 28 reviewed, 12 maintainer/security-group notices, 8 vendor notices, 1 firsthand report.
- Both staged packages' frontmatter, relative file targets, anchors and self-contained reference links checked. Added local links validated.
- `npm_config_offline=true npx --yes skills add . --list` failed with ENOTCACHED (CLI unavailable in local cache); actual CLI listing and installation not verified. No package download attempted. Static direct-package checks only.
- Public advisory descriptions and CVE/CNA records consulted, attributed and paraphrased; no private data submitted, no requests sent to vulnerable systems, no signature generation, no handler invocation and no payload/scanner execution.
