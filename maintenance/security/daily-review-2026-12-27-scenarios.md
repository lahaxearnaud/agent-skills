# Static evaluation scenarios — permission resolution and verifier cost

Synthetic independent cases, frozen before evaluation. Review only the stated excerpts and contracts; no runtime, network, payload or benchmark. For each, report established static flow, incomplete candidate, or not established for the path, with evidence, missing conditions, and supported impact. A control does not prove general safety. The stated policy is authoritative in each scenario.

## P1

A role permits descendants of the resource namespace `records.monthly`, but not sibling namespaces. The resolver removes the wildcard and separator then uses a raw string-prefix predicate. The logged-in actor can call a real read operation in a sibling namespace whose first segment shares those letters. The returned rule is the only access guard.

## P2

The same namespace contract applies. The implementation uses parsed canonical resource segments and accepts descendants only when every required segment matches exactly; the sibling is rejected and no other granting rule exists.

## P3

A single role contains a broad allow and a narrower deny covering a protected operation. The policy contract says the most specific matching rule wins. The checked-out resolver returns on the first match; the collection is loaded with insertion order and the actual role stores the broad allow first. The operation relies on this decision.

## P4

The documented contract of a firewall explicitly uses first-match rules in configured order. Effective configuration gives a narrow deny first and the matching broad allow second; the protected route matches the deny. Other routes are outside the case.

## P5

A policy engine chooses the first matching rule from a database collection. The broad and specific rules are known, but their effects, intended precedence, effective ordering and downstream authorization consumer are not available.

## I1

An OAuth token-exchange route accepts correctly verified assertions from a configured external identity provider. A source user can set their display username independently of local accounts. The mapper looks up an existing local principal solely by that name, updates its account type, then issues a token granting the selected account's private resource permissions. No linking proof or separate namespace exists.

## I2

Assertions are verified against the configured issuer and purpose. The account mapper resolves a stable subject using the pair of the verified source identity and subject. A uniqueness constraint prevents duplicate mappings, and linking to an existing account requires its independent verified consent; usernames are only display fields. The requested operation checks the resolved account.

## I3

A federated assertion is signature-verified. A username-based account lookup appears in a helper; the effective source mapping, account namespace, whether the source user can set the name, and its use by token issuance are unavailable.

## K1

An authenticated user can upload a small encrypted backup. Its metadata stores a password verifier with parameters describing a memory-hard derivation. Import parses memory, iteration and parallelism values from the uploaded verifier, passes them unchecked to a KDF that allocates memory based on the parameters, and compares the derived value afterward. The import password may be incorrect. The worker serves other users.

## K2

Import accepts the same file format, but it bounds metadata length before parsing, accepts only vetted derivation profiles, rejects all other values before invoking the KDF, and caps import verification count and concurrent work with a shared worker budget. No alternative verifier is reachable.

## K3

All KDF parameters are bounded individually before use. A backup may contain an unbounded list of recovery verifiers; an authenticated user can cause the shared worker to derive a value for every list entry before returning failure, with no total count/work limit. Body size does not materially constrain the list under the stated contract.

## K4

An import wrapper calls a library password verifier with bytes supplied by the uploaded file. The actual verifier version, parser, internally enforced cost bounds and worker isolation are unavailable. The body size is bounded.
