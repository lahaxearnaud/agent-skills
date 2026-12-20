# Finding and coverage contract

Maintain two judgments per path:

- **Primitive/integrity:** established statically (E), incomplete candidate (I), not established for this path (N). Name the mechanism and exact scope: shared prototype, local replacement, shared deletion, reference-only, gadget-only, own-only, unknown. A live reference alone is I for a claimed mutation. A gadget may be evidenced independently, but without prior source the integrity chain is I.
- **Claimed effect:** E when the concrete security decision/sink, required value/type, receiver, reachability and lifetime are supported; I when material context is missing; N when the examined consumer/operation is incompatible, blocked, or only harmless own data handling is established. If no consumer is shown for an established primitive, effect I, not an invented exploit or N for the whole application.

Use this template for each reported path:
1. Title; CWE and severity rationale only for supported facts.
2. Primitive verdict/scope; impact verdict and what exactly is claimed.
3. Actor, trust boundary, caller obligations and preconditions.
4. Trace in order with file:line evidence for input/control, transformations/validation, exact operation and prototype identity, consumer (when available), lifetime/realm and effect. Separate facts, source assumptions and missing context.
5. Existing controls, why effective or insufficient at the actual destination and normalized keys; counterexample if relevant.
6. Minimal fix at source/traversal/read, dependency or caller boundary; propose inert decision regression cases.
7. Coverage (paths/exports/dependencies reviewed, versions or generated source not available, unresolved sinks/realms). Mark any runtime test as not performed and any separately authorized reproduction as outside this review.

Do not count one chain multiple times merely because a gadget is also a potential XSS/RCE/SSRF. Cross-reference the appropriate review where effects are proven. Use a concise candidate section; do not label a library vulnerable solely on advisory matches. A CVE may support a hypothesis, not replace code/flow proof. No secrets or exploit payloads in the report.
