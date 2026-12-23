# HTTP request smuggling research corpus

Research snapshot: 2026-12-23. Ten source-consulted public reports, including two in Apache Traffic Server's December 2026 bulletin that motivated this first package. Focus on source-detectable message-boundary inconsistencies and lifecycle mistakes in HTTP servers, intermediaries and client adapters.

- [Cases](cases.md): 2 vendor bulletin entries, 7 maintainer advisories (including one with reviewed range cross-check) and 1 GitHub-reviewed advisory. CVE/GHSA aliases are grouped; related product reports are distinct paths, not necessarily distinct underlying incidents.
- [Adjacent or incomplete sources](leads.md): not counted in the ten.
- [Synthetic scenarios](../../../maintenance/security/http-request-smuggling-static-review/evaluation-scenarios.md) and [evaluation](../../../maintenance/security/http-request-smuggling-static-review/evaluation.md): fictional code/config paths, not public reports.
- [Installable skill](../../../skills/security/http-request-smuggling-static-review/SKILL.md), [offline standards and cases](../../../skills/security/http-request-smuggling-static-review/references/offline-sources.md), [maintenance instructions](../../../maintenance/security/http-request-smuggling-static-review/update-prompt.md).

## Reviewer synthesis

Distinguish field identity and multiplicity, interpretation of framing across versions, actual reserialization, protocol state and socket lifetime. A cache-hit/error shortcut can create the same class of defect as a parser mismatch even with otherwise valid headers. A proxy or library defect is not automatically exposed through a consuming app: verify both boundary semantics, actual routes and reuse. Separate route/cache/response consequences from the static primitive. Include known guarded paths as counterexamples rather than equating keywords with findings.

Scope deliberately limited to an initial evidence-backed corpus, not exhaustive coverage of every intermediary or protocol. Source documents were consulted for descriptions, conditions and corrections; no complete third-party source audit, exploit execution, target probing, timing/availability measurement or copied payload was performed. PHP/Symfony and Flutter specifics are limited to architectural inference and source pivots rather than claimed framework CVEs. HTTP/3 mechanisms need additional primary evidence. Publication dates are historical source dates; version metadata is not the latest overall safe release. Preserve source rights and attribution.
