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
