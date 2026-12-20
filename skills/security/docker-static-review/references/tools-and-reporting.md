# Tools and reporting

Use repository text inspection first; available trusted parsers may parse local YAML/Dockerfile without evaluating code, interpolation or remote references. Generic YAML parsing alone does not model Compose. Tool references D27–D30, D15, D08. Do not execute Docker/Compose/buildx or pull images, even for validation, during the source-only review. Do not install tools or invoke target commands. If supplied reports exist, inspect version, inputs, scope, config/rule exceptions, freshness and whether results correspond to exact final artifact. Suggested follow-up commands here are for a separately authorized trusted environment, not this review:
- Hadolint: `hadolint Dockerfile` (lint rules; shell analysis limited, no effective Compose or runtime).
- Trivy: `trivy config .` (misconfig rules; check version/cache/network behavior); image scans require trusted artifact access, vulnerability DB and digest/platform context.
- Checkov: `checkov -d . --framework dockerfile` (policy checks; validate version and supported frameworks); no proof of exploitability.
- Docker build checks: `docker build --check .` may resolve builder/frontend/image metadata; only with trusted content and separate authorization. Not a passive equivalent of grep.
- Compose model rendering: only after confirming local trusted inputs, fixed resolver, absence of remote references, controlled interpolation and permissions; output can reveal secrets. Do not ask for raw rendered secrets. Image inspection/SBOM/provenance and runtime checks require separate authorization.

## Finding template

- Title, classification (security / conditional / quality / controlled), severity and confidence (separate).
- File:line anchors, actual target/service and environment; input/actor → config/inheritance/override → effective operation → impact.
- Preconditions, compensating controls, unknowns; source IDs and exact version if citing advisory.
- Suggested repair with minimal configuration/code contrast; note compatibility trade-offs (UID, required caps, platform, writable paths, health, deployment).
- Verification recommendation, explicitly not executed. Group duplicate flags by root cause. List material reviewed and missing, no secret values.

Example: production Compose explicitly publishes DB port on all host addresses, with no known firewall config: established broad host mapping, conditional external reachability, not proven credential compromise. If production supplied override removes mapping under applicable merge semantics, do not report the base dev mapping as production exposure.
