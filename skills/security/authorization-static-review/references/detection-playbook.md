# Detection playbook — authorization

Use this file as a read-only discovery and evidence guide, not a scanner or a vulnerability verdict. The examples below are **synthetic, deliberately incomplete code fragments**; comments describe required controls, not drop-in fixes. They assume attacker influence only where stated. Compare exact framework versions, effective configuration and runtime/consumer. Existing family references are the technical basis; no new public case verification is implied.

## Pass 1 — fast inventory

1. Map target stacks, entry points, executable contexts, trust boundaries, dependency versions, relevant manifests/config and library consumer contracts. Begin with the changed code for a diff review, but follow affected callers/consumers beyond the diff.
2. Run only the focused family searches below for relevant surfaces, then expand with project-specific wrapper names, call sites and symbol/import searches. Search from both input sources and dangerous operations. Prefer a filename-only first pass for sensitive code. The commands below use Rust-regex-compatible `rg` syntax; paths and exclusions are examples.
3. Group hits by root cause/flow, rank externally controlled input plus reachable high-privilege/data-sensitive effects or missing controls ahead of isolated keyword hits; retain unresolved plausible paths. Record searched families and paths. No fixed hit count or time cap establishes safety.

Example read-only preflight (do not read actual secret values):

```bash
rg --files --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**'
```

Searches use `-l` (filenames only); narrow to relevant files, then use `rg -n -o -i 'TERM' path/to/file` to print matched tokens and line numbers. Avoid dumping secrets or sensitive lines; inspect only necessary context locally and redact findings. With no `rg`, use an IDE index or `grep -Eilr` with equivalent scope/exclusions; regex dialect may differ. `rg` respects ignore rules; explicitly include relevant ignored dependency, generated, native, build and deployment evidence when material and allowed, without broad `--no-ignore` scans of secret files. Do not execute audited code.

## Pass 2 — establish or reject hypotheses

For every relevant candidate, collect file:line evidence for actor/input or violated requirement → source/producer → transformations and wrappers → actual operation/consumer → effective guard and ordering → supported effect/impact. Trace both directions; use field aliases, interface implementations, dependency injection config, callback/event registrations, generated definitions and storage writers/readers. Check runtime/target-specific branches, alternatives, fallback/catch, authorization/config precedence, async ordering and concurrency when relevant. Compare a safe sibling route or implementation, then look for variants with the same helper or policy but missing controls. For libraries, identify the API contract and concrete misuse or faulty primitive separately from unknown downstream exposure.

Establish whether the guard dominates **every** relevant sink, checks the same representation and authority that is consumed, fails closed, and remains effective after subsequent transformation. Keep the existing skill's verdict vocabulary: an established static finding needs all material links; an incomplete candidate identifies the exact missing source/version/configuration/consumer; a not-established path records the specific guard or absence of relevant flow. No live probes or exploit attempts. Inventory unexamined areas and skipped files; do not treat negative grep as negative security evidence.

## Mechanism recipes

Use one recipe as a seed, not as the only regex to run. On large repositories, replace the final `.` with a relevant controller/service/component/plugin/workflow directory first. Broad tokens (loops, assignments, equality, generic `request`, `await`, `run:`) are second-pass anchors: narrow to files already associated with the relevant feature or operation before using them. Prefer exact API names and configuration keys for initial discovery; do not dump every generic match into the agent context. The suspicious example needs the actor, consumer and preconditions in the trace; the control example is a counterexample only if its stated assumptions hold. See [case-to-search mapping](case-discovery-index.md) for historical analogues and case-specific pivots.

### route-policy

**Entry points and alternate methods**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'access_control|IsGranted|IsSignatureValid|failure_forward|_failure_path|SUB_REQUEST|isMainRequest|PATH_INFO|methods:|middleware|LiveAction' .
```

**Suspicious fragment (candidate):**
```text
#[Route('/admin/report', methods: ['GET'])]
// permission checked only in a main-request listener
```

**Contrast / control to verify:**
```text
// enforce report permission inside the action/service before reading
```

**Deep trace and decision:** Enumerate route aliases, HEAD/GET mapping, subrequests, forwards, LiveActions, RPC and worker entry points. Compare effective routing with first matching access rule, normalized path, method and listener order. A check on one controller does not dominate another entry; verify framework version.

See [technical detail](frameworks-and-controls.md).

### object

**Record ID substitution and related objects**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'find\(|findOneBy\(|findOrFail|findById|MapEntity|ParamConverter|routeModelBinding|documentId|orderId|cartId|revisionId|download' .
```

**Suspicious fragment (candidate):**
```text
$doc = $repo->find($request->get('id'));
return $this->json($doc);
```

**Contrast / control to verify:**
```text
$doc = $repo->find($id);
$this->denyAccessUnlessGranted('VIEW', $doc);
```

**Deep trace and decision:** Trace identifier to actual returned or mutated object; inspect voter implementation, missing-object behavior, parent/child consistency and public/share token scope. A UUID or authentication is not an ownership check. For downloads trace metadata and bytes to same document.

See [technical detail](sources-and-sinks.md).

### tenant

**Tenant scope, host and session**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'tenant(Id|_id)?|organization(Id|_id)?|company(Id|_id)?|workspace(Id|_id)?|getHost\(|X-Forwarded-Host|schema|setFilter|disableFilter|attachManyRelation' .
```

**Suspicious fragment (candidate):**
```text
$repo->findBy(['tenant' => $request->get('tenant')]);
```

**Contrast / control to verify:**
```text
$repo->findBy(['tenant' => $principal->tenantId()]);
```

**Deep trace and decision:** Verify trusted identity-to-tenant binding, membership, host/proxy policy and session consistency. Compare read/list/write queries, joins, related entities, cache scope and tenant switching; a tenant column is not sufficient if supplied by request. Check workers receiving a different tenant than the producer.

See [technical detail](frameworks-and-controls.md).

### action

**Function and privilege boundaries**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'isGranted|denyAccessUnlessGranted|authorize\(|hasRole|ROLE_ADMIN|permission|scope|impersonat|resetPassword|installPackage|publish|invite|mutation' .
```

**Suspicious fragment (candidate):**
```text
$adminService->publish($request->get('id')); // only authenticated
```

**Contrast / control to verify:**
```text
$this->denyAccessUnlessGranted('PUBLISH', $post);
$adminService->publish($post);
```

**Deep trace and decision:** Inventory sensitive functions by effect, not route prefix. Compare all wrappers and callable endpoints; a read permission does not imply publish/delete/reset or impersonate. Verify default and affirmative/deny decisions, administrator hierarchy and delegated service identity.

See [technical detail](frameworks-and-controls.md).

### property

**Writable/readable property authorization**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'deserialize\(|denormaliz|OBJECT_TO_POPULATE|allow_extra_attributes|Groups\(|fill\(|assign\(|Object\.assign|role|isAdmin|ownerId|status|serializer' .
```

**Suspicious fragment (candidate):**
```text
$serializer->deserialize($body, User::class, 'json', $ctx);
```

**Contrast / control to verify:**
```text
$dto = $serializer->deserialize($body, ProfileUpdate::class, 'json');
$user->changeDisplayName($dto->name);
```

**Deep trace and decision:** Trace mapping metadata, writable setters, nested relationships, computed getters, validation groups and serialization groups. Check action-specific field permission and mass assignment on PATCH/PUT, not only creation; a field in a response is not a finding unless recipient is unauthorized.

See [technical detail](report-and-scenarios.md).

### batch

**List, bulk, export and asynchronous effects**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'findAll\(|findBy\(|count\(|export|bulk|batch|dispatch\(|MessageHandler|LiveProp|LiveAction|reorder|deleteMany|updateMany|foreach\s*\(' .
```

**Suspicious fragment (candidate):**
```text
foreach ($ids as $id) { $repo->delete($repo->find($id)); }
```

**Contrast / control to verify:**
```text
// policy must cover each item before any effect (or transaction with defined partial semantics)
foreach ($ids as $id) { $auth->requireDelete($actor, $repo->find($id)); }
```

**Deep trace and decision:** Trace each ID and nested reference; compare list, count, export, reorder and mutations. For queued work identify producer actor, persisted IDs and worker policy/revalidation. Verify no partial effect before rejecting invalid members; inspect UI-only gates as discovery, not enforcement.

See [technical detail](report-and-scenarios.md).

### invitation-authority

**Invitation grant and credential disclosure through unverified identity**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'personalInviteToken|invite(_|-)?token|invitation(_|-)?token|pendingInvit|email(_|-)?verified|isEmailVerified|verifyEmail|email(_|-)?verification(_|-)?required|joinWorkspace|acceptInvit|availableWorkspaces' .
```

**Suspicious fragment (candidate):**
```text
if (!config.requireEmailVerification || account.emailVerified) {
    invitation = pendingInvitations.byEmail(account.email);
    return invitation.personalInviteToken; // account email may be self-asserted
}
// separately inspect password login -> joinWorkspace(invitation.role)
```

**Contrast / control to verify:**
```text
if (account.emailVerified) return authorizedInvitations(account);
invite = validateMailboxDeliveredInviteToken(suppliedToken, targetWorkspace);
require invite.recipient == canonical(account.email);
grantMembershipOnce(invite, account); // policy accepts possession of this token
```

**Deep trace and decision:** Establish invitation policy, actor's ability to assert an address, provenance of the current identity and verification flag for that exact address, and effective registration/login configuration. Trace two independent paths: pending-invitation lookup → response projection of a redeemable capability → redemption → role/membership; and email-match lookup → automatic grant on login without capability. Inspect sign-up/sign-in/current-user resolvers, workspace picker, password/SSO branches, invitation acceptance, token purpose/recipient/target/expiry/reuse, and membership persistence. A setting that permits ordinary unverified accounts does not authorize invitation grants. A mailbox-delivered, unexposed, valid target-bound capability may be sufficient if policy accepts it; an unverified flag alone is not a finding. Do not equate any opaque identifier with a redeemable token; if producer, verifier or grant is missing, mark that path candidate. Distinguish exposure of an actual protected credential from downstream membership impact.

See [technical detail](frameworks-and-controls.md#invitation-and-credential-scope) and [offline source notes](offline-sources.md#twenty-invitation-authority).

### credential-subscope

**Credential-specific scope inside a broader authorized organization**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'environment(_|-)?id|project(_|-)?id|api(_|-)?key|credential(_|-)?scope|auth(_|-)?scheme|findByIdAndOrganization|resolveEnvironmentId|assertEnvironmentScopedAccess|ALL_PERMISSIONS' .
```

**Suspicious fragment (candidate):**
```text
requirePermission(principal, "read");
env = environments.findByIdAndOrganization(request.environmentId, principal.organizationId);
return workflows.find(env.id, request.workflowId); // verified key may be scoped more narrowly
```

**Contrast / control to verify:**
```text
env = environments.findByIdAndOrganization(request.environmentId, principal.organizationId);
require env;
if (principal.scheme == API_KEY) require env.id == principal.environmentId;
else require userCanRead(principal, env);
return workflows.find(env.id, request.workflowId);
```

**Deep trace and decision:** Recover the effective credential contract from key issuance/authenticator, trusted claims and credential kind. Compare the selected child environment/project/resource-server against the authenticated key's allowed scope, not merely common organization membership or an action permission. Follow defaults and explicit overrides through resolvers, query paths, cache and response; compare already-guarded siblings and list/detail/diff/export/mutation paths. Verify that scope enforcement denies before the protected operation and that the checked child ID is the one consumed. A user session authorized across child scopes or a route rejecting narrower credentials is a control, not a bypass; do not assume all keys are environment-specific or infer cross-organization access, writes or secrets from an in-organization read. If resolver, credential binding or reachable credential kinds are unknown, retain a candidate and name the missing evidence.

See [technical detail](frameworks-and-controls.md#invitation-and-credential-scope) and [offline source notes](offline-sources.md#novu-credential-subscope).

### proxy-identity-alias

**Proxy-authenticated identity across header and server-variable namespaces**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'forward_auth|copy_headers|header_up|proxy_set_header|fastcgi_param|php_fastcgi|frankenphp|expected_(underscore|dot)_headers|HTTP_(REMOTE_USER|REMOTE_GROUPS|X_REMOTE_USER|X_AUTH_USER|X_FORWARDED_USER)|REMOTE_USER|remote_user|headerNameReplacer|php_register_variable' .
```

**Suspicious fragment (candidate):**
```text
// synthetic gateway configuration plus backend pseudocode
forward_auth identity-service { copy_headers Identity-Key }
php_fastcgi application-runtime
// ingress checks only one separator; later adapter folds several spellings
principal = readServerVariable(identityKey)
return privateRecords.forPrincipal(principal)
```

**Contrast / control to verify:**
```text
// reject all untrusted names mapping to reserved final keys before trusted insertion
// authenticate and bind verified subject; backend is reachable only through this boundary
return privateRecords.forAuthorizedPrincipal(verifiedPrincipal)
```

**Deep trace and decision:** Start from the principal/group/role consumed by an authenticator or policy (including server variables, trusted headers and Symfony remote-user/pre-auth wiring). Trace back through the active gateway, identity provider, route, header deletion/copy, filtering/allowlists and direct backend reachability. Compare field-name equivalence at every hop, including case, hyphen/underscore folding in CGI export and additional dot normalization by the actual PHP importer. Check duplicate merge/overwrite/reject behavior and ordering at the final consumer; two names mapping to one key is a collision lead, not proof that the untrusted value wins. Test the scope of any allowlist, including mixed shapes and prefix globs, from source only. Require a reachable untrusted contribution that changes the accepted actor or policy and reaches a protected effect; missing effective configuration, parser/duplicate behavior or actor linkage leaves a candidate. If the boundary rejects all colliding client inputs before establishing trusted values, or the app independently authenticates and authorizes without using this key, do not report an identity bypass for that path. Do not equate this with request smuggling or assume arbitrary privileges.

See [technical detail](frameworks-and-controls.md#proxy-identity-boundaries) and [offline source notes](offline-sources.md#caddy-header-aliases).

### trusted-parameter-precedence

**Trusted parameter overwritten during request-to-backend adaptation**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'buildEnv|EnvVars|transport\s+fastcgi|php_fastcgi|fastcgi_param|env\s+HTTP_[A-Z0-9_]+|HTTP_(REMOTE_USER|REMOTE_GROUPS|X_REMOTE_USER|X_AUTH_USER|X_FORWARDED_USER)|http\.auth\.user|header_up' .
```

**Suspicious fragment (candidate):**
```text
// synthetic operator configuration: env HTTP_PRINCIPAL <verified subject>
params = standardCGI()
params.merge(operatorEnvVars) // trusted identity intended to be pinned
params.merge(projectHTTPHeaders(incomingHeaders)) // later assignments may overwrite it
return params
```

**Contrast / control to verify:**
```text
params = canonicalizeAllowedClientFields(incomingHeaders)
params.assignReservedIdentity(verifiedActor) // reject aliases before trusted assignment
// verify no subsequent import can change the reserved key
return params
```

**Deep trace and decision:** Recover the exact configured key, its expanded source, client-to-parameter projection, merge order and actual backend consumer. Distinguish an operator intention (pinning an authenticated value) from precedence in the serialized environment and the imported variables. A client-header projection into HTTP_* does not imply overwrite of separate server-only variables; inspect namespace collisions and any later normalization. A last trusted assignment at one intermediate map is not sufficient if another adapter folds names or lets untrusted input override later. Check alternative ingress paths and whether the app trusts the final value for authorization or merely logs/displays it. Establish the exact conflicting key and supported protected operation; if the mapping, ordering, or security consumer is missing, retain a candidate. Where a trusted key is provably disjoint from client-derived names and all effective paths preserve it, the specific overwrite is not established.

See [technical detail](frameworks-and-controls.md#proxy-identity-boundaries) and [offline source notes](offline-sources.md#caddy-fastcgi-parameter-precedence).

### hierarchical-permission-resolution

**Wildcard matching and conflicting role permissions**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'GetPermission|HasPrefix\(|startsWith\(|str_starts_with\(|strncmp\(|PermissionMatcher|matchPermission|resourcePattern|access_control|denyOverride|mostSpecific|permission\.resource|permission\.Resource' .
```

**Suspicious fragment (candidate):**
```text
// policy: descendants of the namespace only; narrower rule wins
for (rule of role.permissions) {
  if (resource.startsWith(stripWildcardAndSeparator(rule.resource))) return rule;
}
```

**Contrast / control to verify:**
```text
// match canonical resource segments using the documented grammar;
// resolve all matching rules by the specified precedence, including ties
return resolveByPolicy(matchesBySegment(role.permissions, resource));
```

**Deep trace and decision:** Trace canonical resource construction, matcher grammar and wildcard boundaries, then all matching rules and actual order. Inspect DB query ordering, cached role construction, sorting, early returns, per-role and cross-role composition, exact/wildcard ties and independently enforced sink guard. Verify an actor's actual policy contract and a conflicting protected operation before classifying a bypass; first-match can be intentional (e.g. Symfony), and string-prefix APIs can be safely constrained by segment delimiters. Missing contract or effective rule set/order remains a candidate.

See [technical detail](frameworks-and-controls.md#hierarchical-permission-resolution).

### federated-principal-binding

**Federated claims, local account lookup and provisioning**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'jwt.federation|FederatedParty|federated|SourceMapper|preferred_username|update_or_create|get_or_create|findByEmail|findByUsername|findOneBy|service.account|subjectIdentifier|issuer' .
```

**Suspicious fragment (candidate):**
```text
// assertion was verified for the configured source
principal = users.update_or_create(username = mappedClaim.username,
                                   defaults = serviceAccountSettings)
return issueTokenFor(principal)
```

**Contrast / control to verify:**
```text
// use verified source and stable subject; require independent proof for linking
principal = identities.findByVerifiedSourceAndSubject(source, verifiedSubject);
return issueTokenFor(authorizedPrincipal(principal));
```

**Deep trace and decision:** Separate token verification from account mapping. Trace the exact source's claims, claim mutability, property mappings, canonicalization, uniqueness, local account lookup and any fallback linking or provisioning. Follow upsert defaults, type/role mutations and final token/session permissions. A signature, unique username or trusted IdP alone does not establish identity binding. A demonstrably isolated namespace or unique source-subject mapping with independent linking proof can rule out this mechanism; missing source/mapping/control or protected consequence leaves a candidate.

See [technical detail](frameworks-and-controls.md#federated-principal-binding).

### delegated-api-resource-resolution

**Privileged HTTP client and logical resource identity**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'rawurlencode|rawurldecode|UriResolver|resolveUri|base_uri|withPath|pathSegment|->request\(|->(get|post|put|patch|delete)\(|sprintf\(' .
```

**Suspicious fragment (candidate):**
```text
// identifier authorized as one logical item
$client->request($method, $base . '/items/' . $identifier . '/details');
```

**Contrast / control to verify:**
```text
// fixed method/base; reject ambiguous segments and encode segment values
$uri = authorizeAndBuildCanonicalResourceUri($actor, $identifier);
$client->request('GET', $uri);
```

**Deep trace and decision:** Trace authorization of the nominal identifier to the final transmitted method/path/query and remote routing under the actual service credential. Check pre-decoding, reserved URI delimiters, complete dot-segment normalization (rawurlencode alone leaves dots), any multi-segment identifier contract, and routing/decoding order. A fixed host does not guarantee the same authorized resource; distinguish this from local filesystem traversal and cross-host SSRF. Establish the substituted protected operation and effective credential permission; URI assembly alone is not a bypass. Canonical segment policy, per-segment encoding, correct permission check and preserved final resource can exclude it; unknown parser/router/scope leaves candidate.

See [technical detail](frameworks-and-controls.md#delegated-api-resource-resolution).

### retained-handle-authority

**Server-side retained statement, cursor and connection handles**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'JdbcMeta|StatementHandle|ConnectionHandle|statementId|connectionId|cursorId|sessionId|statementCache|connectionCache|cursorRegistry|closeStatement|closeCursor|getStatement|fetchRows' .
```

**Suspicious fragment (candidate):**
```text
authorizeConnection(actor, request.connectionId);
statement = statementCache.get(request.statementId);
return fetchRows(statement);
```

**Contrast / control to verify:**
```text
// resolve same object and enforce origin + effective actor before use
statement = getStatementForAuthorizedConnection(actor, request.connectionId, request.statementId);
return fetchRows(statement);
```

**Deep trace and decision:** Inventory handle registration, namespace, ownership and subsequent lookup. An authorized supplied parent does not establish that the independently resolved child belongs to it. Trace stored immutable owner/origin, logical session and backend identity (not merely pooled physical connection), expiry, reuse/eviction and every read/execute/close/cancel/resume path. Require actor influence over a reachable foreign handle and unauthorized effect. A globally keyed map or predictable ID alone is a lead; verified per-use binding or isolated per-principal registry can block it. Missing ownership, routing, lifetime or sink evidence is a candidate.

See [technical detail](frameworks-and-controls.md#retained-handle-authority).

### copy-preserves-authority

**Clone, duplicate and bulk copy of protected children**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'file_copy_attachments|bugnote_id|cloneIssue|copyAttachments|copyChildren|cloneRecord|duplicateRecord|copyRelation|replicate\(|copyTo\(|clone\b|copy\b|visibility|privateNote' .
```

**Suspicious fragment (candidate):**
```text
// parent is visible; child notes have independent ACLs
foreach (source.attachments as attachment) {
    copyAttachments(attachment, destination.id); // origin note relationship omitted
}
```

**Contrast / control to verify:**
```text
// filter source children by explicit copy/read policy; preserve or strengthen destination ACL
copyAuthorizedChildren(actor, source, destination, policy);
verifyRemappedChildVisibility(destination);
```

**Deep trace and decision:** Trace selected source rows, actor read/copy permissions, inherited restrictions and every insert/association mapping. Compare original and destination read policy, including default/public fallbacks when owner, tenant, private-note or ACL link is absent. Audit files, notes, history, exports and async/bulk variants separately; a correct direct-download guard does not protect a declassified copy. Require unauthorized content or metadata actually reachable in destination. Explicit authorized declassification can be valid; a clone that excludes inaccessible children and preserves effective restrictions is not a finding for this path.

See [technical detail](frameworks-and-controls.md#copy-preserves-authority).

### credential-exchange-authority

**Credential origin and policy across exchange, refresh and session issuance**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'TransientToken|AccessToken|TokenGuard|authenticateViaCookie|ApiTokenCookieFactory|RejectPatIfNotAllowed|allowPatWhileSsoOnly|token/refresh|token.exchange|refreshToken|issueSession|mintCookie|credentialKind|credentialOrigin' .
```

**Suspicious fragment (candidate):**
```text
// restricted credential authenticated by alternate exchange route
return issueSession(credential.subject); // later policy sees session kind, not origin
```

**Contrast / control to verify:**
```text
requireEligibleOrigin(credential, policy, verifiedWebSession);
return issueSession(verifiedWebSession.subject);
```

**Deep trace and decision:** Inventory framework-registered routes, token/session issuers, refresh/exchange adapters, middleware groups and guards; follow accepted credential kinds to the new credential, its preserved or lost origin, and the final policy/operation. Compare the policy at issuance and use, including pre-existing tokens, revocation and configuration changes. Require a disallowed input credential, reachable conversion without the required grant, acceptance of the output and a protected effect. A valid signature, CSRF check, expiration or same subject does not by itself prove the required authentication origin. An independent verified first-party session or enforced authorization on both paths can close the gap; a legitimate permitted refresh is not a finding. Missing framework route or consumer evidence is a candidate.

See [technical detail](frameworks-and-controls.md#credential-exchange-authority).

### delegated-tool-authority

**Tool registry, delegated child tasks and effective caller authority**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'TaskTool|_set_up_task|enable_message|_allow_llm_use|toolNames|allowedTools|allowedHandlers|childPolicy|registerTool|dispatchTool|tool.origin|tool.policy|handle\s*=\s*(True|False)|use\s*=\s*(True|False)' .
```

**Suspicious fragment (candidate):**
```text
// chat user can delegate; registry contains tools restricted to trusted callers
child.enable(request.toolNames); // child handler grant not derived from actor
child.dispatch(request.arguments);
```

**Contrast / control to verify:**
```text
childPolicy = intersect(trustedActorGrant, parentEffectivePolicy, requestedTools);
child.registerOnly(childPolicy.allowedHandlers);
child.dispatchWithAuthorization(verifiedOrigin, childPolicy, arguments);
```

**Deep trace and decision:** Start from user-visible chat/API/task entry points, origin attribution, task argument schema and task factory; trace caller choice into registry resolution, tool advertising/use flags versus handler permission, inherited policies, child dispatch and nested delegation. Determine whether a trusted workflow may intentionally delegate a distinct grant and who can initiate it; model instructions or model-selected names are not independently authenticated authority. Require a restricted actor reaching an actual prohibited handler or operation and check downstream authorization; excess advertised tools alone do not prove an unauthorized effect. Default-deny effective grants, independently verified origin, immutable attenuation across user-origin tasks, and per-handler actor authorization can block the path. Do not equate every tool call with RCE or every child-only tool with a vulnerability.

See [technical detail](frameworks-and-controls.md#delegated-tool-authority).

### shared-integration-callback-authority

**Integration creation, reconnect and asynchronous callback authority**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'oauth.?callback|manifest.?callback|connect_integration|reconnect|integration_id|realmId|verifyState|statePurpose|sharedIntegration|saveIntegration' .
```

**Suspicious fragment (candidate):**
```text
// policy: only administrators may configure instance integrations
if (!sharedIntegration.exists) requireAdmin(actor);
state = issueState(actor, sharedIntegration.id);
...
verifyState(state);
saveIntegration(sharedIntegration.id, providerConnection);
```

**Contrast / control to verify:**
```text
requireAdminForCreateOrReconnect(actor, sharedIntegration);
state = issueSingleUseGrant(actor, sharedIntegration.id, "replace");
...
grant = consumeScopedGrant(state, "replace");
requireCurrentAdminGrant(grant.actor, grant.target);
saveIntegration(grant.target, verifiedProviderConnection);
```

**Deep trace and decision:** Trace every state issuer (including login, link and manifest flows), route/middleware, signed or stored claims, provider callback, resource lookup and shared configuration write. Establish authority for the same initiator, action and target at initiation and completion; a signature, state/session equality or valid provider code is not a grant. Compare absent/existing/reconnect paths and personal versus tenant/instance connectors; inspect downstream sync separately. A public callback can be intentional when an unforgeable, short-lived, single-use, operation- and target-bound server capability was issued only to eligible actors and current authority is enforced; do not require a cookie indiscriminately. Missing issuer/policy/ownership evidence stays incomplete.

See [technical detail](frameworks-and-controls.md#shared-integration-callback-authority).

### loopback-listener-authority

**Loopback listener and alternate local HTTP server authority**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'SimpleHTTPRequestHandler|HTTPServer|ThreadingHTTPServer|listen\(|127\.0\.0\.1|localhost|loopback|http_origin_guard|HostHeader|Sec-Fetch-Site|OriginGuard|trusted.?host|allowed.?origin|visualize.?server' .
```

**Suspicious fragment (candidate):**
```text
// primary API uses an origin guard; separate local UI exposes private artifacts
HTTPServer(loopbackAddress, SimpleHTTPRequestHandler(privateArtifactDirectory));
```

**Contrast / control to verify:**
```text
server = localHTTPServer(loopbackAddress);
server.beforeEveryHandler(requireExpectedAuthorityAndBrowserContext);
server.serveOnly(explicitSafeAssets);
server.requireIndependentCallerGrantForPrivilegedActions();
```

**Deep trace and decision:** Inventory every HTTP listener, CLI mode, health/debug endpoint, embedded visualizer, alternate static handler and forwarding proxy. Separate socket bind address/peer network location from browser request authority and caller identity; a browser on the local machine can be driven by a remote page, and DNS rebinding can preserve a foreign request Host. Verify canonical Host/:authority against allowed listener names and permitted port policy; reject disallowed supplied Origin, handle missing Origin (common for GET/non-browser clients) and browser metadata without treating either as authentication. Check whether a proxy can rewrite Host before validation and whether its original ingress is independently trusted. Trace the guarded request to the actual sensitive file/API, and verify explicit served asset allowlists, methods and separate grants for privileged actions. A loopback-only bind, CORS policy or a guard on a sibling listener is not proof. Browser/user interaction, local listener enablement and reachability may be incomplete; do not infer a live exploit, arbitrary file read or command execution. A strictly scoped local/private IPC path or an independently authorized endpoint is not automatically a bypass.

See [technical detail](frameworks-and-controls.md#loopback-listener-authority).
