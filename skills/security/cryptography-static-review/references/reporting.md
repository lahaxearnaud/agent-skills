# Evidence and report format

## Decision states

- **Statically established cryptographic weakness:** a required property, actual misuse/guard failure and reachable input/use under supported actor/conditions are linked from available files. For a library, establish actual API path and violated contract, even if an integrating application's reachability is unknown. A structural defect can be established while exploitation/impact remains conditional; explicitly label both.
- **Candidate / incomplete:** a misuse pattern is present or suggested, but a material edge, key/nonce provenance, algorithm/provider/version, verification return path, required property, actor access, observe/repeat ability or consumer is missing. Identify exactly which missing files/configuration/evidence would change classification. Do not count as a confirmed application vulnerability.
- **Not established for this path:** reviewed facts show no required property at risk or effective controls for that specific path (e.g., full independent MAC before CBC decryption, correct public key use, non-security checksum, random opaque token digest). Do not conclude absence of all crypto vulnerabilities or infer runtime guarantees.

## Report one item per root cause or flow

1. **Title / status / family** and property at risk; CWE only if appropriate to evidenced mechanism (possible candidates CWE-327/329/323/330/338/321/326/347/353/354/208/916; verify precise mapping).
2. **Evidence** with repository-relative file:line for source/actor, producer, key/nonce provenance or policy, serialized fields, verifier and outcome/sink. Include exact algorithm and parameters/units (no secret values), effective controls, versions and relevant branches. A published case is analogy, not evidence about the target.
3. **Required condition(s)** for failure or misuse, including access to values or service, key lifetime and active feature/configuration where known.
4. **Impact** supported by the path; do not inflate from malleability to known arbitrary claim edits without establishing format/consumption; don't infer key/secret recovery, arbitrary code execution, account takeover or observed exploit from a pattern. Separate code-level effect from conditional production consequences. Use severity only if well justified by supported actors and effects.
5. **Minimal fix** in context (reviewed AEAD or standardized authenticated envelope, fixed trusted key/algorithm, complete authenticated bytes/context, robust entropy/KDF, fail closed) and compatibility/key rotation/migration where relevant. Recommend regression tests; do not execute target or probes.
6. **Limitations and coverage**: analyzed surface and unexamined files, local dependency availability, unknown configurations and runtime behaviors, exact missing links. Report safe negative checks if requested; no private data or secret literals in the report.

Example classification: client-held unsigned or unauthenticated encrypted token containing expiry is consumed by a server after decoding without any independent policy. If route, key/format and absence of verification are established, report missing integrity on trusted claims; whether expiry can be changed to a particular value and whether login is possible are separate effects requiring evidence. If server verification code is missing, report candidate, not confirmed bypass. If an independent authenticated wrapper and matching strict parser dominate use, do not report the same integrity issue simply because the inner primitive is CBC.
