# Detection playbook — mobile-storage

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

### cleartext

**Sensitive values in preferences/files/databases**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'SharedPreferences|setString\(|setStringList|Hive|openBox|Isar|sqflite|openDatabase|writeAsString|writeAsBytes|NSUserDefaults|UserDefaults|getSharedPreferences|DataStore' .
```

**Suspicious fragment (candidate):**
```text
await prefs.setString('refresh_token', token);
```

**Contrast / control to verify:**
```text
await secureStorage.write(key: 'refresh_token', value: token); // verify actual platform backend
```

**Deep trace and decision:** Identify classification, persistence need, resolved plugin/target and exact store location/access/preconditions. Plain base64 or app sandbox does not equal encryption; local actor capability must be supported. Inspect DB journal/WAL and duplicate representations.

See [technical detail](dart-stores.md).

### key

**Key management and secure-storage options**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'FlutterSecureStorage|AndroidOptions|IOSOptions|WebOptions|Keychain|SecItem(Add|CopyMatching|Update)|KeyGenParameterSpec|AndroidKeyStore|encryptionCipher|SecretKey|String\.fromEnvironment' .
```

**Suspicious fragment (candidate):**
```text
final encryptionKey = const String.fromEnvironment('STORAGE_KEY');
```

**Contrast / control to verify:**
```text
// use per-install platform-backed key and verify actual backend and access policy
```

**Deep trace and decision:** Trace key origin, accessibility/auth requirements, rotation, encrypted data and key co-location. Check version-specific options, default/fallback, initialization and Android/iOS separate code; API name or successful write is not evidence of encryption/authentication. Do not infer native protection on Web.

See [technical detail](secure-storage.md).

### backup

**Backup, restore, sync and migration**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'allowBackup|fullBackupContent|dataExtractionRules|backup_rules|exclude|include|synchronizable|kSecAttrSynchronizable|kSecAttrAccessible|NSURLIsExcludedFromBackupKey|migration|backup' .
```

**Suspicious fragment (candidate):**
```text
<!-- app opts into backup; sensitive file inclusion unknown -->
```

**Contrast / control to verify:**
```text
<!-- explicit rules exclude sensitive paths; verify effective merged manifest and OS behavior -->
```

**Deep trace and decision:** Resolve merged flavor/OS/target SDK, cloud vs device-transfer policy, file domain and actual location. On Apple verify Keychain accessibility/sync and backup eligibility, existing data and restore paths. Missing manifest evidence is candidate, not confirmed export.

See [technical detail](android.md).

### boundary

**File sharing, group and external-storage boundaries**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'FileProvider|grantUriPermission|path-provider|path_provider|getExternalStorageDirectory|getDownloadsDirectory|external-path|root-path|application-groups|accessGroup|Share\.share|shareXFiles|UIDocumentInteraction' .
```

**Suspicious fragment (candidate):**
```text
final path = await getDownloadsDirectory();
await File(downloadPath).writeAsString(privateData); // public downloads
```

**Contrast / control to verify:**
```text
// keep internal data in appropriate app-private location; explicit authorized share only
```

**Deep trace and decision:** Find actual native location, URI grant flags, FileProvider paths, app groups, sharing recipient and lifecycle. Inspect generated manifests/entitlements and per-platform branches; public location alone does not determine reader without OS behavior. Verify share/export copies and revocation.

See [technical detail](ios.md).

### lifecycle

**Logout, account switching, namespace and partial deletion**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'deleteAll\(|delete\(|remove\(|clear\(|logout|signOut|switchAccount|readAll\(|synchronizable|migrate|namespace|await|cache' .
```

**Suspicious fragment (candidate):**
```text
secureStorage.deleteAll();
await session.clear();
```

**Contrast / control to verify:**
```text
await secureStorage.deleteAll();
// verify scoped deletion, handle partial failure, then clear other copies
```

**Deep trace and decision:** Trace writes and readers across users, plugin versions, legacy stores, asynchronous failure and parallel calls. Deleting a key from one namespace/backing store does not purge others, backups or cache. Inspect rehydration on restart and account binding; no claim erased if evidence absent.

See [technical detail](lifecycle.md).

### web

**Flutter Web, browser origin and worker persistence**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'kIsWeb|localStorage|sessionStorage|indexedDB|CacheStorage|caches\.open|serviceWorker|WebOptions|dart:js_interop|dart:html|document\.cookie' .
```

**Suspicious fragment (candidate):**
```text
window.localStorage['token'] = token;
```

**Contrast / control to verify:**
```text
// avoid persistent reusable credentials in script-readable storage when policy requires isolation
```

**Deep trace and decision:** Follow conditional import/backend, origin and script-capable readers; local encrypted value and key available to same origin may not isolate scripts. Inspect multiple tabs, worker cache, browser lifecycle and logout. XSS is separate; don't assume attacker script exists.

See [technical detail](web.md).

### integrity

**Persisted input, reconstruction and embedded values**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'deserialize|jsonDecode|fromJson|ObjectInputStream|readObject|pickle|assets:|dart-define|String\.fromEnvironment|MethodChannel|readAsBytes|openBox' .
```

**Suspicious fragment (candidate):**
```text
final settings = jsonDecode(await file.readAsString());
applyPrivileges(settings['role']);
```

**Contrast / control to verify:**
```text
// validate stored schema and derive privileges from authenticated authority
```

**Deep trace and decision:** Establish who can replace local/persisted data, backup or plugin migration, and whether values enter object reconstruction or sensitive decisions. Inspect embedded assets and build configuration for actual distributed values without echoing them. Do not infer arbitrary app can modify sandbox.

See [technical detail](dart-stores.md).

### cache

**Caches, temporary files, logs and secondary copies**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'getTemporaryDirectory|getApplicationCacheDirectory|CacheManager|cached_network_image|downloadFile|writeAsBytes|HttpCache|debugPrint|print\(|recordError|delete|dispose' .
```

**Suspicious fragment (candidate):**
```text
await cacheManager.putFile('statement', bytes);
```

**Contrast / control to verify:**
```text
// use account-scoped bounded cache with explicit deletion and verified access policy
```

**Deep trace and decision:** Trace downloads, thumbnails, picker copies, retry artifacts, database journals and logging. Check generated key, owner identity, TTL, app restart, clear-on-logout and failure paths. Classify data separately from cache presence; telemetry recipient belongs to disclosure review.

See [technical detail](lifecycle.md).
