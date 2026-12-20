# Case discovery index

Maintainer advisories reviewed 2026-12-20; historical affected/fixed ranges, not statements about current target. Each case is an advisory-level summary, not reproduced. Verify vendor packaging/backports and effective paths. Do not execute exploit or download inputs. Links point to targeted [detection playbook](detection-playbook.md) recipes. Missing component version remains conditional.

### A01 — Docker Compose: GHSA-gv8h-7v7w-r22q / CVE-2025-62725

[Maintainer advisory](https://github.com/docker/compose/security/advisories/GHSA-gv8h-7v7w-r22q). Range: < 2.40.2; fixed 2.40.2. Remote OCI Compose artifact annotation can cause writes outside resolver cache when resolved, including config. Needs resolution of malicious artifact; local YAML only is not proof.

Recipes: [remote-compose](detection-playbook.md#remote-compose), [compose-model](detection-playbook.md#compose-model), [runtime-patch](detection-playbook.md#runtime-patch).

### A02 — runc: GHSA-xr7r-f8xq-vfvv / CVE-2024-21626

[Maintainer advisory](https://github.com/opencontainers/runc/security/advisories/GHSA-xr7r-f8xq-vfvv). Range: >= 1.0.0-rc93, <= 1.1.11; fixed 1.1.12. Internal file descriptor leak can permit container-to-host traversal/write in specific cwd or exec conditions. Need runtime version and actor path; nonroot image does not substitute for runtime patch.

Recipes: [runtime-patch](detection-playbook.md#runtime-patch), [runtime-user](detection-playbook.md#runtime-user), [namespaces](detection-playbook.md#namespaces).

### A03 — BuildKit: GHSA-9524-c648-7r6j

[Maintainer advisory](https://github.com/moby/buildkit/security/advisories/GHSA-9524-c648-7r6j). Range: <= 0.35.1; fixed 0.35.2. Malicious Git server can misrepresent tag commit identity cached across repositories, affecting identity/checksum verification. Needs same builder with prior malicious build.

Recipes: [cache-trust](detection-playbook.md#cache-trust), [downloads](detection-playbook.md#downloads), [runtime-patch](detection-playbook.md#runtime-patch).

### A04 — BuildKit: GHSA-f2v9-hprr-32q3

[Maintainer advisory](https://github.com/moby/buildkit/security/advisories/GHSA-f2v9-hprr-32q3). Range: <= 0.33.0; fixed 0.33.1. Malicious image can advertise other layer DiffIDs, causing unvalidated cache contents to affect later builds on same builder. Need shared/persistent cache and affected version; no target compromise inferred.

Recipes: [base-tag](detection-playbook.md#base-tag), [cache-trust](detection-playbook.md#cache-trust), [runtime-patch](detection-playbook.md#runtime-patch).

### A05 — BuildKit: GHSA-8xhm-pfx2-vgm2

[Maintainer advisory](https://github.com/moby/buildkit/security/advisories/GHSA-8xhm-pfx2-vgm2). Range: <= 0.35.1; fixed 0.35.2. Malformed build step trace data via mounted tracing socket can panic builder; shared job disruption depends on affected interface and producer.

Recipes: [build-entitlements](detection-playbook.md#build-entitlements), [resources](detection-playbook.md#resources), [runtime-patch](detection-playbook.md#runtime-patch).

### A06 — BuildKit: GHSA-629v-58qm-3gw6

[Maintainer advisory](https://github.com/moby/buildkit/security/advisories/GHSA-629v-58qm-3gw6). Range: <= 0.35.1; fixed 0.35.2. Malicious external frontend LLB mount can panic builder; ordinary Dockerfile unaffected per advisory. Need external frontend path.

Recipes: [build-entitlements](detection-playbook.md#build-entitlements), [remote-compose](detection-playbook.md#remote-compose), [runtime-patch](detection-playbook.md#runtime-patch).

### A07 — BuildKit: GHSA-m3r6-h7wv-7xxv / CVE-2024-23651

[Maintainer advisory](https://github.com/moby/buildkit/security/advisories/GHSA-m3r6-h7wv-7xxv). Range: <= 0.12.4; fixed 0.12.5. Parallel malicious build steps sharing cache mount subpath can race and access builder host files. Need vulnerable builder and malicious build input.

Recipes: [cache-trust](detection-playbook.md#cache-trust), [build-entitlements](detection-playbook.md#build-entitlements), [runtime-patch](detection-playbook.md#runtime-patch).

### A08 — Moby: GHSA-x744-4wpc-v9h2 / CVE-2026-34040

[Maintainer advisory](https://github.com/moby/moby/security/advisories/GHSA-x744-4wpc-v9h2). Range: < 29.3.1; fixed 29.3.1. Incomplete earlier AuthZ plugin fix allows oversized request body to be omitted before authorization. Applies to body-sensitive AuthZ deployments; limit API access and patch.

Recipes: [socket](detection-playbook.md#socket), [runtime-patch](detection-playbook.md#runtime-patch).

## Documentation-derived and synthetic mechanisms

These are not additional historical incidents. Each recipe has an independently searchable signal and contrasting control; source summaries are in [offline sources](offline-sources.md).

| Recipe | Source IDs |
|---|---|
| [base-tag](detection-playbook.md#base-tag) | D01 D02 D11 D08 |
| [stage](detection-playbook.md#stage) | D01 D02 |
| [context](detection-playbook.md#context) | D02 D03 |
| [build-secrets](detection-playbook.md#build-secrets) | D02 D05 D06 D09 |
| [downloads](detection-playbook.md#downloads) | D01 D02 D10 |
| [packages](detection-playbook.md#packages) | D01 D04 |
| [cache-order](detection-playbook.md#cache-order) | D01 D04 D33 |
| [cache-trust](detection-playbook.md#cache-trust) | D04 D06 D07 |
| [build-entitlements](detection-playbook.md#build-entitlements) | D02 D07 D10 |
| [ci-trust](detection-playbook.md#ci-trust) | D07 D08 D10 |
| [attestations](detection-playbook.md#attestations) | D08 D09 D10 |
| [scan](detection-playbook.md#scan) | D27 D28 D29 D30 |
| [runtime-user](detection-playbook.md#runtime-user) | D02 D19 D21 D36 |
| [permissions](detection-playbook.md#permissions) | D02 D19 D24 |
| [entrypoint](detection-playbook.md#entrypoint) | D02 D11 |
| [health](detection-playbook.md#health) | D02 D11 D18 |
| [ports](detection-playbook.md#ports) | D11 D23 |
| [compose-model](detection-playbook.md#compose-model) | D11 D12 D13 D14 D15 |
| [compose-env](detection-playbook.md#compose-env) | D11 D14 D15 |
| [compose-secrets](detection-playbook.md#compose-secrets) | D11 D16 |
| [privileged](detection-playbook.md#privileged) | D11 D19 D21 |
| [socket](detection-playbook.md#socket) | D19 D20 D24 |
| [capabilities](detection-playbook.md#capabilities) | D11 D19 D22 |
| [namespaces](detection-playbook.md#namespaces) | D11 D19 D21 D36 |
| [filesystem](detection-playbook.md#filesystem) | D11 D24 |
| [mounts](detection-playbook.md#mounts) | D11 D24 |
| [networks](detection-playbook.md#networks) | D11 D19 D23 |
| [resources](detection-playbook.md#resources) | D11 D19 D25 |
| [logging](detection-playbook.md#logging) | D11 D25 |
| [startup](detection-playbook.md#startup) | D11 D18 |
| [restart](detection-playbook.md#restart) | D11 D18 |
| [data](detection-playbook.md#data) | D11 D24 |
| [php-fpm](detection-playbook.md#php-fpm) | D31 D23 |
| [composer](detection-playbook.md#composer) | D32 D05 |
| [node](detection-playbook.md#node) | D01 D33 D05 |
| [vue](detection-playbook.md#vue) | D34 D01 |
| [flutter](detection-playbook.md#flutter) | D35 D05 |
| [platform](detection-playbook.md#platform) | D02 D07 |
| [runtime-patch](detection-playbook.md#runtime-patch) | D07 D19 |
| [remote-compose](detection-playbook.md#remote-compose) | D11 D15 |
