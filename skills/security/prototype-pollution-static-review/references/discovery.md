# Discovery and inter-file flow

Start with language and runtime evidence: package.json exports/main/module/browser, lockfile resolution and aliases, workspace links, generated bundles, TypeScript target, conditional exports, Node version/flags, client versus server build, SSR request scope, Flutter Web JS interop and third-party script initialization. A development-only utility is not a production route by default. Local source or precise resolved version matters more than a dependency's name or a manifest range alone.

Search for dynamic assignment, computed keys, recursive merge/clone/defaults/extend, path set/unset/get, deep bracket parsing, query/form parsers, object reconstruction/revival, dictionaries and caches. Inspect Object.assign, spread, Object.defineProperty, Object.setPrototypeOf, Reflect.set, Object.create, Object.keys/entries, for...in, membership, destructuring, options readers and calls taking objects. These are inspection leads, not findings. Trace aliases and wrappers, generated implementations and public API contracts. Resolve array/index segments, escaped separators, decode order, Unicode and type conversion according to actual code; do not assume imaginary normalization or a general blacklist bypass.

Use a per-path ledger:
- Boundary and actor (network client, lower-trust plugin, library caller, persisted data, browser input); identify independent control of key, value, shape and destination; trust level.
- Parser/transform sequence, actual property segments, validation timing, safe/unsafe object creation for each level.
- Operation (read, own write, inherited setter, shared write, replacement, delete, reference escape), exact destination identity and lifetime, source own/inherited enumeration.
- Reading consumer(s): receiver, inherited vs own resolution, value and type, order, realm and effect. Distinguish evidence and assumptions.
- Blocking controls, uncovered variants and dependency/version limitations.

Public library: prove the API accepts lower-trust data and can perform the operation given stated caller preconditions. If no consuming app is available, mark caller reachability and effect unknown, not global remote exploitability. Trace install/build tools separately from runtime. For a gadget audit alone, document exact prior prototype mutation required; never fabricate the primitive.

Source attribution: [CWE-1321](https://cwe.mitre.org/data/definitions/1321.html), [MDN prototype pollution](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Prototype_pollution), consulted 2026-12-20; operational flow is an original synthesis. See [semantics](object-semantics.md).
