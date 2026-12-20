# Discover and trace resource paths

## Discovery inventory

Search locally for entry points and caller constraints, not just dangerous functions. Read handlers and dependencies; prefer exact code semantics to assumptions about similar APIs.

| Surface | Examples of sources and dimensions | Follow to sinks |
|---|---|---|
| HTTP, RPC, WebSocket, GraphQL | raw bytes, body, multipart, decoded DTO, headers, route/search/filter, aliases, fields, nested queries, subscriptions, pagination and sort | framework boot, body parsing, validators, subrequests, resolvers, DB, response |
| Remote responses and files | Content-Length/Encoding, chunks, archive members, image dimensions/frame counts, PDF structure, JSON/YAML/XML, base64, CDN/partner content | buffer/read-all, unzip/type probe, image decode, parse/serialize, download/extraction, disk/renderer |
| Job and events | message body, stored records, user-triggerable events, webhook, retry state, event count | dispatch, broker persistence, worker loops, fan-out, transport retry / failure queue, downstream calls |
| DB and cache | query controls, list length, cardinality, search pattern, time range, sort/joins, cache/key/tag names, invalidation triggers | SQL cost/locks, hydrate, count, serialize, cache key creation/invalidation, re-fetch |
| Provider and auth | actor/recipient/tenant IDs, resend/reset/OTP, bulk invocations, retries | SMS/email/payment/inference/provider calls, billing/quota, auth CPU, queue and logs |
| Client and library | remotely supplied lists/images/documents/patterns, plugin/channel data, package consumers | UI thread/isolate/native decode, DOM and computed effects, background pool, storage |

Locate PHP `getContent`, `json_decode`, `Yaml::parse`, `gzinflate`, `ZipArchive`, image/PDF loaders, regex wrappers, Doctrine repository/custom DQL/QB, serializer groups, Symfony Messenger dispatch/handlers, RateLimiter creation/consume, locks, cache invalidators, notification clients. JS `JSON.parse`, `RegExp`, glob/parser helpers, `arrayBuffer/text/json`, Buffer concat, zlib, archive libraries, stream sinks, GraphQL validation and resolvers, Promise fan-out, queues, SSR render/computed/watchers. Dart `response.body`, `jsonDecode`, `GZipCodec`, archive/image decoders, `RegExp`, futures, isolate messages, collection .toList(), render/build, caches. Names indicate candidates, not vulnerabilities.

## Per-path ledger

- Actor: unauthenticated, authenticated role, upstream peer, local user, persisted attacker data, producer; show actual route/permissions. Stored malicious content can affect subsequent legitimate readers; self-only effects need an external actor to be a security issue.
- Identify size/work input in the exact representation and units. Note bounds (per-element vs full collection, nesting vs width, encoded vs decoded, per request vs cumulative lifetime, allowed domain vs value length), before/after transforms.
- Identify expensive allocation or work; derive operation count or retention relation from loops/algorithms if supported. Examples: N items × M associated records, N×retry attempts×external calls, P pixels × frames × bytes/pixel, number of unique keys × retained value size. Avoid mathematical claims without supported implementation.
- Distinguish cost of admission/validation/error from execution; examine failure loops and whether cancellation truly stops underlying work.
- Track ownership: process, pool, DB, broker, disk, tenant/provider, native/UI isolate/tab. Does resource survive request/worker? Is it shared? Is concurrent or repeated triggering supported? Missing deployment is a separate premise.
- Trace a bound to actual sink: check units, inclusive limits, overflow, clamp vs reject, error fallback, different formats, alternative ingress, retries, bypass role, concurrency, storage and cancellation. Do not assume framework defaults without version/config/source.

For each suspicious surface, table actor -> entry/line -> controlled units -> transformation/line -> sink/line -> guard and order -> resource/scope -> verdict. Preserve unresolved nodes. A file with an impressive operation but no reachable actor is not established.
