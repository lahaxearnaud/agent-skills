# Detection playbook — xss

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

### html

**Server HTML and DOM injection**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'innerHTML|outerHTML|insertAdjacentHTML|document\.write|createContextualFragment|v-html|\|\s*raw|autoescape|Twig\\Markup|is_safe|dangerouslySetInnerHTML' .
```

**Suspicious fragment (candidate):**
```text
output.innerHTML = apiResponse.displayName;
```

**Contrast / control to verify:**
```text
output.textContent = apiResponse.displayName; // ordinary display element
```

**Deep trace and decision:** Trace entry, role, storage, template, returned API data and actual sink. Verify autoescaping/context and any decode or reparse. If HTML needed inspect exact sanitizer configuration/version and post-sanitization transformations. A dangerous API by itself is not a finding.

See [technical detail](contextes-et-protections.md).

### attribute

**URL and attribute contexts**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' ':href|:src|v-bind:|setAttribute\(|href=|src=|formaction|location\.href|location\.(assign|replace)|window\.open|srcdoc' .
```

**Suspicious fragment (candidate):**
```text
<a :href="profile.website">Profile</a>
```

**Contrast / control to verify:**
```text
<a :href="approvedWebsite">Profile</a> <!-- canonical validated protocol and policy -->
```

**Deep trace and decision:** Determine attribute element, navigation vs resource vs script context, protocol allowlist and URL parser. HTML attribute escaping does not enforce URL scheme. A normal external hyperlink differs from executable URL or automatic open redirect; verify recipient and interaction.

See [technical detail](sources-et-puits.md).

### script

**JavaScript parser and executable template contexts**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '<script|on(click|error|load)=|eval\(|new Function|setTimeout\(|setInterval\(|Vue\.compile|compile\(|JSON_HEX_TAG|json_encode|escape\('\''js'\''\)' .
```

**Suspicious fragment (candidate):**
```text
<script>const name = "{{ name }}";</script>
```

**Contrast / control to verify:**
```text
<!-- pass serialized data through a context-appropriate non-executable boundary; avoid source interpolation -->
```

**Deep trace and decision:** Inspect enclosing HTML parser as well as JS grammar; examine data block termination, template compilation and dynamic script creation. Follow framework runtime/compiler selection. TextContent on script is not ordinary text rendering. Require actual executable context.

See [technical detail](contextes-et-protections.md).

### reparse

**Reinterpretation across parsers and sanitization**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'dataset|decodeURIComponent|html_entity_decode|htmlspecialchars_decode|DOMParser|DOMPurify|sanitize|marked\(|markdown|parseFromString|createContextualFragment' .
```

**Suspicious fragment (candidate):**
```text
output.innerHTML = element.dataset.name;
```

**Contrast / control to verify:**
```text
output.textContent = element.dataset.name;
```

**Deep trace and decision:** Trace initial Twig attribute escaping then decoded DOM data, Markdown/HTML conversion, sanitizer output and final reinsertion. Confirm parser and namespace (HTML/SVG), sanitizer option and subsequent mutation. Avoid treating JSON/encoding as universal sanitization.

See [technical detail](cas-et-variantes.md).

### byte-reencoding

**Lossy text-to-byte conversion and active document URLs**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Uint8Array\.from|charCodeAt\(|TextEncoder|TextDecoder|createObjectURL|new\s+Blob|image/svg|encodeURIComponent|atob\(' .
```

**Suspicious fragment (candidate):**
```text
// SVG text after sanitization:
const bytes = Uint8Array.from(cleanText, c => c.charCodeAt(0));
const url = URL.createObjectURL(new Blob([bytes], {type: 'image/svg+xml'}));
// trace all preview, open and download consumers of url
```

**Contrast / control to verify:**
```text
// decode bytes strictly, sanitize the actual Unicode text, then encode faithfully;
const bytes = new TextEncoder().encode(cleanText);
// verify inert or isolated document consumers independently
```

**Deep trace and decision:** Determine whether the input consists of actual bytes (for example a bounded binary string returned by atob) or arbitrary Unicode code units. Check whether narrowing, transcoding, normalization or concatenation changes the sanitized grammar. Trace MIME, origin and every consumer of the reconstructed bytes and object URL; image embedding is not equivalent to navigation. Check the actual policy at the final document; do not infer script execution from conversion or URL creation alone.

See [technical detail](contextes-et-protections.md#final-rendering-after-sanitization).

### widget-reparse

**HTML-enabled UI widgets and attacker-created activation targets**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'popover\(|tooltip\(|data-(toggle|bs-toggle|content|html|original-title|bs-title|bs-content)|html\s*:\s*true|allowHTML\s*:\s*true|innerHTML|insertAdjacentHTML' .
```

**Suspicious fragment (candidate):**
```text
// sanitized user content can supply the matched class and title
initializeHelpWidgets('.help', {html: true});
// widget reads the DOM attribute as its HTML content
```

**Contrast / control to verify:**
```text
initializeHelpWidgets('.help', {html: false});
// verify actual text-only consumer, or bind to trusted controls and fixed messages
```

**Deep trace and decision:** Trace sanitizer allowlist (elements, attributes and classes), decoded DOM values, widget dependency and options including per-element overrides, activation selectors/delegation, and final insertion. Confirm the selected node can be authored by an attacker and is initialized in the victim page. A class name alone is not a trusted boundary; verify actual HTML rendering, no effective second-stage sanitizer, delivery and required interaction. Text-only insertion or demonstrably trusted widget instances can rule out this particular path.

See [technical detail](contextes-et-protections.md#final-rendering-after-sanitization).

### response

**API responses, framework client and error fallback**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'LiveAction|LiveProp|LiveListener|response\.text\(|responseText|headers\.get\(|Location|srcdoc|document\.write|iframe|postMessage|addEventListener\(['\''"]message' .
```

**Suspicious fragment (candidate):**
```text
frame.srcdoc = await response.text();
```

**Contrast / control to verify:**
```text
// parse structured response and render text; isolate intentional previews with restrictive policy
```

**Deep trace and decision:** Trace response MIME and actual client parser including errors and redirects. Check origin, sandbox/parent access, CSP and message-origin/source checks; include generated client assets when relevant. Do not infer direct HTML interpretation from content type alone.

See [technical detail](sources-et-puits.md).

### active

**Active uploads and third-party read paths**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Content-Type|Content-Disposition|image/svg|text/html|iframe|object\s|embed\s|preview|FileReader|readAsText|WebView|JavascriptChannel|loadHtmlString' .
```

**Suspicious fragment (candidate):**
```text
return new Response($uploadedSvg, 200, ['Content-Type' => 'image/svg+xml']);
```

**Contrast / control to verify:**
```text
// deliver untrusted active content as isolated attachment, or render safe inert representation
```

**Deep trace and decision:** Trace upload/author and later reader, origin, serving headers and actual embedding/navigation. Inspect Flutter WebView/native bridge only when relevant to executable document and privileges. Stored input does not establish victim reach; test-only/self-only paths stay distinct.

See [technical detail](rapport-et-evaluation.md).

### generated

**Generated assets, DOM clobbering and object keys**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'document\.currentScript|document\.baseURI|import\.meta\.url|publicPath|__webpack_require__|v-bind|Object\.keys|createElement\(['\''"]script|script\.src|compile\(' .
```

**Suspicious fragment (candidate):**
```text
const base = document.currentScript.src;
loadScript(new URL(chunk, base));
```

**Contrast / control to verify:**
```text
// derive trusted script URL from fixed configuration and ensure the actual generated loader enforces it
```

**Deep trace and decision:** Trace attacker-controlled HTML elements/attributes separately from generated asset lookup, actual output format, runtime consumer and script URL origin. Verify browser semantics and loader version; search built artifacts when relevant. An advisory or lockfile alone does not establish that deployed code contains the reachable gadget.

See [technical detail](cas-et-variantes.md).
