# Detection playbook — prototype-pollution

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

### merge

**Recursive merge and defaults**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'mergeWith|defaultsDeep|deepMerge|mergeDeep|Object\.assign|for\s*\([^)]*\bin\b|__proto__|constructor|prototype' .
```

**Suspicious fragment (candidate):**
```text
for (const k in src) { if (isObject(src[k])) merge(dst[k], src[k]); else dst[k] = src[k]; }
```

**Contrast / control to verify:**
```text
// validate recursive schema; traverse own data properties on a fresh dictionary
```

**Deep trace and decision:** Trace source keys, inherited destination reads, descriptor/setter behavior and recursive branch; distinguish shared prototype, instance prototype and own property. Object spread and assign have different semantics; review downstream copy/read. Use local runtime and library versions.

See [technical detail](write-primitives.md).

### path

**Dynamic setters, getters and patch paths**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'setWith|object-path|lodash\.set|setPath|deepSet|applyPatches|jsonpatch|split\(|reduce\(|Reflect\.(get|set)|\[[^]]+\]\s*=' .
```

**Suspicious fragment (candidate):**
```text
for (const part of parts.slice(0, -1)) target = target[part];
target[parts.at(-1)] = value;
```

**Contrast / control to verify:**
```text
// parse supported path grammar once; validate all segments and traverse only own containers
```

**Deep trace and decision:** Track strings vs arrays, coercion, numeric segments and aliases; inspect both the intermediate read and final write. Getter returning a reference can enable mutation elsewhere. Reject or isolate unsafe segments recursively, not just first or final key.

See [technical detail](write-primitives.md).

### parse

**Parser and reconstruction**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'JSON\.parse|qs\.parse|parseQuery|JSON5|devalue|flatted|deserialize|reviver|allowPrototypes|plainObjects|Object\.fromEntries' .
```

**Suspicious fragment (candidate):**
```text
const parsed = JSON.parse(body);
Object.assign(options, parsed);
```

**Contrast / control to verify:**
```text
const parsed = validateClosedSchema(JSON.parse(body));
const options = Object.assign(Object.create(null), parsed);
```

**Deep trace and decision:** JSON parsing alone may only construct own data properties; follow later merge, reconstruction, aliases or property access. Inspect actual parser options and nested object allocation. A null-prototype container at one level does not protect later copies or nested containers.

See [technical detail](object-semantics.md).

### deletion

**Delete, unset, omit and shared references**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'delete\s+|unset\(|omit\(|objectPath\.del|\.del\(|removePath|Reflect\.deleteProperty|getPath' .
```

**Suspicious fragment (candidate):**
```text
const parent = getPath(config, path.slice(0, -1));
delete parent[path.at(-1)];
```

**Contrast / control to verify:**
```text
// resolve path to owned objects only and permit explicit removable fields
```

**Deep trace and decision:** Trace parent identity and own vs inherited reads; deleting an own property can reveal inherited defaults. Establish whether primitive deletes shared property, local property or nothing; follow security-relevant consumers and object lifetime.

See [technical detail](object-semantics.md).

### dictionary

**Dictionary keys, instance prototype and framework state**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Object\.create|Object\.setPrototypeOf|Object\.defineProperty|Object\.assign|hasOwnProperty|Object\.hasOwn|new Map|reactive\(|Vue\.set|i18n|locale|\[[^]]+\]\s*=' .
```

**Suspicious fragment (candidate):**
```text
const dict = {}; dict[userKey] = value;
```

**Contrast / control to verify:**
```text
const dict = new Map(); dict.set(userKey, value);
```

**Deep trace and decision:** Check prototype setter semantics in actual destination, whether input is primitive/object, whether assignment only changes this instance, copy/merge into framework state, and inherited lookups. Null prototype, Map or own-property checks need consistency across serialization and bridges.

See [technical detail](frameworks.md).

### gadget

**Inherited reads and security-relevant consumer**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'isAdmin|allowed|sanitize|USE_PROFILES|shell|env|template|child_process|innerHTML|Object\.hasOwn|hasOwnProperty|options\.[A-Za-z_]+' .
```

**Suspicious fragment (candidate):**
```text
if (options.isAdmin) enableAdminAction();
```

**Contrast / control to verify:**
```text
if (Object.hasOwn(options, 'isAdmin') && options.isAdmin === true) { /* enforce trusted policy separately */ }
```

**Deep trace and decision:** First establish primitive then independently trace exact property/read and defaults to affected action; confirm scope, lifetime, own shadowing and required value type. Owning a key does not make it authorized. Distinguish hypothetical gadget from demonstrated consequence; inspect Node options, Vue render, JS interop in Flutter Web.

See [technical detail](consumers.md).

### restriction-materialization

**Inherited membership in policy option construction**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'parseConnectionUrl|disableFileAccess|disableUrlAccess|requireTLS|maxRecipients|MailMessage|\bin\s+(options|config|defaults|obj)\b|Object\.hasOwn|hasOwnProperty' .
```

**Suspicious fragment (candidate):**
```text
if (key in options) message[key] = options[key];
if (!(key in options)) restoreTrustedRestriction(message, key);
// or parser skips trusted field when key is inherited
```

**Contrast / control to verify:**
```text
// permit only schema fields; distinguish own presence; enforce policy at final consumer
if (Object.hasOwn(options, key)) copyValidatedOption(key);
applyTrustedRestrictions(finalOptions);
```

**Deep trace and decision:** Follow parser and forced/default merge separately: inherited membership can omit a trusted field or materialize an inherited falsy value into an own field that shadows trusted policy. Trace which representation supplies the trusted guard, type and precedence (including zero limits), later copies and final enforcement. A prototype-key denylist in a parser is not an own-presence test. Require a separate relevant same-realm writer before the consumer, plus actual authority over protected input and destination or operation. Own trusted restrictions or independent monotonic enforcement can block this path; gadget alone is incomplete end-to-end.

See [technical detail](consumers.md#restriction-materialization-and-precedence).
