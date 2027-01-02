# Detection playbook — ssrf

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

### direct

**Untrusted server destinations and absolute URL override**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'HttpClient|Guzzle|curl_(init|setopt|exec)|file_get_contents|fopen|SoapClient|fetch\(|axios|http\.request|https\.request|baseURL|base_uri|importUrl|apiURL|->request\(' .
```

**Suspicious fragment (candidate):**
```text
$client->request('GET', $request->get('url'));
```

**Contrast / control to verify:**
```text
$client->request('GET', $approvedEndpointMap[$service]);
```

**Deep trace and decision:** Determine server, SSR or worker execution (not browser), exact URL component control, URL joining, absolute override and supported schemes. Verify destination business policy and actual sender; unknown egress is not proof of internal access.

See [technical detail](sources-and-sinks.md).

### parse

**Parser mismatch and address filtering**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'parse_url|FILTER_VALIDATE_URL|new URL\(|getHost\(|hostname|filter_var|getaddrinfo|dns_lookup|inet_pton|isPrivate|isLoopback|allowlist|localhost|NO_PROXY' .
```

**Suspicious fragment (candidate):**
```text
if (!str_contains($url, 'localhost')) { $http->get($url); }
```

**Contrast / control to verify:**
```text
// parse once; enforce scheme, exact allowed authority and effective address policy
```

**Deep trace and decision:** Trace validator parser vs client's parser, port, userinfo, encoding, IPv4/IPv6 and normalized hostname; inspect allowlist boundaries. Confirm actual connection and DNS resolver/proxy; a raw string match is not a host policy. Do not invent parser quirks.

See [technical detail](frameworks-and-defenses.md).

### redirect

**Redirects, DNS changes and connection binding**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'max_redirects|allow_redirects|followRedirect|redirect:|CURLOPT_FOLLOWLOCATION|CURLOPT_RESOLVE|dns_get_record|lookup:|resolve\(|Location|redirects' .
```

**Suspicious fragment (candidate):**
```text
$policy->check($url);
$client->request('GET', $url); // redirects enabled in effective config
```

**Contrast / control to verify:**
```text
// disable redirects or enforce policy on every hop and bind connection to checked address
```

**Deep trace and decision:** Follow default and explicitly configured redirect behavior for exact version; inspect every new authority, address family, resolution time, proxy and credential forwarding. A preflight DNS query is not necessarily the address used later. No live DNS or HTTP requests.

See [technical detail](frameworks-and-defenses.md).

### indirect

**Implicit networking from rendering and imports**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'setPath\(|loadHTML|loadXML|DOMDocument|iframe|stylesheet|remoteEnabled|isRemoteEnabled|wkhtmltopdf|Pdf|feed|avatar|thumbnail|webhook|preview|->render\(' .
```

**Suspicious fragment (candidate):**
```text
$renderer->render($request->get('html'));
```

**Contrast / control to verify:**
```text
// configure renderer with network disabled; authorize fixed resources
```

**Deep trace and decision:** Follow actual renderer/decoder version, feature flags, external references, local paths and worker network context. Inspect routes saving documents or integration config that later render. Distinguish local file reads, external requests and returned response exposure.

See [technical detail](sources-and-sinks.md).

### credentials

**Integration hosts, proxies and credential forwarding**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Authorization|Bearer|auth_bearer|auth_basic|withToken|proxy|X-Forwarded-Host|Custom-Host|baseURL|base_uri|webhook|apiKey|integration' .
```

**Suspicious fragment (candidate):**
```text
$client->request('GET', $tenantConfig->url, ['auth_bearer' => $serviceToken]);
```

**Contrast / control to verify:**
```text
// bind credential to approved destination identity and strip it on unapproved redirects
```

**Deep trace and decision:** Find who can change saved host/proxy settings and which account owns the secret. Trace credential injection and redirect forwarding to exact destination; distinguish public arbitrary egress from credential disclosure or internal privileged service use. Do not echo real tokens.

See [technical detail](reporting-and-scenarios.md).

### proxy-exemption-destination

**Proxy bypass list applied to the wrong URL component**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'NO_PROXY|HTTPS?_PROXY|should_proxy_to|use_proxy_from_env_var|proxyFromEnv|getProxyForUrl|proxyBypass|bypassProxy|noProxy|ProxySelector|config\.proxy|delete\s+.*proxy' .
```

**Suspicious fragment (candidate):**
```text
// imports must use inspection proxy except approved service hosts
if (noProxyPattern.test(request.url)) delete config.proxy;
return dispatch(request, config);
```

**Contrast / control to verify:**
```text
target = parseEffectiveDestination(request);
route = matchesStructuredExemption(target.host, target.port, policy)
    ? approvedDirectRoute(target) : requiredProxyOrReject();
return dispatchWithEnforcedRoute(target, route);
```

**Deep trace and decision:** Trace client configuration from explicit options, defaults, environment variables (including case variants), agents/adapters and redirect/override/fallback paths to the actual connector. Identify policy-approved exemptions, wildcard, port, address and DNS-label semantics for the installed implementation; match only the intended parsed authority (never path, query, userinfo or incidental string matches), and verify every hop. Check who controls the target and whether skipping the proxy violates a stated policy; configuration may intentionally allow direct requests. Separate proven bypass of the client routing control from reachable direct connection, internal network access, returned data and further impact; independent mandatory egress may deny the direct request. A proxy variable alone is not proof of enforcement, and a matcher defect alone is not a confirmed internal SSRF.

See [technical detail](frameworks-and-defenses.md#proxy-exemption-destination).
