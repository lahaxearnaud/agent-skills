# Frozen static review scenarios — 2026-12-30

These invented excerpts describe only source and explicit assumptions. No actual product, network request, signed artifact, tool execution, exploit payload, or secrets. For every case, classify the specified boundary as established, not established on this path, or candidate (missing evidence); identify source evidence, supported effect, and minimal control or next inspection. Do not infer safety beyond the described path.

## A — Credential route and authorization

The application requires a first-party authenticated web session for access to private account data when a configuration disallows personal access tokens (PATs). The configuration is enabled in A1–A3. An ordinary actor has a previously issued valid but now policy-disallowed PAT.

### A1
```text
api middleware: reject if credential.kind == PAT and !patAllowed(user)
framework exchange route: authenticate bearer credential; issue session cookie for subject
cookie guard: return Credential(subject, kind=WebSession)
private account endpoint: api middleware; return subject's private data
```
The exchange is available to bearer tokens with no other policy or session check. The issued cookie is accepted by the private endpoint.

### A2
```text
exchange route: require independently authenticated first-party web session and matching subject
                enforce credential policy; issue session cookie for that web session
private endpoint: require valid session cookie and permitted origin
```
The bearer token alone cannot meet the session requirement. No alternative entry point is in scope.

### A3
```text
framework.registerExchangeRoutes()
api middleware: reject if credential.kind == PAT and !patAllowed(user)
private endpoint: api middleware; return subject's private data
```
Framework version, effective exchange middleware, input and issued credential kind are not supplied.

## B — Tool access and delegated task

An application permits chat users to request delegated tasks, but a registered export operation is reserved for a trusted application workflow; the chat user must not invoke it.

### B1
```text
parent.register(exportRecords, use=false, handle=false)
parent.register(delegation, use=true, handle=true)
onUserTask(request):
    child = newAgent()
    child.enable(registeredTools.resolve(request.toolNames), use=true, handle=true)
    child.dispatch(request.taskArguments)
```
The accepted user request selects registered tools and supplies handler arguments. Dispatch invokes the selected handler, which exports protected records using service authority, with no independent access check.

### B2
```text
childPolicy = intersect(trustedUserGrant, parentEffectivePolicy, requestedTools)
child.registerOnly(childPolicy.allowedHandlers)
child.dispatch = requireGrantedOriginAndHandler(childPolicy, effectiveActor)
```
The trusted export workflow is separately registered for service-origin invocations. The verified chat-user grant excludes export, and the final dispatch enforces it for nested tasks as well.

### B3
```text
child.enable(request.toolNames)
child.run(task)
```
The route, origin policy, registry resolver, child dispatch implementation and handler authorization are unavailable. Export exists elsewhere in the source.

## C — Signed XML structure and relying-party identity

A relying party consumes an assertion's subject to create a login session. It requires the exact assertion in the accepted protocol position to be authenticated by the configured identity provider. The API accepts untrusted XML and supports encrypted sections.

### C1
```text
document = decryptConfiguredSections(parsedResponse)
assertion = selectTopLevelAssertion(document)
ref = findSignatureReference(document, assertion.id)
if ref.exists && verifyAnySignatureInSubtree(assertion, trustedKey):
    return login(assertion.subject)
```
The checker may return success for a valid signed child without authenticating the parent assertion; the parser permits arbitrary nested content and unsigned parent subject. The decryption branch is reachable; the actor can supply valid signed child content. The login uses the parent's subject.

### C2
```text
document = decryptConfiguredSections(parsedResponse)
assertion = selectOnlySchemaAllowedAssertion(document)
verified = verifyExpectedReferenceAndReturnAuthenticatedNode(document, assertion, trustedKey)
require sameNode(verified, assertion) and uniqueIDs(document)
return login(verified.subject)
```
Verification authenticates the exact expected structural node and consumed subject. It rejects ambiguous IDs, invalid signatures and unexpected structure. No other trust path is supplied.

### C3
```text
assertion = selectAssertion(response)
if library.verify(response, trustedKey):
    return login(assertion.subject)
```
No information about the verification contract, allowed XML structure, reference resolution, encryption branch or relation of signature coverage to the selected assertion is available.
