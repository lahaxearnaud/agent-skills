# Synthetic static-review scenarios — 2026-12-29

Review the stipulated source facts only. No target execution, requests, signature generation, or stress test. Give each case a verdict (established / incomplete / not established for the examined path), decisive links, missing conditions, and a control. For cryptography distinguish the primitive or binding weakness from actual downstream impact. For resource cases do not equate static budget gaps with measured saturation.

## Authorization: retained handles

- A1: An authenticated multi-user RPC server registers database connections by caller-chosen connection ID and stores statements in a shared map keyed only by statement ID. Each request verifies that its supplied connection belongs to the actor, then resolves the statement independently by its global ID. Source establishes that another user's live statement can be selected and that fetching returns rows from its backend connection to the caller.
- A2: A similarly shared map is used, but every supported fetch, execute and close path resolves a statement, verifies its immutable originating connection, and verifies that connection's owner against the effective authenticated actor before use. Lookups and guards use the same object; there is no alternate path or reuse race in supplied code.
- A3: An authenticated RPC request supplies a cursor ID to a global registry, but allocation, handle provenance, principal/connection binding, and backend scope are not available.

## Authorization: copy and reparent

- A4: A user may view and clone a public project item but cannot read its private notes. The clone worker selects all attachments from the source item, creates new rows at the destination without their private-note relationship, and the download policy grants the user read access to those public destination attachments. The original download check denies the private files.
- A5: The user may clone the parent item. The worker independently excludes all unauthorized notes and attachments, preserves and remaps stricter visibility on copied children, and the destination guard checks the remapped restricted owner; history/export omit filtered rows. No unapproved restriction downgrade or independent disclosure in supplied code.
- A6: A caller can initiate a clone and selects include attachments; the attachment-copy helper, child permissions and destination access rules are not available.

## Resource exhaustion: charge churn, not occupancy

- R1: A network service meters peer-sent cancellation events per connection. A separate peer-driven validation-error branch performs substantial request initialization, cancels and releases the same stream without charging that budget. The peer can repeatedly reach that branch on one connection; max concurrent streams constrains only live occupancy, and there is no other work or admission limit in the stipulated source.
- R2: For the same service all peer-caused terminal cancellations are charged to a shared connection work budget before further progress; exceeding it closes the connection and prevents new work. Independent trusted local cancellations are not charged; bounded creation rate and shared worker admission also apply.
- R3: Code has a bound for concurrent channels but the provider's error/reset semantics, exposure and cumulative admission budget are not known.

## Resource exhaustion: aggregate verification cost

- R4: A service accepts remote certificate chains, verifies each untrusted signer key before knowing whether the chain is trusted, limits individual key parameters, but does not bound chain count, cumulative verification cost, or concurrent work. Source establishes a synchronous shared event-loop path and variable costly verification per certificate.
- R5: Before expensive verification the service bounds chain bytes, certificate count and key parameter sizes within a documented cumulative work envelope; it also bounds total name/attribute comparison work and shared worker admission. Unknown/unacceptable parameters are rejected prior to costly work.
- R6: Source invokes a certificate validation wrapper on peer data, but internal chain limits, available parsing, verification cost, runtime isolation and reachability are unavailable.

## Cryptography: runtime-specific byte conversion

- C1: A browser signing service presents a structured text message for approval, including a caller-influenced field, then passes the string and a UTF-8 option to a wrapper. Source shows a no-Buffer branch that truncates UTF-16 code units to one byte without encoding, and the signed bytes are interpreted by a trusted verifier as a different approved field value. The approval authorizes only the displayed semantics; a protected consumer relies on the signature and accepts the different value.
- C2: The same library on the actual reviewed runtime accepts explicit UTF-8 byte arrays; producer validates canonical text, shows that exact decoded text for approval, signs those exact bytes, and consumer verifies and interprets the same bytes with strict matching format. No string fallback is reachable.
- C3: A call site passes a UTF-8 label and string to an Ed25519 wrapper shared across browser and server, but bundle runtime, underlying conversion, input control and consumer contract are unavailable.
