# Detection playbook — sensitive-data-exposure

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

### logs

**Logs, traces and exception serialization**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'logger->|logger\.|console\.(log|error|debug)|print\(|debugPrint|Monolog|Sentry|beforeSend|addBreadcrumb|captureException|recordError|AxiosError|toJSON\(' .
```

**Suspicious fragment (candidate):**
```text
$logger->error('request failed', ['exception' => $e, 'request' => $request]);
```

**Contrast / control to verify:**
```text
$logger->error('request failed', ['request_id' => $requestId, 'code' => $safeCode]);
```

**Deep trace and decision:** Trace raw exception/request/response, headers, body, nested context, enrichers and handler fan-out. Verify redaction before first sink, case/shape, error and retry paths, telemetry SDK recipient and retention. Record field names and lines only, never actual secret values.

See [technical detail](logs-and-telemetry.md).

### telemetry

**SDK event, replay and consent boundary**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'captureEvent|captureException|track\(|identify\(|analytics|beforeSend|sessionReplay|recordConsole|setUser|Crashlytics|recordError|breadcrumbs|baggage' .
```

**Suspicious fragment (candidate):**
```text
analytics.track('login', { ...form });
```

**Contrast / control to verify:**
```text
analytics.track('login', { outcome: safeOutcome });
```

**Deep trace and decision:** Trace automatic capture, SDK defaults/version, native bridge, session recording, sampling and opt-in. Confirm sensitive field classification and effective destination; consent does not itself authorize credentials. Check failed requests and masking before enrichment.

See [technical detail](logs-and-telemetry.md).

### errors

**Debug and failure response disclosure**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'APP_DEBUG|debug:|getTraceAsString|getMessage\(|stackTrace|ErrorHandler|ExceptionListener|problem\+json|exception\.stack|error\.config|profiler' .
```

**Suspicious fragment (candidate):**
```text
return new JsonResponse(['error' => $e->getMessage()]);
```

**Contrast / control to verify:**
```text
return new JsonResponse(['error' => 'Request failed', 'id' => $requestId]);
```

**Deep trace and decision:** Follow exception normalization, HTTP status, profiler routes, API errors, development vs production configuration and alternate formats. Establish reachable receiving principal, secret or private data content, not merely stack trace name. Check raw copies in logs separately.

See [technical detail](reporting-and-counterexamples.md).

### serialization

**Response projection and export**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'serialize\(|normalize\(|JsonResponse|Groups\(|getPassword|getToken|toJSON\(|JSON\.stringify|res\.json|export|csv|download|GraphQL|->json\(' .
```

**Suspicious fragment (candidate):**
```text
return $this->json($accountEntity);
```

**Contrast / control to verify:**
```text
return $this->json(new AccountSummary($accountEntity->displayName()));
```

**Deep trace and decision:** Trace getters, nested relations, serializer groups, custom normalizers, export/report endpoints and role-specific projection. Determine intended reader per representation. Distinguish extra sensitive properties from user receiving data they legitimately own and from missing object authorization.

See [technical detail](serialization-and-artifacts.md).

### transport

**Transport, URL parameters, redirects and forwarding**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Authorization|Bearer|Cookie|Set-Cookie|redirect_uri|returnUrl|queryParameters|URLSearchParams|verify_peer|rejectUnauthorized|badCertificateCallback|http://|Referer|searchParams\.set\(' .
```

**Suspicious fragment (candidate):**
```text
const url = new URL('/help', origin);
url.searchParams.set('token', sessionToken);
```

**Contrast / control to verify:**
```text
// use authorized request header/cookie instead of embedding reusable secret in URL
```

**Deep trace and decision:** Trace query/path/referrer/history/log recipient, forwarding on redirects, client TLS settings and actual protocol/environment. Determine credential scope/validity and exposure conditions without testing. Avoid inferring interception merely from one test-only transport option.

See [technical detail](transport-and-cache.md).

### redirect-default-credentials

**Credentials regenerated by redirect wrappers and client defaults**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'HttpBrowser|GuzzleHttpHandler|RedirectMiddleware|HandlerStack::create|followMetaRefresh|followRedirect|allow_redirects|max_redirects|withOptions\s*\(|auth_(basic|bearer|ntlm)|ScopingHttpClient|forBaseUri|defaultOptions|interceptors\.request' .
```

**Suspicious fragment (candidate):**
```text
$browser = new HttpBrowser(HttpClient::create(['auth_bearer' => $serviceToken]));
```

**Contrast / control to verify:**
```text
$browser = new HttpBrowser(ScopingHttpClient::forBaseUri($client, $approvedOrigin, ['auth_bearer' => $serviceToken]));
```

**Deep trace and decision:** Identify who owns each redirect hop, whether the next request is constructed afresh, and where default options, middleware, authentication callbacks and retry/redirect budgets are applied. Track the original credential authority and compare the final request origin (scheme, host, port) before dispatch, after all merges. In mixed Guzzle/Symfony handlers, inspect the handoff as well as native redirect handling; in BrowserKit also inspect enabled meta refresh. A header removed by the first layer can be reintroduced by the next. A scoped credential client or denied cross-origin hop can prevent the shown path only if effective versions/configuration and all callers support the policy. Do not infer disclosure from a redirect option, or from source paths used solely in tests.

See [technical detail](transport-and-cache.md#redirect-composition) and [case patterns](case-patterns.md#december-2026-follow-up).

### redirect-credential-representation

**Credential representation rewritten by request adapters**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'CachingHttpClient|HttpClientKernel|StoreInterface|base_uri|PHP_AUTH_(USER|PW)|php-auth-(user|pw)|getUserInfo\s*\(|getHeaders\s*\(|headers->all\s*\(' .
```

**Suspicious fragment (candidate):**
```text
$cacheClient = new CachingHttpClient($client, $httpCacheStore);
$response = $cacheClient->request('GET', $urlContainingCredential);
```

**Contrast / control to verify:**
```text
$response = $scopedClient->request('GET', $uriWithoutCredentials); // scoped auth, no raw server-metadata forwarding
```

**Deep trace and decision:** Follow URL userinfo, base-URI defaults, server metadata and request-object/header conversion to actual wire serialization. A filter for conventional credential headers need not cover alternate representations. Prove the relevant adapter/constructor, normalized output, recipient and origin scope. An old class name or a credential-looking value alone does not establish a leak; verify effective version-specific implementation and request method/body. Avoid credentials in URLs and avoid copying whole header/metadata bags across trust boundaries.

See [technical detail](transport-and-cache.md#redirect-composition) and [case patterns](case-patterns.md#december-2026-follow-up).

### cache

**Shared cache and variant key**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'Cache-Control|s-maxage|public,|Vary|setPublic\(|setSharedMaxAge|cacheKey|cache\.put|CacheStorage|serviceWorker|staleWhileRevalidate' .
```

**Suspicious fragment (candidate):**
```text
$response->setPublic()->setSharedMaxAge(600); // personalized response
```

**Contrast / control to verify:**
```text
$response->setPrivate();
$response->headers->addCacheControlDirective('no-store');
```

**Deep trace and decision:** Find producer identity, cache key/variants, auth/cookie treatment, proxy overrides and actual sharing scope. Compare same URL across accounts, logout, error and alternate methods; ensure intended sensitive responses aren't reused by other principals. Missing intermediary config is an unknown.

See [technical detail](transport-and-cache.md).

### artifacts

**Bundled secrets, maps, archives and build outputs**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'VITE_|NEXT_PUBLIC_|import\.meta\.env|DefinePlugin|sourcemap|sourceMap|String\.fromEnvironment|dart-define|assets:|upload-artifact|files:|npmignore|public/' .
```

**Suspicious fragment (candidate):**
```text
const apiSecret = import.meta.env.VITE_SERVICE_SECRET;
```

**Contrast / control to verify:**
```text
// keep private service credential in trusted server runtime; expose only public configuration
```

**Deep trace and decision:** Trace actual injection and publication graph, bundle/data visibility, source maps, package exports and artifact ACL. Distinguish intentionally publishable IDs and unused variables from privileged secrets; inspect old artifacts and build variants. Never open or echo actual secret values.

See [technical detail](serialization-and-artifacts.md).

### mobile

**Mobile disclosure channels beyond storage**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'debugPrint|print\(|Crashlytics|recordError|MethodChannel|Share\.share|shareXFiles|Clipboard\.setData|WebView|JavascriptChannel|screenshot|notification' .
```

**Suspicious fragment (candidate):**
```text
debugPrint('session: $token');
```

**Contrast / control to verify:**
```text
debugPrint('session established');
```

**Deep trace and decision:** Trace native log, share/clipboard, crash SDK and WebView recipients; determine runtime build and permissions. Review persisted copies through mobile-storage skill; here establish actual outbound/display recipient and classification. A developer-only fixture need not ship.

See [technical detail](frameworks.md).

### persisted-credential-recipient-binding

**Retained credential across provider, endpoint or proxy edits**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'SaveProfile|setLLM|api.?key|base.?url|provider.?type|proxy.?url|keep.?existing|retain.?secret|mergeProfile|updateProfile' .
```

**Suspicious fragment (candidate):**
```text
// edit operator cannot read existing key; destination is editable
profile.baseURL = update.baseURL;
if (update.apiKey != null) profile.apiKey = update.apiKey;
SaveProfile(profile);
...
send(profile.baseURL, credential: profile.apiKey);
```

**Contrast / control to verify:**
```text
transaction:
  old = loadCurrentProfile();
  next = resolveEffectiveRoute(old, update);
  if (!sameApprovedCredentialScope(old, next)):
      next.credential = explicitReplacementOrClear(update);
  save(next);
...
sendOnlyWithCredentialBoundToEffectiveRecipient(next);
```

**Deep trace and decision:** Trace settings permissions independently from credential visibility; compare old and new effective provider, endpoint, proxy, authentication scheme and allowed credential recipient. Follow all legacy and current edit APIs into merge/upsert/patch semantics for omitted, null, empty, reused and explicit-clear keys, then activation and real request construction (test, jobs and normal traffic). An independently authorized replacement key or unchanged approved scope, or atomic invalidation plus final recipient enforcement, closes the examined path. Model/display-only edits need not clear credentials if the effective scope is unchanged. Require stored sensitive material, actor-controlled change outside its approved destination, retention, actual delivery and unintended recipient. A settings endpoint or key hint alone is not leakage.

See [technical detail](transport-and-cache.md#persisted-credential-recipient-binding).

### redaction-representation

**Redaction across nested serialization and outbound notifications**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'maskSecrets|SafeText|redact|approvalMessage|share.?text|json\.Marshal|JSON\.stringify|escapeHTML|sendNotification' .
```

**Suspicious fragment (candidate):**
```text
// args contains nested serialized data; recipient may see only safe summary
rendered = JSON.stringify(args);
rendered = maskSecrets(rendered); // recognizes ordinary keys/literal values only
sendNotification(rendered);
```

**Contrast / control to verify:**
```text
summary = safeApprovalDTO(validatedToolId, fixedStatus);
sendNotification(JSON.stringify(summary));
```

**Deep trace and decision:** Trace confidential fields and known values through nested serialized strings, stringify/marshal options, quoting/escaping, formatters and interpolation into the exact delivered excerpt. Verify matchers' input representation and whether every occurrence is removed; follow copy, truncation, fallback and additional rendering paths to configured chat/notification receivers. A mask on one representation does not prove redaction in another. Prefer typed safe-field projection, or bounded structured parsing and redaction before final rendering with fail-closed omission of ambiguous arbitrary text. Do not construct real secret examples, assume sharing enabled, or report a proven sanitized excerpt. Unknown representation, mask implementation, sharing mode or audience stays incomplete.

See [technical detail](serialization-and-artifacts.md#redaction-representation).

### cookie-jar-domain-boundary

**Server-side cookie jar selection by DNS-label scope**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'CookiePlugin|matchDomain|domainMatches|domainMatch|cookie.?jar|CookieStore|host.?only|Set-Cookie|preg_match|endsWith\(' .
```

**Suspicious fragment (candidate):**
```text
// client reuses a populated jar for caller-influenced destinations
domainMatches = wordBoundarySuffixRegex(cookie.domain).test(request.hostname);
if (domainMatches && otherCookieChecks(cookie, request)) attachCookie(cookie);
```

**Contrast / control to verify:**
```text
target = canonicalParsedHost(request);
allowed = cookie.hostOnly ? exactHost(target, cookie.domain)
    : exactHostOrDnsLabelSuffix(target, cookie.domain);
if (allowed && otherCookieChecks(cookie, request)) attachCookie(cookie);
```

**Deep trace and decision:** Trace Set-Cookie/explicit jar construction, stored domain and host-only semantics, path/scheme/expiry, per-tenant/client jar reuse and actual request/redirect target; identify where the cookie is selected and attached or rematerialized. For domain cookies match canonical DNS host equality or suffix at a dot-delimited label boundary; generic word boundary, substring or bare suffix is insufficient; IP literals are exact-only. Host-only cookies require exact match. Check effective hostname after URI parsing, IDNA/case and library-specific domain normalization; verify path, Secure and expiry independently, plus any stricter application origin or tenant boundary. A separate Authorization-header stripping guard does not protect later jar selection. Do not conflate ordinary authorized subdomain cookies with leakage, client cookie policy with browser defaults, or exact domain matching with full origin matching. Require a live sensitive cookie, reachable unauthorized receiver, actual attachment and absent effective scope guard; if jar contents/matcher/recipient unknown, retain a candidate and never print cookie values.

See [technical detail](transport-and-cache.md#cookie-jar-domain-boundary).
