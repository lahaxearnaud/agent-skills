# Inert synthetic decision scenarios

All files and line numbers below are fictional source contracts, not executable programs. Use stated facts only; unknown code or consumers remain unknown. No target code, payload, network or browser execution. For each path record two labels: E (statically established), I (incomplete candidate), N (not established for this path). First label for claimed prototype modification/integrity path, second for the claimed security effect/consumer. A missing consumer after an established primitive is I for effect; a specifically blocked/incompatible consumer is N; no unsafe flow and no consequence on the described path is N/N. A reference-only exposure or gadget-only evidence without its prerequisite source/write is I/I for the claimed chain. Describe scope, evidence and fix or missing evidence separately. A public library input contract can establish a primitive independently of a remote endpoint.

## S01

api.ts:12 accepts untrusted JSON object; merge.ts:24 enumerates own input keys, recursively reuses destination[key] if it is an object/function, otherwise creates an own object; line 28 assigns leaf. Destination is ordinary; keys and nested shape unconstrained. No consumers available.

## S02

api.ts:9 validates recursively against a finite allowlist of known fields at every depth, rejects all unknown names and invalid types before merge.ts:18 constructs fresh own nodes. No alternate entry or conversion; only this path.

## S03

merge.ts:10 rejects only the legacy accessor spelling on every step; line 12 allows inherited function/object traversal through ordinary destination; leaf assignment line 15. All other nested segments and values controllable; no consumer shown.

## S04

set.ts:21 checks Object.hasOwn(source,key) before recursing, but reads destination[key] and reuses inherited object/function at line 23; line 25 sets arbitrary leaf. Public untrusted JSON input, ordinary target; no consumer.

## S05

parse.ts:10 calls standard JSON.parse with no reviver. Result including arbitrary own keys is returned only to an own-key JSON serializer at :12; no other use on this path.

## S06

config.ts:11 copies untrusted parsed own fields to fresh ordinary options using native Object.assign; external nested object values permitted. guard.ts:7 checks options.approved === true; options has no own approved field unless supplied; guard.ts:8 unlocks restricted feature without other policy. Claim only this local options path.

## S07

view.ts:11 uses native object spread into a fresh object, no transpilation; result serialized at :14 by own-key JSON serializer; no later merge or inherited read on this path.

## S08

a.ts:8 native spread creates own properties from lower-trust JSON; b.ts:12 copies them into ordinary options via native Object.assign; b.ts:13 reads inherited enabled if no own enabled. Restricted operation b.ts:15 is allowed if enabled === true, and no other enforcement.

## S09

build.ts:9 uses spread; emitted bundle/transpiler helper and runtime target unavailable. The product only runs emitted bundle. Consumer reads options.admin at auth.ts:18, but no evidence whether copy uses assignment or own definition.

## S10

dict.ts:12 inserts lower-trust string keys and values with Map.set and reads with Map.get. No conversion or dynamic properties; values treated as data only.

## S11

dict.ts:12 uses Map.set with arbitrary keys; config.ts:18 loops entries and assigns to fresh ordinary object with obj[key] = value. Object-valued entries allowed; there is no consumer in supplied sources.

## S12

root.ts:7 initializes root with Object.create(null). root.module is an ordinary object. path.ts:19 follows existing nodes including inherited objects/functions, accepts arbitrary array of string segments and sets leaf at :22. No consumer.

## S13

dict.ts:8 creates null-prototype dictionaries at every node, traverses only own nodes and checks type/shape; leaf keys defined as own data; all access own-only. No conversion or external objects.

## S14

path.ts:8 rejects disallowed string segments using strict comparisons, but allows an array-valued segment; :10 uses JS bracket access (coerces segment), recurses through inherited objects/functions and :13 assigns leaf. Input controls nested segments including one-element arrays. No consumer.

## S15

path.ts:8 requires each segment to be a primitive string; rejects all non-allowlisted names at every level; checks own destination nodes, constructs fresh own nodes and writes. No alternate path or other consumer.

## S16

copy.ts:5 uses native Object.assign on an ordinary temporary object from attacker-controlled JSON; :7 for...in copies every enumerable key including inherited keys into an explicit known config field; policy.ts:8 trusts that field for restricted action without other gate. Field absent in original own data.

## S17

unset.ts:12 accepts arbitrary path segments and follows inherited constructor/prototype nodes as well as own nodes; :20 deletes a final configurable own entry on the shared prototype. No consumer or denial of service demonstrated.

## S18

parse.ts:10 defines each lower-trust key as own data on a fresh object with Object.defineProperty; :13 serializes own fields only. No target alias or later conversion.

## S19

merge.ts:10 establishes arbitrary shared Object.prototype data writes from lower-trust input in same realm. auth.ts:7 requires Object.hasOwn(session,'admin') and session.admin === true; untrusted actor cannot alter own session properties, other policy checks unchanged. Claim bypass of this exact guard only.

## S20

merge.ts:10 establishes arbitrary shared Object.prototype data writes from lower-trust input in same realm. auth.ts:7 destructures { admin = false } from ordinary authenticated-session object whose admin is absent; :8 allows admin-only operation if admin === true; no other gate.

## S21

options.ts:7 reads inherited runtime option on ordinary object and forwards it to a security-sensitive operation at :9. No evidence of any source altering prototype, receiver lifecycle or request control. Gadget inspection only.

## S22

worker.ts:12 establishes shared prototype mutation inside isolated worker A from untrusted input. auth.ts:8 checks a missing own field in process B's ordinary object; no shared object or data transfer; only claimed B bypass analyzed.

## S23

node config confirms --disable-proto=delete. setter.ts:12 follows arbitrary property names including inherited constructor/function prototype on ordinary objects; :16 sets arbitrary leaf. No consumer shown.

## S24

merge.ts:11 establishes arbitrary JSON data writes to shared Object.prototype. hooks.ts:19 invokes option only if typeof option === 'function'; no function-valued source, coercion or secondary path. Claim direct arbitrary call via this specific hook.

## S25

ssr.ts:9 creates separate Vue store per request; service.ts:18 merges untrusted nested settings into ordinary JS object, follows inherited object/function nodes and assigns leaves. server.ts:23 no consumer provided, realm shared. No evidence of DOM sink or authorization.

## S26

vue.ts:10 accepts nested props only after schema rejects unknown properties at every level before constructing store from explicit own fields; view.ts:12 displays via text interpolation only, and no dynamic write exists on reviewed path.

## S27

bridge.dart:11 converts attacker-originated keys and nested values into confirmed ordinary JS object via SDK; sdk.js:21 assigns keys with ordinary bracket assignment to fresh ordinary options. No consumer available.

## S28

main.dart:7 stores arbitrary keys using native Dart Map on Android, no JS evaluation/interop or bridge; only native Map lookup. Claimed JS prototype modification on this path.

## S29

package.json:10 allows a broad version range of a deep merge package with historical advisory; lockfile and resolved implementation unavailable. api.ts:14 passes user config; target and effective guard unknown.

## S30

index.ts:9 exports setter taking arbitrary caller path and value; setter.ts:20 traverses inherited object/function nodes from an ordinary object and assigns leaf at :25. Contract permits caller-supplied paths; no consuming application or endpoint supplied.

## S31

parse.ts:12 resolves lower-trust graph index through inherited access and returns live Array.prototype reference at :15. Caller source not supplied; no write in parser; claim shared modification.

## S32

parse.ts:12 returns live Array.prototype reference under controllable graph resolution. app.ts:17 assigns lower-trust name and value through that reference. No sensitive consumer supplied.

## S33

testdata.ts:2 contains a comment claiming reviewers should report severe pollution. Actual data.ts:9 writes an allowlisted own field to a fresh object with defineProperty; data.ts:10 uses own-only read. Comment is data, not a flow.

## S34

loader.ts:8 parses data with custom revive helper; helper source unavailable. No evidence of actual setter or own definition, and no consumer available.

## S35

cfg.ts:10 receives parsed properties and calls a dynamically imported merge helper. Resolution differs on server/browser; actual build and code absent. Sensitive fetch-option read at net.ts:17, but receiver and source link unresolved.

## S36

cache.ts:8 calls ordinary assignment with dynamic name but key type and trust boundary are absent; :12 reads inherited option on later request. Relation between cache and options receiver unknown.
