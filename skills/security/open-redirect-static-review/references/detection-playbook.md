# Detection playbook — open-redirect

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

### server

**Server redirect destination**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'RedirectResponse|redirect\(|redirectTo|Location|sendRedirect|res\.redirect|returnUrl|return_to|nextPage|destination' .
```

**Suspicious fragment (candidate):**
```text
$this->redirect($request->query->get('next'));
```

**Contrast / control to verify:**
```text
$this->redirectToRoute($allowedRoutes[$choice]);
```

**Deep trace and decision:** Find who controls destination and actual response status/Location; trace authentication success/failure, logout and error handlers. A route name resolved from an approved enum differs from arbitrary URL; check wrapper implementation and fallback.

See [technical detail](sources-and-sinks.md).

### client

**Automatic client navigation and response headers**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'window\.location|location\.href|location\.(assign|replace)|window\.open|navigateTo|router\.(push|replace)|headers\.get\(|postMessage|launchUrl|WebViewController' .
```

**Suspicious fragment (candidate):**
```text
window.location.href = response.headers.get('Location');
```

**Contrast / control to verify:**
```text
router.push({ name: approvedNamedRoute });
```

**Deep trace and decision:** Trace SPA callbacks, API redirect metadata, route guards, Flutter Web URL launches and native deep-link handlers. Confirm automatic navigation, scheme and origin; a click-only link is not automatic redirect. Executable schemes require separate XSS analysis.

See [technical detail](reporting-and-examples.md).

### parser

**Relative paths, normalization and allowlist**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'startsWith|str_starts_with|parse_url|new URL\(|decodeURIComponent|urldecode|normalize|isAbsoluteUrl|allowedHosts|redirect_uri|->redirect\(' .
```

**Suspicious fragment (candidate):**
```text
if ($next[0] === '/') { return $this->redirect($next); }
```

**Contrast / control to verify:**
```text
// parse against a trusted base; allow only canonical permitted destination, then use that exact representation
```

**Deep trace and decision:** Review network-path, escaped separators, parser disagreement, scheme/host/port and relative resolution as applicable to the consumer. Compare normalized value with actual sink and subsequent transformations. Prefer fixed destinations; do not presume all runtime URL parsers behave alike.

See [technical detail](validation-and-frameworks.md).

### origin

**Host, referrer and persisted targets**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'HTTP_REFERER|Referer|getHost\(|HTTP_HOST|X-Forwarded-Host|Forwarded|trusted_proxies|trusted_hosts|TargetPathTrait|setTargetPath|sessionStorage|localStorage' .
```

**Suspicious fragment (candidate):**
```text
return $this->redirect($request->headers->get('referer'));
```

**Contrast / control to verify:**
```text
return $this->redirectToRoute('home');
```

**Deep trace and decision:** Follow origin/host construction through trusted proxies, saved target path writer and reader, cookies and session lifecycle. An apparently server-generated URL may derive from mutable headers. Record concrete ingress policy or keep origin control conditional.

See [technical detail](validation-and-frameworks.md).

### oauth

**OAuth/deep-link and multi-hop redirects**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'redirect_uri|redirectUri|callbackUrl|returnTo|post_logout_redirect_uri|state|authorize|oauth|deepLink|app_links' .
```

**Suspicious fragment (candidate):**
```text
// callback uses arbitrary request-supplied returnTo after login
```

**Contrast / control to verify:**
```text
// bind return target to validated server-side transaction and exact registered callback
```

**Deep trace and decision:** Trace authorization flow, registered callback comparison, state binding and secondary redirects. Prove what data travels on which hop, response mode and recipient; do not infer token leakage from an external redirect. Native deep-link ownership is platform-specific.

See [technical detail](validation-and-frameworks.md).
