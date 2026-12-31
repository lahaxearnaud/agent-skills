# Frozen static review scenarios — 2026-12-31

These invented excerpts describe only source and explicit assumptions. No actual product, network request, certificate, credential, exploit payload, or stress test. For each case classify the specified boundary as established, not established on this path, or candidate (missing evidence); identify static evidence, supported effect, and minimal control or next inspection. Do not infer safety beyond the described path.

## A — Reusable transport policy

The API requires authenticated TLS for account-data requests. It also has an explicitly allowed diagnostic request to an isolated test service. The network between client and account service is potentially hostile. Examine only the account-data path.

### A1
```text
shared = newAgent(defaultTrust)
function request(destination, opts):
    if opts.hasVerificationOption: shared.options.verifyPeer = opts.verifyPeer
    return connect(destination, shared)
diagnostics: request(testService, {verifyPeer: false})
account: request(accountService, {})
```
The same agent survives both calls; the second call takes its effective verification policy from the agent. Account data is sent once a connection succeeds; it has no independent end-to-end authentication.

### A2
```text
diagnostic = newIsolatedAgent(verifyPeer=false)
account = newAgent(verifyPeer=true, verifyExpectedHostname=true)
send(diagnostic, testService)
send(account, accountService)
```
No connection or session cache is shared, no mutable defaults are aliased, and the account client fails closed on certificate or hostname errors.

### A3
```text
client.request(testService, {insecure: true})
client.request(accountService, {insecure: false})
```
Client version, effective option merging, shared agent and connection setup are unavailable; neither runtime trust policy nor reachable authentication bypass is established by the excerpt alone.

## B — Upgrade from unauthenticated to authenticated transport

Client reads records first over plaintext, upgrades the same connection to authenticated TLS and then treats the next protocol record as authenticated server data. An on-path actor can modify the unauthenticated phase.

### B1
```text
reader = bufferedReader(plainTransport)
readUpgradeResponse(reader) // leaves any unread bytes buffered
await writer.start_tls(trustedContext)
reader.setTransport(writer.transport) // buffer retained
applyAuthenticatedRecord(await reader.readRecord())
```
The handshake authenticates the intended peer but never authenticates existing reader bytes; the consumer accepts them without another message-integrity check.

### B2
```text
readUpgradeResponse(reader)
if reader.hasPendingUntrustedData(): closeAndReject()
await upgradeWithBoundaryGuard(reader, writer, trustedContext)
applyAuthenticatedRecord(await reader.readRecord())
```
The guard also rejects plaintext delivered concurrently with transition until the TLS transport is installed. Post-upgrade reader data comes only from the verified TLS stream, and handshake failure closes the connection.

### B3
```text
await client.start_tls()
applyAuthenticatedRecord(await client.readRecord())
```
The implementation/version of the upgrade, read-ahead buffers and the post-handshake consumer's independent validation are unavailable.

## C — Numeric paths and pre-validation expansion

An authenticated tenant can supply small configuration dictionaries to a shared single-threaded application. A segment parser converts bracketed decimal indices into integers. Examine the server work during reconstruction, not prototype pollution.

### C1
```text
for path, value in payload.entries():
    parts = parsePath(path)
    setNestedProperty(tree, parts, value)
validateBlueprint(tree)
function setIndex(array, index, value):
    while array.length <= index: array.push(null)
    array[index] = value
```
Only encoded body length and number of fields are capped; no effective numeric index or cumulative work limit exists. An authenticated sender can choose indices; filling takes place synchronously on a shared event loop.

### C2
```text
parts = validateAndBoundEverySegment(path, schema, sharedBudget)
if !parts.ok: reject()
setNestedPropertyBounded(tree, parts, value, sharedBudget)
```
The checked integer limits, depth and aggregate allocation/work budget are enforced before and during any padding, for every entry; errors terminate the operation. Ordinary supported work fits capacity.

### C3
```text
tree = reconstructFromDotNotation(payload)
return validateBlueprint(tree)
```
The reconstruction helper and numeric segment grammar are unavailable. It is not known whether it uses a sparse mapping, dense padding or a pre-materialization cap.
