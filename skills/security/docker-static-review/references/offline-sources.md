# Offline source notes

Reviewed 2026-12-20. Original summaries of relevant documentation sections and search excerpts; not a full-page or tool/version audit. URLs support optional verification when material details differ. Operational use is offline. Advisory notes and limitations are in [case index](case-discovery-index.md).

## D01 — Building best practices

- Publisher: Docker; [source](https://docs.docker.com/build/building/best-practices/)
- Consulted scope: Stages, image selection and updating, cache, apt, USER, COPY, EXPOSE
- Operational summary: Build from maintained scoped bases, separate build and runtime where useful, rebuild deliberately. A digest fixes selected bytes but requires refresh; a tag is mutable. Debian apt update/install belong in one instruction, then remove package lists from the resulting layer. EXPOSE documents port intent, does not publish. Avoid unnecessary runtime packages; use unprivileged user where compatible. These are engineering guidelines, not proof of compromise.

## D02 — Dockerfile reference

- Publisher: Docker; [source](https://docs.docker.com/reference/dockerfile/)
- Consulted scope: FROM, ARG/ENV, RUN mounts, COPY/ADD, ONBUILD, USER, CMD/ENTRYPOINT, HEALTHCHECK, STOPSIGNAL
- Operational summary: Each FROM starts a stage using its chosen base; inherited USER/config and later overrides matter. ARG is build-scoped, not automatically runtime ENV, but may be in history/provenance or persisted by commands. ENV persists in image config. COPY --chown/--chmod set metadata on supported Linux builds; COPY --from can select external image/context. ADD offers additional source/extraction behavior. Shell and exec forms have different argument and signal semantics. ONBUILD runs in downstream builds; healthcheck is an image instruction subject to runtime override. Check parser/frontend and OS support.

## D03 — Build context

- Publisher: Docker; [source](https://docs.docker.com/build/concepts/context/)
- Consulted scope: Context types and .dockerignore
- Operational summary: Context root comes from build invocation, not Dockerfile directory. Ignore patterns filter files sent to builder; Dockerfile-specific ignore file takes precedence for that Dockerfile. Named and Git/remote contexts introduce additional sources. A secret excluded from final COPY can still reach a remote builder if not excluded from context. Examine negation and path order; do not assume gitignore applies.

## D04 — Optimize cache usage in builds

- Publisher: Docker; [source](https://docs.docker.com/build/cache/optimize/)
- Consulted scope: Ordering layers, small context, bind/cache mounts
- Operational summary: A changed input invalidates dependent cache steps; stable manifests before frequently edited source can reduce installation work. Build cache mounts persist data between invocations, separate from ordinary layer outputs. Cache reuse does not make input trusted or guarantee freshness; cache directories, ownership and concurrent access depend on package tool.

## D05 — Build secrets

- Publisher: Docker; [source](https://docs.docker.com/build/building/secrets/)
- Consulted scope: Secret, SSH, preflight Git authentication mounts
- Operational summary: Secret and SSH mounts expose selected material during build instructions rather than copying the input to an ordinary image layer. Commands with access can still print, copy or send it; inspect trust boundary. Avoid secret ARG/ENV, generated credential files, and exposing secrets to untrusted build code. SSH forwarding is a separate access grant.

## D06 — Cache storage backends

- Publisher: Docker; [source](https://docs.docker.com/build/cache/backends/)
- Consulted scope: Remote cache import/export, backend support, secret warning
- Operational summary: Builder cache can be exported to other locations and imported by later builds. Backend support depends on driver and image store. Keep readers/writers and trust scope explicit; an exported cache may contain intermediate layers (depending on mode) and accidental credential artifacts. Dedicated secret mounts avoid ordinary persistence only if consumers do not persist data.

## D07 — Buildx build reference

- Publisher: Docker; [source](https://docs.docker.com/reference/cli/docker/buildx/build/)
- Consulted scope: Extra entitlements, build outputs
- Operational summary: Host networking, unsandboxed build execution and device access are privileged capabilities; some must be permitted by daemon and invocation. Trace Dockerfile, Compose build definition and actual CI options. Do not equate an entitlement in a builder config with use by every build. Build commands may load third-party frontend or remote inputs.

## D08 — Build attestations and provenance

- Publisher: Docker; [source](https://docs.docker.com/build/metadata/attestations/)
- Consulted scope: SBOM and build provenance
- Operational summary: SBOM describes artifacts/components; provenance describes inputs and build process. Attestations can be attached to image manifests and used by policies; presence is not independent verification. Build platform/output configuration affects attachment and visibility. Read matching digest for the deployed platform.

## D09 — Provenance attestations

- Publisher: Docker; [source](https://docs.docker.com/build/metadata/attestations/slsa-provenance/)
- Consulted scope: min/max modes
- Operational summary: Minimal mode omits build argument values and richer metadata; maximal mode can disclose more details including argument values and build definition. Do not use any mode as a substitute for keeping secrets out of build arguments. Verify producer, subject digest, expected predicate and enforcement independently.

## D10 — Validating build inputs with policies

- Publisher: Docker; [source](https://docs.docker.com/build/policies/)
- Consulted scope: Rego build input policies and requirements
- Operational summary: Policy checks can constrain digests, signatures, attestations and remote source integrity. Feature/version requirements apply; current documentation describes Buildx 0.31+ (verify installed version and status). Policy file alone is not evidence the actual build uses it. Treat optional controls as configuration, not universal requirements.

## D11 — Compose file specification

- Publisher: Docker; [source](https://compose-spec.github.io/compose-spec/spec.html)
- Consulted scope: Services, permissions, limits, volumes, networks, profiles, merge
- Operational summary: Compose model has service overrides for user, command, entrypoint, privileges, capability sets, namespace modes, mounted sources, published ports and read-only rootfs. Resource attributes can vary across implementations and may need consistency with deploy constraints. A service name or healthcheck does not guarantee isolation or readiness. Confirm target implementation and platform.

## D12 — Merge Compose files

- Publisher: Docker; [source](https://docs.docker.com/compose/how-tos/multiple-compose-files/merge/)
- Consulted scope: Order, paths, overrides
- Operational summary: The invoked files and their order determine the effective model; conventional override is included by default. Relative paths in multi-file merge normally follow base file directory. Some sequences append or merge by keys rather than replacing; inspect actual model. Includes/extends have additional semantics.

## D13 — Compose merge reference

- Publisher: Docker; [source](https://docs.docker.com/reference/compose-file/merge/)
- Consulted scope: Unique resources and reset/override tags
- Operational summary: Ports, volumes, secrets and configs have special uniqueness/merge keys. Replacing a service field can leave old published ports or mounts; reset and override tags can remove/replace values when supported. Review implementation version (override support is versioned) and deployment command. Never assume a YAML overlay removes a list.

## D14 — Environment variables precedence

- Publisher: Docker; [source](https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/)
- Consulted scope: Runtime environment precedence
- Operational summary: Separate model interpolation sources from container environment. Explicit run overrides, interpolated values, environment entries, env_file and inherited image ENV have precedence; exact environment and command matter. An .env file used only for substitution is not automatically injected into service. A missing value or insecure default depends on effective model.

## D15 — docker compose config

- Publisher: Docker; [source](https://docs.docker.com/reference/cli/docker/compose/config/)
- Consulted scope: Canonical configuration, no-interpolate/no-env-resolution/quiet
- Operational summary: Can merge and resolve model, expand short forms and validate; output can expose env values and remote resolution can have effects. Options exist to suppress resolution/printing but are version-dependent and not a sandbox. Only consider preflighted trusted, strictly local files with supplied sanitized variables and patched tool, after explicit permission; otherwise reason manually. See advisory A01.

## D16 — Manage secrets securely in Docker Compose

- Publisher: Docker; [source](https://docs.docker.com/compose/how-tos/use-secrets/)
- Consulted scope: Per-service grants, runtime/build separation
- Operational summary: Declare a secret source and explicitly grant each service. Runtime file access does not automatically make application consume the file; inspect _FILE support or custom reader. Local Compose secrets are not a guarantee of encrypted storage; file or environment source and host readers remain relevant. Build secrets are separate.

## D17 — Use Compose in production

- Publisher: Docker; [source](https://docs.docker.com/compose/how-tos/production/)
- Consulted scope: Production overrides
- Operational summary: Production may require immutable application code, changed ports, settings, restart behavior and separate overlay. Check actual deployment rather than naming a compose file prod. Development volume mounts and debugging need contextual judgment; production Compose is valid for appropriately scoped deployments.

## D18 — Control startup and shutdown order in Compose

- Publisher: Docker; [source](https://docs.docker.com/compose/how-tos/startup-order/)
- Consulted scope: depends_on health and restart semantics
- Operational summary: Basic dependency order is not readiness. Long form service_healthy waits for dependency health at startup, service_completed_successfully for one-shot jobs; application still needs reconnect/retry. Dependency restart flag concerns explicit Compose operations, not a universal restart supervisor.

## D19 — Engine security and daemon access

- Publisher: Docker; [source](https://docs.docker.com/engine/security/)
- Consulted scope: Daemon boundary, namespaces, capabilities
- Operational summary: A daemon controlling host mounts and privileged containers is powerful, particularly rootful. Only trusted principals should control API. Container root is not necessarily host root; namespace mapping, caps, LSM and kernel/runtime defects matter. Do not infer direct access merely from a filename or API reference.

## D20 — Protect the Docker daemon socket

- Publisher: Docker; [source](https://docs.docker.com/engine/security/protect-access/)
- Consulted scope: Unix socket, SSH, TLS
- Operational summary: Remote daemon credentials grant access determined by daemon authorization. TLS/SSH protect connection/authentication, not narrow per-method authorization by themselves. A read-only filesystem mount of a Unix socket does not make requests sent through the socket read-only. Determine actual daemon identity and access policy.

## D21 — Rootless mode

- Publisher: Docker; [source](https://docs.docker.com/engine/security/rootless/)
- Consulted scope: Rootless daemon and container, prerequisites
- Operational summary: Rootless daemon and containers run in user namespaces as non-root host users, unlike rootful daemon with userns-remap. Still protect accessible host-user resources. Version, cgroups and host setup can constrain feature support. A Dockerfile USER is not rootless daemon configuration.

## D22 — Seccomp security profiles

- Publisher: Docker; [source](https://docs.docker.com/engine/security/seccomp/)
- Consulted scope: Default allowlist and custom profiles
- Operational summary: On supported Linux hosts the default profile restricts system calls; unconfined removes that protection. Capability dropping and apparmor/SELinux are separate controls. Check actual platform and overrides; do not require a custom profile if effective default is appropriate.

## D23 — Port publishing and mapping

- Publisher: Docker; [source](https://docs.docker.com/engine/network/port-publishing/)
- Consulted scope: Host binding, bridge and routing
- Operational summary: A published port without explicit address normally binds broad host addresses; EXPOSE is not publish. Loopback bind reduces external interface exposure but Engine versions before 28.0.0 had same-L2 reachability caveat described in docs; firewall/gateway/direct routing/IPv6 matter. Shared network permits internal access. Establish actual listener and reach before declaring public exposure.

## D24 — Bind mounts

- Publisher: Docker; [source](https://docs.docker.com/engine/storage/bind-mounts/)
- Consulted scope: Host writes, obscured image contents
- Operational summary: Bind mount maps host path and can obscure files already present in image. Writes can alter host data when allowed; read-only reduces ordinary writes but account for recursive mounts/platform/version and API sockets separately. Named volumes differ from host bind; persistence/ACL and owners still matter.

## D25 — Configure logging drivers

- Publisher: Docker; [source](https://docs.docker.com/engine/logging/configure/)
- Consulted scope: json-file default, local driver rotation
- Operational summary: Default json-file logging has no rotation unless configured; verbose long-running services can consume host disk. local driver rotates by default. Effective daemon defaults or service settings determine behavior, and changes apply to newly created containers rather than existing automatically. Remote driver availability and blocking/drop choices matter.

## D26 — Docker Security Cheat Sheet

- Publisher: OWASP; [source](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)
- Consulted scope: Host updates, root, socket, caps, isolation, limits, scan
- Operational summary: Defense-in-depth guidance: maintain kernel/runtime, avoid broad daemon access, minimize service user and capabilities, restrict filesystems, network and resources, handle secrets and scan artifacts. Recommendations are starting points, not proof every violation is exploitable. Context, documented need and actual controls matter.

## D27 — Hadolint README

- Publisher: Hadolint maintainers; [source](https://github.com/hadolint/hadolint)
- Consulted scope: Dockerfile and shell rules; config, rule IDs
- Operational summary: Local Dockerfile linter plus shell checks; DL3002 last user, DL3007 latest, DL3008 package pins, DL3009 apt lists. Rule config and suppressions change results; does not decide inherited image config, effective Compose graph or whether a specific weakness is reachable. Version not pinned here; use available trusted version and record it.

## D28 — Configuration scanning

- Publisher: Aqua Security / Trivy; [source](https://trivy.dev/docs/latest/guide/scanner/misconfiguration/config/config/)
- Consulted scope: Dockerfile misconfiguration scanner
- Operational summary: Config scanner can select Dockerfile policy coverage via misconfig-scanners option; policy source, cache and version affect results. Image vulnerability scan is a distinct operation requiring actual image/package metadata and database. Do not auto-download policies or scan live systems in this skill. No assumption of Compose support from Dockerfile support.

## D29 — Dockerfile configuration scanning

- Publisher: Checkov maintainers; [source](https://www.checkov.io/7.Scan%20Examples/Dockerfile.html)
- Consulted scope: Dockerfile framework
- Operational summary: Static policy runner supports Dockerfile checks (user, healthcheck, exposed SSH port). Missing healthcheck or exposed port directive can be conditional quality advice, not security proof. Existing report useful as leads; verify policy version, scope and suppressions; Compose support not inferred.

## D30 — Checking your build configuration

- Publisher: Docker; [source](https://docs.docker.com/build/checks/)
- Consulted scope: Build checks and JSONArgsRecommended
- Operational summary: Checks identify Dockerfile configuration issues without normal build execution when supported; tool frontend/input resolution can still access remote material. No default invocation on untrusted project. Use supplied results or separately authorized trusted local analysis; distinguish warnings, errors and actual build success.

## D31 — PHP FPM variant

- Publisher: Docker Official Images; [source](https://github.com/docker-library/docs/blob/master/php/variant-fpm.md)
- Consulted scope: FPM private network
- Operational summary: FPM speaks FastCGI, intended behind an appropriate HTTP proxy, not a public untrusted protocol endpoint. Check whether 9000 is explicitly published/accessible, actual network and proxy directives. FPM can start master with a different identity than workers; inspect both before claiming root execution.

## D32 — CLI install command

- Publisher: Composer; [source](https://getcomposer.org/doc/03-cli.md)
- Consulted scope: install, lock, no-dev, no-interaction
- Operational summary: install uses locked versions when composer.lock is present; no-dev excludes development packages and dev autoload rules. Composer scripts and plugins are distinct execution mechanisms, so review application-specific build order, allow-plugins and credentials. Do not run installer during review.

## D33 — npm ci

- Publisher: npm; [source](https://docs.npmjs.com/cli/commands/npm-ci/)
- Consulted scope: clean install and omit
- Operational summary: ci requires lock and rejects manifest mismatch instead of updating lock. Omit dev leaves entries in lock resolution but excludes them from installed tree; build tools often need dev dependencies in builder. Runtime dependency pruning must preserve required SSR/native addons and platform/libc compatibility.

## D34 — Env variables and modes

- Publisher: Vite; [source](https://vite.dev/guide/env-and-mode.html)
- Consulted scope: VITE_ and client bundles
- Operational summary: Prefixed public variables can become part of bundled client code; secret injection at build may ship them even if runtime container is non-root. Check effective envPrefix, mode, plugins and produced output. Public API base URL is not secret by name alone.

## D35 — Build and release a web app

- Publisher: Flutter; [source](https://docs.flutter.dev/deployment/web)
- Consulted scope: Release bundle, web cache and deployment
- Operational summary: Flutter web deployment consumes release artifacts under build/web; distinguish SDK/Android build container and served web artifacts. Cache controls and service-worker/client lifecycle affect rollout; do not ship SDK/compiler if not needed by runtime. Client-delivered config cannot be private.

## D36 — Isolate containers with a user namespace

- Publisher: Docker; [source](https://docs.docker.com/engine/security/userns-remap/)
- Consulted scope: UID mapping, daemon distinction
- Operational summary: With userns-remap container IDs map to subordinate host IDs while daemon remains rootful. Host mount ownership and compatibility need consideration; do not confuse mapped root with true rootless daemon or claim complete isolation.
