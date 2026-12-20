# Runtime and framework boundaries

## Node.js and libraries

Resolve actual runtime and dependency package, including conditional exports, transitive versions, bundled copies, aliases and overrides. Inspect request query/body parsers, CLI/config handling, API option and header objects, async state, process-global caches, request isolation, workers and vm realms. Shared prototype persistence is possible within the same realm, but verify scope/own shadowing rather than assume concurrent or subsequent requests are exposed. A library API does not imply remote input: state caller obligations. Node --disable-proto=delete removes the legacy Object.prototype.__proto__ accessor; =throw makes access throw. Neither excludes constructor/prototype traversal, unrelated prototypes nor all per-instance replacement routes. Do not infer flag activation from availability. [Node CLI](https://nodejs.org/api/cli.html#--disable-protomode).

## Browser and Vue 2/3

Follow query/state hydration, persisted data, plugins, locale/config dictionaries, shared merge services, reactive state, props, client-side options and SSR server state. Vue reactivity/proxies intercept operations for tracking; do not treat them as input validation, own-only lookup or prototype isolation. Trace actual implementation and version; Vue 2 observation differs from Vue 3 proxies. Prop validation is not a security allowlist for nested keys; defaults/type checks do not prove data provenance. Text interpolation differs from HTML rendering or attribute/URL use. For SSR, per-request store instances reduce accidental cross-request state sharing but do not by themselves isolate a shared JS prototype; prove realm and lifetime. Inspect actual consumer, not Vue's presence. Source: [Vue reactivity fundamentals](https://vuejs.org/guide/essentials/reactivity-fundamentals.html), [SSR cross-request state pollution](https://vuejs.org/guide/scaling-up/ssr.html#cross-request-state-pollution), [props](https://vuejs.org/guide/components/props.html).

## Flutter Web / Dart

Native Dart Map indexing and Dart class fields are not JS prototype operations. Restrict this skill to actual JS runtime paths: JS package or browser SDK, scripts, dart:js_interop / legacy interop, conversions, external JS APIs, generated JS or Wasm JS boundary and source maps if present. Verify whether conversion creates an ordinary JS object, a dictionary with null prototype, or retains a JS reference; do not assume every Dart map becomes an ordinary JS object. Trace keys and data across Dart-to-JS and JS-to-Dart boundaries, then apply the same proof rules. A JS gadget in browser context is not automatically a native Flutter vulnerability. Source: [Dart JS interop](https://dart.dev/interop/js-interop).

PHP/Symfony: PHP arrays/objects have their own semantics; apply this review only to JS bundles, tooling and frontends, not PHP dynamic fields by analogy. Related source notes and consulted date 2026-12-20 in [source index](source-index.md).
