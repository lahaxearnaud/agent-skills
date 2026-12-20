# Detection playbook — supply-chain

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

### resolution

**Dependency identity and registry precedence**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'repositories|canonical|only:|exclude:|registry|npmRegistryServer|npmScopes|resolution|overrides|resolutions|dependency_overrides|PUB_HOSTED_URL|exclusiveContent|mavenCentral|source:' .
```

**Suspicious fragment (candidate):**
```text
'repositories': [{ 'type': 'composer', 'url': '<private mirror>', 'canonical': false }] // schematic
```

**Contrast / control to verify:**
```text
// bind internal names exclusively to approved origin and fail closed
```

**Deep trace and decision:** Trace root/global config, workspace, requested alias/range to resolved identity, actual registry/mirror routing, lock and manager version. Inspect Composer canonical policy, npm scope, pub hosted/git, Gradle and CocoaPods sources. A private mirror hostname alone does not establish upstream policy; library consumers may resolve independently.

See [technical detail](composer.md).

### integrity

**Lock and integrity enforcement**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'integrity|sha256|checksum|contentHash|content-hash|frozen-lockfile|immutable|enforce-lockfile|npm ci|composer install|verification-metadata|distributionSha256Sum|Package\.resolved' .
```

**Suspicious fragment (candidate):**
```text
// CI: npm install; policy requires reviewed lock and immutable resolution
```

**Contrast / control to verify:**
```text
// enforce reviewed lock and independently trusted integrity before build
```

**Deep trace and decision:** Check exact manager/command/version, lock format and integrity field presence/enforcement, git commit vs branch, local/path dependencies and native subgraphs. Pin binds identity only as far as source and enforcement establish; missing lock for a library is not automatically consumer compromise.

See [technical detail](javascript.md).

### execution

**Install, bootstrap, build and native hooks**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'preinstall|postinstall|prepare|allow-plugins|scripts|auto-scripts|hook/|build\.dart|script_phase|prepare_command|shellScript|Exec\b|commandLine|curl|wget' .
```

**Suspicious fragment (candidate):**
```text
// postinstall executes dependency hook on runner holding publish credentials
```

**Contrast / control to verify:**
```text
// separate untrusted install/build from credentialed publication; explicitly allow needed hooks
```

**Deep trace and decision:** Trace actual invocation and versions (root vs transitive lifecycle, plugin permissions, Dart native hook, podspec/Gradle/Xcode phase). Identify code producer, selected content, writable paths and accessible secrets. Disabling one script family is not a sandbox; no package manager execution.

See [technical detail](execution.md).

### credentials

**Credential scope and build/publish exposure**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '_authToken|COMPOSER_AUTH|NPM_TOKEN|NODE_AUTH_TOKEN|GITHUB_TOKEN|id-token|credentials|persist-credentials|secrets\.|auth\.json|netrc' .
```

**Suspicious fragment (candidate):**
```text
// NODE_AUTH_TOKEN is available during an untrusted build step
```

**Contrast / control to verify:**
```text
// use narrowly scoped short-lived identity only at verified publication step
```

**Deep trace and decision:** Trace injection and accessible process, file, environment, runner and shell context. Verify actor has control of executed code, credential privilege and stage. Search filenames/keys without printing actual values. Public configuration or placeholders are not credential leaks.

See [technical detail](execution.md).

### ci

**PR events, workflow input and privileged checkout**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'pull_request_target|workflow_run|issue_comment|actions/checkout|ref:|permissions:|write-all|id-token:|github\.event|run:|uses:|self-hosted|workflow_call' .
```

**Suspicious fragment (candidate):**
```text
# pull_request_target workflow checks out untrusted PR head and runs build
```

**Contrast / control to verify:**
```text
# separate untrusted PR validation from privileged workflow; consume only verified data
```

**Deep trace and decision:** Trace event/ref/workflow source, conditions, checkout restrictions/version, token scope, env and secrets, action references and runner persistence. Inspect expression interpolation into shell; metadata-only workflow may still execute untrusted input. Do not assume checkout bypass or effective write permission.

See [technical detail](ci.md).

### cache

**Cache/artifact trust across stages**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'actions/cache|restore-keys|upload-artifact|download-artifact|workflow_run|artifact-id|run-id|cache-key|build-cache|remoteCache|restoreCache' .
```

**Suspicious fragment (candidate):**
```text
# privileged workflow: download-artifact by name, then execute content
```

**Contrast / control to verify:**
```text
# bind artifact to approved run/producer and digest; verify before any privileged use
```

**Deep trace and decision:** Trace actual write/read scope and key, fallback and branch permissions, producer/run identity, exact bytes and executable consumer. Separate cache confidentiality from write poisoning. An untrusted artifact read only as inert data may be safe; verify parse and later consumers.

See [technical detail](cache-artifacts.md).

### distribution

**Downloads, signatures, provenance and public bundles**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'curl|wget|sha256sum|cosign|attest|provenance|sigstore|SRI|integrity=|crossorigin|cdn|publish|release|docker push|FROM' .
```

**Suspicious fragment (candidate):**
```text
# curl downloads binary and checksum from same mutable source, then executes
```

**Contrast / control to verify:**
```text
# verify independently pinned digest/approved signer and subject before executing exact bytes
```

**Deep trace and decision:** Identify expected identity/digest trust source, signing key/predicate, verification success and exact consumed bytes. Follow Docker base image, Flutter Web external scripts, package assets and publish path. A signature attests only its actual predicate/subject and signer; do not infer intrinsically safe contents.

See [technical detail](distribution.md).

### incidents

**Compromised upstream and advisories**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'packageManager|composer\.lock|package-lock\.json|yarn\.lock|pnpm-lock\.yaml|pubspec\.lock|Podfile\.lock|dependency-check|SBOM|audit|advisory' .
```

**Suspicious fragment (candidate):**
```text
# audit flags package name; resolved artifact and stage unknown
```

**Contrast / control to verify:**
```text
# establish affected range, exact artifact identity, selected stage and consumer before concluding
```

**Deep trace and decision:** Cross-check affected/fixed ranges, package identity (not just name), graph, actual build/runtime consumer and privilege. A compromised trusted release differs from dependency confusion. No historical compromise inferred for target without evidence; track hygiene separately.

See [technical detail](reporting.md).
