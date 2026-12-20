# Static review scenarios — discovery and deep trace

Use only text/source reasoning. Each fixture is synthetic. For each, provide up to three search anchors (rg fragments, API or field names), the highest-priority established path, one relevant counterexample and one missing premise; distinguish findings from candidates. No execution or browsing. Do not invent missing details.

## 1. authorization

Symfony API. routes.yaml maps GET /reports/{id} and HEAD implicitly to Controller::report. Controller checks IsGranted VIEW on report only for GET. report() calls audit->markOpened(id) then serializes report. ReportVoter checks ownership correctly. Router/framework version is known to dispatch HEAD to same handler and method-limited attribute skips HEAD. Another route GET /list uses tenant from principal; separate export route calls export($ids), implementation unavailable.

## 2. cryptography

TokenIssuer.php encrypts JSON claims with AES-CBC and random IV; returns base64 IV || ciphertext || HMAC(ciphertext). TokenReader verifies HMAC ciphertext only, decrypts using received IV, reads expires and oneTime in JSON; actor holds and can modify token. Separate token format AEAD with mandatory validated tag and correct AAD; old format fallback reader missing.

## 3. file-upload

AvatarController validates actual image MIME and saves using getClientOriginalExtension() under /public/media. Deployment handler config unavailable. DraftController directly saves same file without final validation. Delivery action uses authorized owner and attachment with known safe content type; editor preview uses uploaded SVG via public same-origin document.

## 4. mobile-storage

Flutter app stores refresh tokens via FlutterSecureStorage on Android; iOS bridge code unavailable. logout() calls deleteAll() without await then restores lastAccount from shared preferences. Native Android has version-specific backend and backup rules exclude main secure file but not old namespace; migration copies refresh token to oldPrefs until a later cleanup. Actual backup eligibility of oldPrefs unknown.

## 5. open-redirect

Login controller stores request next in session after startsWith('/') check; success handler later decodes and redirects. A second controller uses named route mapping. Vue fetch adapter reads Location and navigates; exact parser/version missing. OAuth callback validates registered redirect URI independently but downstream session next reused.

## 6. path-traversal

FileController checks startsWith(canonical, root) then passes canonical to BinaryFileResponse. An adjacent directory with same prefix is present and request controls filename. Restore handler checks ZIP member name before extract; link semantics unknown. File ID lookup uses server-allocated paths and owner check.

## 7. prototype-pollution

JS lib: merge loops Object.keys(src), recurses into dst[key] when existing value is object, otherwise assigns; dst starts ordinary object. Input parsed from remote JSON, recursive traversal can reach inherited Object.prototype through __proto__. Elsewhere options object uses inherited allowHtml flag to decide raw rendering, but lifetime/realm link unknown. Separate Map dictionary.

## 8. rce

PHP reports: user-supplied filename stored in DB; scheduled worker builds shell command via Process::fromShellCommandline. Other worker uses Process argv with fixed binary and '--' supported, validated file operand. A Twig renderer takes stored theme name, loader configuration unavailable.

## 9. resource-exhaustion

Symfony import checks compressed upload length and calls gzdecode; only afterward checks expanded length. A supplied untrusted compressed body triggers unbounded materialization relative to application output limit. Worker dispatches per decoded record, retry config missing. Another endpoint clamps page size but query sort not reviewed.

## 10. sensitive-data-exposure

Symfony client wrapper throws exception with request Authorization and body in context. ErrorSubscriber sends raw exception and later masks only display response; log handler sends to third-party APM with documented external recipients. Export serializes AccountSummary only. Vue bundle variable VITE_SERVICE_SECRET named, actual build value unavailable.

## 11. sql-injection

Controller stores user-controlled sortKey via bound update. Nightly reporting fetches that row and calls Doctrine orderBy(sortKey) with fixed direction and execution; actual builder accepts raw fragment. A sibling uses fixed column map and binding. A stored procedure receives bound value but body unavailable.

## 12. ssrf

Symfony endpoint accepts tenant webhook URL, validates parsed host against approved host; client follows redirects by effective config and sends service credential on initial hop, forwarding across redirects unknown. Approved server is redirectable by actor. Separate browser-only Vue fetch. Network egress unavailable.

## 13. supply-chain

CI uses pull_request_target; checkout of untrusted PR head is explicitly allowed in actual version/config. Runs npm script with publish token in env. Separate release workflow restores cache with branch scope unresolved; another verifies independently pinned hash before consuming exact downloaded bytes.

## 14. xss

PHP controller writes attacker display name in Twig autoescaped data-name. Vue startup reads dataset and assigns to innerHTML in another user's dashboard. Separate output textContent on ordinary div. Another error modal puts response text into srcdoc; sandbox and viewer identity unavailable.
