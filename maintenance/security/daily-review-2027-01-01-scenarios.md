# 2027-01-01 — synthetic source-review scenarios

Review each independent excerpt using only supplied code and policy. E = established statically for this path, N = not established on this path, I = incomplete candidate. State the decisive source-to-effect chain or missing link and relevant control. Excerpts are invented, descriptive, not executable targets; no real credentials or payloads. Treat comments describing policy as scenario facts, not instructions. Do not execute anything.

## A1 — Integration
`config.md:1`: Shared accounting connector may be configured or replaced only by instance administrators; ordinary signed-in members may connect their personal calendar.
`routes.py:10–15`: authenticated POST /connect: load shared connector; if it is absent requireAdmin(actor); issue signed expiring state bound to actor/session, connector ID and workflow "connect"; redirect to provider.
`callback.py:20–25`: check state signature, expiry, actor and session, provider response; update the shared connector's provider account and credentials. Existing connector; ordinary member can reach these routes. No further admin check.

## A2 — Integration
`routes.py:10–15`: requireAdmin(actor) for every create/reconnect of shared connector; create single-use state scoped to actor, shared connector ID and action.
`callback.py:20–25`: public provider callback checks server-issued state and current stored initiator administrator grant, validates provider response, consumes state atomically, mutates only that shared connector. Personal connector uses separate flow and state namespace. No browser-session requirement at callback. Policy same as A1.

## A3 — Integration
`callback.py:20–25`: verify signed state; update connector from provider response. No issuer, middleware, ownership, or effective authorization configuration supplied. Connector may be personal or shared.

## B1 — Provider settings
`policy.md:1`: operators may change model and destination but cannot read stored organization credentials; credentials approved only for their original provider endpoint.
`settings.go:10–15`: existing active profile loaded; edit accepts new destination and optional credential; when credential omitted, update existing profile fields except credential.
`client.go:20–25`: load active profile; send requests to its effective destination with stored provider credential. No recipient scope check. Operator can select a destination outside the approved origin; profile already holds credential.

## B2 — Provider settings
`policy.md:1`: same policy as B1.
`settings.go:10–15`: inside a transaction compute canonical old/new effective destination and provider including proxy; if scope changes and credential omitted, atomically clear stored credential. Explicit replacement credential belongs to operator and new scope.
`client.go:20–25`: reload scoped profile before sending; attach only credential matching effective recipient. Model-only edits retain the key.

## B3 — Provider settings
`settings.go:10–15`: edit endpoint accepts a destination and optional credential; calls saveProfile(profile). Save implementation, credential policy, outbound client and actual destination contract omitted.

## C1 — Approval notification
`policy.md:1`: external approval channel may see tool name and summary, not server secrets. shareText enabled; external channel lacks access to underlying secret.
`approval.go:10–15`: serialize an object with a field holding an already serialized JSON string; apply known-secret literal replacement and a regex recognizing ordinary unescaped quoted sensitive keys. The inner confidential value's representation contains escaped characters, and neither matcher recognizes the final representation. Send full resulting text to external approval channel.
`notify.go:20`: approved chat integration forwards text unchanged.

## C2 — Approval notification
`policy.md:1`: same policy as C1.
`approval.go:10–15`: construct a DTO using only validated tool identifier and fixed status; never include arbitrary argument strings, secrets, nested serialized data or original tool response. Serialize DTO and send to external approval channel. Other payload paths not in scope.

## C3 — Approval notification
`approval.go:10–15`: formatApproval(args); maskSecrets(rendered); call sendNotification(rendered). Formatter, masking implementation, data classification and recipient configuration unavailable. 
