# Decision and report

For every finding record status (established statically, incomplete candidate, not established on examined path) and confidence, title, precise CWE where supported, actor/prerequisites, sensitivity evidence and intended purpose/recipient, source(file:line) -> transformations (file:line) -> effective guard or observed missing guard (file:line) -> sink and visibility/recipient (file:line). Distinguish facts from assumptions (including deployment, provider permissions, TTL/expiry, whether credential valid). Describe effect directly supported, conditional secondary consequences separately, smallest enforceable correction and regression test idea without executing. Mention reviewed surfaces, unknown or omitted ones, and what evidence would change verdict. Redact even if the actor supplied the value: use [REDACTED], field symbol and path; never copy real token, PII or password to report, logs, external tools or tests.

CWE selection (descriptive taxonomy, not inferred from advisory score): 201 sent data; 209 sensitive error; 215 debug code; 312 cleartext storage (usually mobile-storage if local only); 319 cleartext transport; 359 private personal information exposure; 532 sensitive log/trace; 538 insertion into externally accessible file/directory; 798 hardcoded credentials (only actual credential semantics); 522 insufficient protection of credentials; 525 browser cache; 524 sensitive cache. CWE-200 high-level category if no more precise mechanism established; property access-policy bypass belongs to authorization (e.g. CWE-862/863). Do not assign multiple independent vulnerability counts for same causal defect.

| Evidence | Decision |
|---|---|
| Entire Doctrine entity in JSON includes used signing secret; public contract only account label | Established extra representation if recipient proven |
| Correct own balance / public key returned to intended owner / consumer | Not established; separate policy if disputed |
| DTO uses explicit safe fields; nested object not output | Not established on that path |
| SDK dependency or consent checkbox alone | Incomplete if actual capture or receiving party missing |
| Logger masks a top-level key but error config contains same token in nested header and external handler | Established if both flow and recipient demonstrated |
| Proven only masked last four account digits, no alternate representation, policy permits | Not established |
| Placeholder fixture using clearly fake value; not shipped | Not established |
| Secret-looking string in bundled file, unknown classification | Incomplete; do not validate externally |
| URL fragment unused by app, only browser local navigation | Not established for remote disclosure; inspect local threat separately |
| Authentication policy skipped for protected property | Authorization primary; provide handoff and evidence |
| Shared cache unknown deployment or effective key | Incomplete; inspect cache route/rules/key and recipient |
| Proven private per-principal cache with expiry / no reuse on account switch | Not established for cross-principal reuse |

Do not label low-detail path disclosure as account takeover without separate evidence. Severity depends on audience, lifetime, scope, ability to use data, scale and actual trust boundary. Do not quote CVSS from unrelated published cases.
