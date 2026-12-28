# Detection playbook — rce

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

### process

**Shell commands and process arguments**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'shell_exec|exec\(|system\(|passthru|proc_open|popen|Process::fromShellCommandline|new Process\(|child_process|execFile|spawn\(|shell:\s*true|Process\.run' .
```

**Suspicious fragment (candidate):**
```text
$process = Process::fromShellCommandline('convert '.$name);
```

**Contrast / control to verify:**
```text
$process = new Process([$fixedBinary, '--', $validatedName]); // only if binary supports --
```

**Deep trace and decision:** Follow command construction, shell setting, argument boundaries, program-specific option interpretation, environment, cwd and privilege. Fixed executable/argv avoids shell interpolation but not arbitrary options or executable selection; confirm program contract. Distinguish mobile local process from reachable remote path.

See [technical detail](command-and-process.md).

### php-shell-escaping

**PHP shell escaping, hidden mail transport and charset boundaries**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'escapeshell(arg|cmd)\s*\(|\bmail\s*\(|sendmail_path|mail\.force_extra_parameters|setlocale\s*\(|LC_CTYPE|LC_ALL|\bLANG\b|default_charset|internal_encoding' .
```

**Suspicious fragment (candidate):**
```text
mail($to, $subject, $body, $headers, $requestDerivedOptions);
```

**Contrast / control to verify:**
```text
mail($to, $subject, $body, $headers); // no application-supplied additional parameters
```

**Deep trace and decision:** Inspect calls/wrappers and argument position; the fifth PHP mail argument can reach a shell-based mail transport even when no explicit process API is present. Establish remote control, effective transport, administrator-fixed override, PHP patch level and the charset/locale on both sides of escaping (FPM/worker configuration, environment, container, OS and receiving shell). Search actual execution consumers of escaped values using the process recipe. Verify that no subsequent conversion or concatenation invalidates the guard; a C/UTF-8 pair rules out the documented legacy-charset trigger, not other shell/argument injection. A fixed fifth argument, proven no-shell transport or unrelated subject/body does not by itself establish the specific path. Missing locale, version or runtime wiring is an incomplete candidate.

See [technical detail](command-and-process.md) and [PHP maintainer case](offline-sources.md#os-28).

### eval

**Dynamic code, callbacks and expressions**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'eval\(|assert\(|Function\(|vm\.(run|compile)|call_user_func|ReflectionMethod|create_function|ExpressionLanguage|setTimeout\(|setInterval\(' .
```

**Suspicious fragment (candidate):**
```text
eval($request->get('expression'));
```

**Contrast / control to verify:**
```text
// use closed operator mapping and structured data, not source evaluation
```

**Deep trace and decision:** Trace interpreter grammar, function selection, allowed symbols, reachable actor and runtime. A fixed callback receiving data is different from selecting arbitrary callable. Check version-specific semantics and exception/fallback branches; distinguish client code (XSS) from server execution.

See [technical detail](dynamic-evaluation.md).

### template

**Template source versus values**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'createTemplate|renderString|compile\(|Twig|StringLoader|Environment|Sandbox|ExpressionLanguage|templateSource|render\(' .
```

**Suspicious fragment (candidate):**
```text
$twig->createTemplate($untrustedText)->render($data);
```

**Contrast / control to verify:**
```text
$twig->render('page.html.twig', ['text' => $untrustedText]);
```

**Deep trace and decision:** Resolve template engine, configured sandbox functions/filters/methods, extensions and caller privilege. Determine whether attacker controls template grammar, template name, or data. Sandbox escapes depend on exact implementation; no RCE claim from HTML interpolation alone.

See [technical detail](template-and-expression.md).

### deserialize

**Deserialization and object lifecycle**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'unserialize\(|allowed_classes|__wakeup|__destruct|__unserialize|ObjectInputStream|pickle\.loads|yaml\.load|deserialize\(|reviver|readObject' .
```

**Suspicious fragment (candidate):**
```text
$state = unserialize($request->get('state'));
```

**Contrast / control to verify:**
```text
$state = json_decode($request->get('state'), true, flags: JSON_THROW_ON_ERROR);
```

**Deep trace and decision:** Determine accepted format, class resolution, available gadget methods and exact triggering lifecycle. `allowed_classes` and JSON need context, schema and consumer checks. Trace stored state, cache/session, signatures and failed verification before parsing. Dangerous deserialization is not proven command execution without a supported gadget.

See [technical detail](deserialization.md).

### loading

**Dynamic loading and delayed execution**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'include\s*\(|require\s*\(|require_once|import\(|dl\(|autoload|file_put_contents|writeFile|plugin|install|loadModule|cacheDir|cron|MessageHandler|\b(include|require)(_once)?\s+' .
```

**Suspicious fragment (candidate):**
```text
include $request->get('module');
```

**Contrast / control to verify:**
```text
include $approvedModulePaths[$moduleId];
```

**Deep trace and decision:** Trace writable locations, path resolution, loader search order, plugin metadata, generated templates, job/config and later execution. For upload chains establish the write and independent interpreter/handler path, ownership and trigger. A filesystem write or dependency alert alone is not RCE.

See [technical detail](loading-and-execution-chains.md).

### configuration-selected-executable

**Connection configuration selecting a process-backed transport**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'createTransport|sendmail|sendMail|URLSearchParams|parseConnectionUrl|transportFactory|child_process|execFile\(|spawn\(' .
```

**Suspicious fragment (candidate):**
```text
// connection string is caller-controlled
transport = createTransport(connectionUrl);
transport.sendMail(message);
```

**Contrast / control to verify:**
```text
// copy validated SMTP fields, not the original URL or query options
transport = createTransport({host: checkedHost, port: checkedPort, auth: checkedAuth});
// ensure fixed process-free strategy and trusted policy
```

**Deep trace and decision:** Trace the actual version's URL/option parsing and merge, strategy precedence and capabilities, executable/path/arguments and send/job trigger. A caller-controlled transport selector that reaches a process-backed strategy is different from shell syntax injection; shell:false is not a guard on executable selection. Prove remote actor influence and actual process invocation under the service identity. Typed narrow connection fields with fixed trusted dispatch can exclude this path; missing parser/dispatch/version/trigger remains a candidate. Do not infer this from a mail library import or a URL field alone.

See [technical detail](command-and-process.md#configuration-selected-executable).
