# Write and reference primitives

| Family | What must be established | Common overclaim |
|---|---|---|
| Recursive merge, clone, defaults | Lower-trust property names and values; actual destination selection, whether inherited object reused or new own node created; recursion across nested levels; inherited setters | Every deep merge is pollutable; every own source key is safe |
| Dynamic path set/patch | Effective segments, types and conversion, inherited intermediate traversal, final assignment; aliases and target graph | Filtering only one special key is sufficient; comparing only pre-coercion types is sufficient |
| Parse/revive | Actual parser creates or traverses objects while parsing; ordinary vs null-prototype nodes; resolved dependency/build | JSON.parse itself mutates Object.prototype |
| Local assignment/copy | Receiver's prototype actually changed, or data copied from inherited values; actual downstream lifetime | Per-instance change implies realm-wide pollution |
| Delete/unset/omit | Traversal reaches shared object and delete affects existing configurable own property; what consumer requires it | A deletion primitive grants arbitrary assignment |
| Reference escape | Returned object is an aliased live prototype/constructor or shared reference; separate caller write must be traced | Returning reference automatically modifies it |
| Dictionary/reconstruction | Keying API, object creation, conversions, inherited lookups and setters | Map or null-prototype root guarantees every later object is safe |

A guard must dominate each traversal and write and use the exact canonical property key used by the operation. For nested path filters, include inherited constructor/prototype traversal, arrays, aliases, and parser decoding order. Do not treat ordinary property names like constructor/prototype as vulnerabilities without a reachable unsafe operation. Check whether a thrown exception occurs before or after a shared mutation; do not assume atomicity. A path getter can be relevant if it exposes a live prototype; no write until the caller uses it.

For affected library APIs, describe the minimum caller-controlled arguments and whether normal usage provides them. Do not invent a Web route. Review a patch at every affected API and alternative overload, not only the reported function. Retain scope and affected version evidence. See [case patterns](case-patterns.md) and [controls](controls.md).
