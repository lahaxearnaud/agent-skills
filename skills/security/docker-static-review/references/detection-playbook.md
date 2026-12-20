# Detection playbook — Docker

Synthetic fragments are intentionally incomplete; placeholders are not executable configurations. Search candidates, not verdicts. Start with file inventory; expand alternate names and ignored config selectively without exposing credentials. The command scope below excludes common generated trees, not a guarantee of full coverage. Prefer filename-only hits; narrow to selected paths, use `rg -n -o -i 'TERM' path/to/file` to show just matched tokens. Never dump env values, secret files or full CI logs. Read surrounding context carefully. Shell snippets use Rust-regex-compatible rg. Search from both boundaries and sensitive sinks; trace multi-line values, anchors, scripts, generated/inherited config and actual invocation manually.

```bash
rg --files --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' | rg -i 'dockerfile|containerfile|dockerignore|compose|\.ya?ml$|\.sh$|\.conf$|lock$|bake|\.env'
```

Search targeted files first in large repositories; generic terms can match application code and docs. If a relevant ignored path is known, inspect that exact path rather than recursively collecting secrets. For missing/negative controls (no USER, no ignore, no limit), inventory each applicable effective object and verify absence after inheritance; grep cannot prove absence. See [local sources](offline-sources.md) for source identifiers.

## High-signal triage (optional)

After inventory, restrict to relevant configuration paths. These more selective searches prioritize common high-risk leads and print matched tokens only. They are not exhaustive; multiline/short-form/variable-driven config still needs the recipes below. Replace example paths with actual files discovered; use `rg -l` instead when matched text is sensitive.

```bash
rg -n -o -i -- 'privileged:\s*true|seccomp:unconfined|apparmor:unconfined|SYS_ADMIN|docker\.sock|containerd\.sock|network_mode:\s*host|pid:\s*host' compose.yml compose.prod.yml
rg -n -o -i -- '^\s*(ARG|ENV)\s+[A-Z0-9_]*(TOKEN|PASSWORD|SECRET|KEY)|--build-arg|--mount=type=(secret|ssh)' Dockerfile
rg -n -o -i -- 'curl\b|wget\b|\|\s*(ba)?sh\b|--security=insecure|--network=host' Dockerfile
rg -n -o -i -- 'pull_request_target|build-push-action|--push|cache-from|cache-to|id-token:\s*write' .github/workflows
```

### base-tag

**Image identity and freshness**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*(FROM|image:)\s+|pull_policy:' .
```

**Suspicious fragment (candidate):**
```text
FROM php:latest
```

**Contrast / control to verify:**
```text
FROM php:8.4-fpm@sha256:<reviewed-digest>
```

**Deep trace and decision:** Resolve ARG, registry, tag, digest/index and platform; check approved publisher, update automation and supported releases. Digest pins identity, not current security; floating tag is reproducibility risk, not proof of compromise. Sources: D01, D02, D11, D08.

### stage

**Effective stage and copied artifacts**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*FROM\s|--from=|target:|ONBUILD' .
```

**Suspicious fragment (candidate):**
```text
COPY --from=builder / /
```

**Contrast / control to verify:**
```text
COPY --from=builder /app/dist /srv/www
```

**Deep trace and decision:** Follow selected target from Compose/CI, aliases, parent stages, external images, ONBUILD and inherited config. A root build stage absent from final image is not root runtime; copied whole filesystem can reintroduce tools/secrets. Sources: D01, D02.

### context

**Build context and ignored files**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*(COPY|ADD)\s|context:|additional_contexts:|dockerignore' .
```

**Suspicious fragment (candidate):**
```text
COPY . /app
```

**Contrast / control to verify:**
```text
COPY composer.json composer.lock /app/
```

**Deep trace and decision:** Identify context root, Dockerfile-specific ignore precedence and negation, named context, tracked/untracked local files, symlinks and remote contexts. Verify ignore rules actually exclude credentials and local outputs; do not assume gitignore applies. Sources: D02, D03.

### build-secrets

**Secrets in layers, arguments and metadata**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*(ARG|ENV|COPY|ADD)\s|--build-arg|--mount=type=secret|--mount=type=ssh' .
```

**Suspicious fragment (candidate):**
```text
ARG PRIVATE_TOKEN
RUN echo "$PRIVATE_TOKEN" > /tmp/creds
```

**Contrast / control to verify:**
```text
RUN --mount=type=secret,id=repo_token,required=true fetch-private-artifact
```

**Deep trace and decision:** Trace origin, expansion, history/provenance, exported cache, logs, intermediate stages and copied output. Later deletion cannot erase prior layers; mount does not protect bytes copied or printed by consuming command. Sources: D02, D05, D06, D09.

### downloads

**Unverified remote content and scripts**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'curl\s|wget\s|^\s*ADD\s+https?://|sha256sum|gpg\s' .
```

**Suspicious fragment (candidate):**
```text
RUN curl -fsSL https://example.invalid/install.sh | sh
```

**Contrast / control to verify:**
```text
RUN curl -fsSLo /tmp/tool https://example.invalid/tool && sha256sum -c /tmp/trusted.sha256
```

**Deep trace and decision:** Trace redirect, URL/ARG, trust anchor of expected digest/signature and failure chain before execution. HTTPS is transport, not artifact authorization; a checksum from same untrusted response is insufficient. Sources: D01, D02, D10.

### packages

**OS dependencies and image hygiene**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'apt(-get)?\s|apk\s+add|dnf\s|yum\s|--no-install-recommends' .
```

**Suspicious fragment (candidate):**
```text
RUN apt-get update
RUN apt-get install -y gcc
```

**Contrast / control to verify:**
```text
RUN apt-get update && apt-get install -y --no-install-recommends libpq5 && rm -rf /var/lib/apt/lists/*
```

**Deep trace and decision:** Check cache invalidation, package necessity, build/runtime split, repository authenticity and refresh policy. Pinning every transitive OS package can prevent updates; treat bloat as quality unless exposure established. Sources: D01, D04.

### cache-order

**Build cache invalidation**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*COPY\s|npm\s+(ci|install)|composer\s+install|flutter\s+pub\s+get' .
```

**Suspicious fragment (candidate):**
```text
COPY . /app
RUN npm ci
```

**Contrast / control to verify:**
```text
COPY package.json package-lock.json ./
RUN npm ci
COPY src/ src/
```

**Deep trace and decision:** Check workspace manifests, patches, scripts, lockfiles, generated inputs and cache keys. Copying manifest first is valid only if all dependency inputs included; excessive invalidation is performance. Sources: D01, D04, D33.

### cache-trust

**Shared or exported build caches**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '(?:--mount=type=cache|cache[-_]from|cache[-_]to|sharing=|mode=max)' .
```

**Suspicious fragment (candidate):**
```text
cache-from: type=registry,ref=registry.example/common:cache
```

**Contrast / control to verify:**
```text
cache-from: type=registry,ref=registry.example/protected-app:cache
```

**Deep trace and decision:** Map writer versus reader, PR/fork isolation, namespaces, builder versions, export mode and credentials. Cache IDs and sharing=locked are not security authorization. Check reused material and secrets retained in intermediate data. Sources: D04, D06, D07.

### build-entitlements

**Privileged build and frontend**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*#\s*syntax=|--allow|entitlements:|security=insecure|network=host|privileged:' .
```

**Suspicious fragment (candidate):**
```text
RUN --security=insecure make
```

**Contrast / control to verify:**
```text
RUN make
```

**Deep trace and decision:** Trace frontend reference, BuildKit daemon allow flags and request flags, target reachability, build runner, device/host network/SSH mounts. Runtime Compose privileged is separate from build privilege. Sources: D02, D07, D10.

### ci-trust

**CI build and release identity**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'docker\s+(build|buildx|push)|build-push-action|pull_request_target|--push|--target' .
```

**Suspicious fragment (candidate):**
```text
uses: docker/build-push-action@main
```

**Contrast / control to verify:**
```text
uses: docker/build-push-action@<reviewed-commit-sha>
```

**Deep trace and decision:** Review checkout ref vs trigger, contributor influence over Dockerfile/args, build secrets, cache, job permissions, auth and deploy gates. A pinned action alone cannot establish trustworthy build. Sources: D07, D08, D10.

### attestations

**SBOM, provenance and verification**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'sbom:|provenance:|--attest|--provenance|--sbom|cosign|attestation' .
```

**Suspicious fragment (candidate):**
```text
provenance: false
```

**Contrast / control to verify:**
```text
provenance: mode=min
sbom: true
```

**Deep trace and decision:** Inspect producer, platform/index subject digest, signing/verification policy and enforcement before deploy, plus metadata sensitivity (mode=max can expose build arguments). An SBOM is inventory, not pass/fail; missing attestation is usually assurance gap. Sources: D08, D09, D10.

### scan

**Image and configuration scanning**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'trivy|grype|hadolint|checkov|docker\s+scout|continue-on-error|exit-code' .
```

**Suspicious fragment (candidate):**
```text
run: trivy image --exit-code 0 app:latest
```

**Contrast / control to verify:**
```text
run: trivy image --exit-code 1 --severity HIGH,CRITICAL registry.example/app@sha256:<digest>
```

**Deep trace and decision:** Check scanner version, DB freshness, target final platform digest, package attribution, exemptions and failure policy; compare published evidence, not infer CVE from tag. Config lints and SCA cover different things. Sources: D27, D28, D29, D30.

### runtime-user

**Effective runtime identity**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*USER\s|^\s*user:|runuser|gosu|su-exec' .
```

**Suspicious fragment (candidate):**
```text
USER root
```

**Contrast / control to verify:**
```text
USER 10001:10001
```

**Deep trace and decision:** Trace inherited default, build vs final stage, Compose override, entrypoint privilege drops, FPM master/worker and host mapping. Require root only if justified; distinguish process root from host root. Sources: D02, D19, D21, D36.

### permissions

**Ownership, writable code and setuid**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'chmod\s+(-R\s+)?(777|[+]?s)|--chmod=|--chown=|chown\s' .
```

**Suspicious fragment (candidate):**
```text
RUN chmod -R 777 /app
```

**Contrast / control to verify:**
```text
COPY --chown=0:0 --chmod=0555 app /app/app
```

**Deep trace and decision:** Trace UID/GID, file modes, writable parent directories, bind shadowing, application write paths, and executable content consumed by another identity. Root-owned readable code and minimal writable data dirs; 777 on tmp differs from writable startup code. Sources: D02, D19, D24.

### entrypoint

**Signals and PID 1**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*(ENTRYPOINT|CMD)\s|^\s*entrypoint:|^\s*command:|\bexec\b|init:' .
```

**Suspicious fragment (candidate):**
```text
ENTRYPOINT php-fpm
```

**Contrast / control to verify:**
```text
ENTRYPOINT ["php-fpm", "-F"]
```

**Deep trace and decision:** Identify actual argv, shell vs exec form, wrappers and exec, daemonization, reaping, stop_signal/grace_period and worker handling. Shell can be deliberate if exec forwards; service name alone does not ensure graceful shutdown. Sources: D02, D11.

### health

**Readiness and health checks**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'HEALTHCHECK|healthcheck:|test:|start_period:|timeout:|retries:|service_healthy' .
```

**Suspicious fragment (candidate):**
```text
test: ["CMD-SHELL", "exit 0"]
```

**Contrast / control to verify:**
```text
test: ["CMD", "app-healthcheck"]
```

**Deep trace and decision:** Read probe implementation, timeout, dependency checks and side effects; distinguish liveness from readiness, health from restart. Missing healthcheck may be provided by external orchestrator. Sources: D02, D11, D18.

### ports

**Published interfaces and service reachability**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '^\s*ports:|^\s*expose:|^\s*EXPOSE\s|[0-9]{2,5}:[0-9]{2,5}' .
```

**Suspicious fragment (candidate):**
```text
ports: ["5432:5432"]
```

**Contrast / control to verify:**
```text
ports: ["127.0.0.1:8080:8080"]
```

**Deep trace and decision:** Resolve IP/interface, mapping, service binding, firewall, proxy, host mode, IPv6 and daemon version; EXPOSE/expose alone do not publish. Loopback may still be reachable by other host processes; don't claim Internet access without evidence. Sources: D11, D23.

### compose-model

**Effective Compose model and profiles**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'include:|extends:|profiles:|!reset|!override|COMPOSE_FILE|docker compose.*-f|<<:' .
```

**Suspicious fragment (candidate):**
```text
docker compose -f compose.yml -f compose.prod.yml up
```

**Contrast / control to verify:**
```text
docker compose -f compose.prod.yml --profile app up
```

**Deep trace and decision:** Resolve exact invocation, order, merge semantics, anchors, profile activation, relative paths and overrides. Volume target, ports uniqueness, command/entrypoint replacement differ from generic YAML. Unavailable includes or variables imply uncertainty. Sources: D11, D12, D13, D14, D15.

### compose-env

**Environment interpolation and overrides**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'env_file:|environment:|\$\{[^}]+\}|--env-file' .
```

**Suspicious fragment (candidate):**
```text
environment:
  APP_ENV: ${APP_ENV:-dev}
```

**Contrast / control to verify:**
```text
environment:
  APP_ENV: ${APP_ENV:?required}
```

**Deep trace and decision:** Separate CLI interpolation sources from container environment precedence; use actual invocation, shell and env files, never print secrets. Required value is not validation; APP_ENV default dev not necessarily deployed. Sources: D11, D14, D15.

### compose-secrets

**Runtime secret distribution**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'secrets:|env_file:|PASSWORD|TOKEN|API_KEY|_FILE' .
```

**Suspicious fragment (candidate):**
```text
environment:
  POSTGRES_PASSWORD: example-not-a-real-secret
```

**Contrast / control to verify:**
```text
secrets: [db_password]
environment:
  POSTGRES_PASSWORD_FILE: /run/secrets/db_password
```

**Deep trace and decision:** Trace actual value provenance, service grants, access modes, application support for _FILE, file backend and logs. Standalone Compose file-backed secrets are not Swarm encrypted-at-rest; environment references aren't necessarily leaks if scoped and protected. Sources: D11, D16.

### privileged

**Runtime privileged mode and devices**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'privileged:|devices:|device_cgroup_rules:|gpus:' .
```

**Suspicious fragment (candidate):**
```text
privileged: true
```

**Contrast / control to verify:**
```text
privileged: false
```

**Deep trace and decision:** Check actual service, device access, capabilities, host mounts, user namespace and required workload. Privileged drastically relaxes isolation; host impact depends on user influence and platform. Sources: D11, D19, D21.

### socket

**Daemon and control sockets**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'docker\.sock|containerd\.sock|DOCKER_HOST|2375|2376|podman\.sock' .
```

**Suspicious fragment (candidate):**
```text
- /var/run/docker.sock:/var/run/docker.sock:ro
```

**Contrast / control to verify:**
```text
- /run/app/status.sock:/run/app/status.sock:ro
```

**Deep trace and decision:** Read-only mount does not make protocol read-only. Determine daemon root/rootless, API authentication/authorization, proxy allowed methods, caller identity, network route and trust. Treat equivalent socket paths and remote API similarly. Sources: D19, D20, D24.

### capabilities

**Capabilities and security options**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'cap_add:|cap_drop:|SYS_ADMIN|NET_ADMIN|security_opt:|seccomp|apparmor|no-new-privileges' .
```

**Suspicious fragment (candidate):**
```text
cap_add: [SYS_ADMIN]
security_opt: [seccomp:unconfined]
```

**Contrast / control to verify:**
```text
cap_drop: [ALL]
security_opt: [no-new-privileges:true]
```

**Deep trace and decision:** Check required capabilities, effective default and requested options, LSM/profile availability, nonroot and no_new_privs. Do not prescribe dropping capabilities without testing service needs; no-new-privileges doesn't revoke existing privilege. Sources: D11, D19, D22.

### namespaces

**Host namespace sharing**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'network_mode:|pid:|ipc:|userns_mode:|cgroup:|uts:' .
```

**Suspicious fragment (candidate):**
```text
pid: host
network_mode: host
```

**Contrast / control to verify:**
```text
networks: [backend]
```

**Deep trace and decision:** Trace host/container sharing, namespace owner and role; host networking semantics vary by environment, port mapping isn't valid with host mode. Rootless/userns reduce some risks but aren't blanket containment. Sources: D11, D19, D21, D36.

### filesystem

**Read-only root and writable locations**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'read_only:|tmpfs:|volumes:|/tmp|/var/run' .
```

**Suspicious fragment (candidate):**
```text
read_only: false
```

**Contrast / control to verify:**
```text
read_only: true
tmpfs: [/tmp]
```

**Deep trace and decision:** Map actual writes, mounts overriding root, tmpfs permissions/size, runtime sockets, FPM/Nginx caches. Read-only root doesn't make named/bind volumes read-only or prevent network exfiltration. Sources: D11, D24.

### mounts

**Host bind mounts and persistence**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'volumes:|type:\s*bind|source:|/etc/|/proc/|/sys/|/var/lib/docker|:\s*rw' .
```

**Suspicious fragment (candidate):**
```text
- /:/host:rw
```

**Contrast / control to verify:**
```text
- ./config:/etc/app:ro
```

**Deep trace and decision:** Resolve source, target, type, host path/ownership, propagation, recursive read-only behavior, write and consumption paths. Host directory shadowing defeats image ownership or code protections; read-only can still expose credentials. Sources: D11, D24.

### networks

**Network segmentation and unintended services**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'networks:|internal:|external:|network_mode:|aliases:' .
```

**Suspicious fragment (candidate):**
```text
networks: [shared-public, backend]
```

**Contrast / control to verify:**
```text
networks: [backend]
```

**Deep trace and decision:** Map shared and external networks, inbound/outbound, reverse proxy, compromised peer and app auth; internal network is not complete egress policy for multi-homed service. Never assume service-to-service traffic trusted. Sources: D11, D19, D23.

### resources

**CPU, memory, process and disk limits**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'mem_limit:|memswap_limit:|cpus:|pids_limit:|ulimits:|resources:|shm_size:|tmpfs:' .
```

**Suspicious fragment (candidate):**
```text
mem_limit: 0
```

**Contrast / control to verify:**
```text
mem_limit: 512m
pids_limit: 128
```

**Deep trace and decision:** Check actual implementation/version and effective limits (including deploy support), app worker/cache budgets, restart storms and log/disk retention. Missing hard limit is availability risk conditioned on workload/host; avoid arbitrary caps. Sources: D11, D19, D25.

### logging

**Log retention and sensitive data**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'logging:|max-size|max-file|json-file|local\b|LOG_LEVEL|APP_DEBUG' .
```

**Suspicious fragment (candidate):**
```text
logging:
  driver: json-file
```

**Contrast / control to verify:**
```text
logging:
  driver: local
```

**Deep trace and decision:** Check daemon defaults, options, external collectors and log rotation; json-file can be bounded. Trace request/secret logging and access; no raw sensitive values in report. Sources: D11, D25.

### startup

**Dependency order and retry**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'depends_on:|condition:|service_started|service_healthy|service_completed_successfully' .
```

**Suspicious fragment (candidate):**
```text
depends_on:
  - db
```

**Contrast / control to verify:**
```text
depends_on:
  db:
    condition: service_healthy
```

**Deep trace and decision:** Short syntax orders startup, not readiness. Check health semantics, migrations job success, retries/backoff and external failures; depends_on restart not same as container restart policy. Sources: D11, D18.

### restart

**Restart policy and shutdown**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'restart:|stop_grace_period:|stop_signal:|restart_policy:' .
```

**Suspicious fragment (candidate):**
```text
restart: always
```

**Contrast / control to verify:**
```text
restart: on-failure:5
```

**Deep trace and decision:** Trace service vs one-shot jobs, failure modes, bounded retries, grace period and volume flush. Always may be appropriate for long-running service; do not claim auto-restart fixes unhealthy or failed dependencies. Sources: D11, D18.

### data

**Database/cache persistence and lifecycle**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'postgres|redis|/var/lib/postgresql|/data|appendonly|save\s|volumes:' .
```

**Suspicious fragment (candidate):**
```text
image: postgres:17
```

**Contrast / control to verify:**
```text
volumes:
  - pgdata:/var/lib/postgresql/data
```

**Deep trace and decision:** Check image-specific version-specific data path, volume mapping, durable requirements, backup/restore access, data migration and Redis eviction/persistence. Ephemeral cache may be intentional; a volume is not backup. Sources: D11, D24.

### php-fpm

**PHP-FPM/Symfony runtime boundary**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'php-fpm|fastcgi_pass|SCRIPT_FILENAME|APP_DEBUG|APP_ENV|clear_env|listen\s*=|9000' .
```

**Suspicious fragment (candidate):**
```text
ports: ["9000:9000"]
```

**Contrast / control to verify:**
```text
fastcgi_pass php:9000;
```

**Deep trace and decision:** Trace FPM reachable clients, FastCGI routing/script mapping, Nginx root public/, worker UID, production config, opcache, writable var/cache/log and secret delivery. Exposed FastCGI is not HTTP authentication. Sources: D31, D23.

### composer

**Composer build graph and credentials**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'composer\s+(install|update)|COMPOSER_AUTH|COMPOSER_ALLOW_SUPERUSER|--no-dev|--ignore-platform-reqs' .
```

**Suspicious fragment (candidate):**
```text
RUN composer update --ignore-platform-reqs
```

**Contrast / control to verify:**
```text
RUN composer install --no-dev --no-interaction --prefer-dist
```

**Deep trace and decision:** Check locked inputs, actual platform/ext, plugins/scripts and cache/secrets; composer install can execute code. Ensure generated autoload/Symfony cache and runtime PHP match; no-dev alone isn't trust control. Sources: D32, D05.

### node

**Node dependency and runtime build**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'npm\s+(install|ci)|yarn\s+install|pnpm\s+install|NODE_ENV|\.npmrc' .
```

**Suspicious fragment (candidate):**
```text
RUN npm install
```

**Contrast / control to verify:**
```text
RUN npm ci
```

**Deep trace and decision:** Identify package manager/lock/version, workspace files, install scripts, .npmrc token mount, native ABI/OS and dev vs final runtime. For SSR, keep runtime dependencies; static SPA copy only built assets. Missing lock in library consumer context differs from app build. Sources: D01, D33, D05.

### vue

**Vue/Vite/Nuxt public bundle**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'VITE_[A-Z0-9_]+|NUXT_PUBLIC_|vite\s+preview|npm\s+run\s+dev|sourcemap' .
```

**Suspicious fragment (candidate):**
```text
ENV VITE_API_KEY=example-not-a-real-secret
```

**Contrast / control to verify:**
```text
ENV VITE_API_BASE_URL=https://api.example.invalid
```

**Deep trace and decision:** Trace build-time variables into browser bundles and source maps, runtime config generation vs build substitutions, server/private config. Public keys may be intended; dev server only a prod risk if deployed; client has no secret boundary. Sources: D34, D01.

### flutter

**Flutter builds and web delivery**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'flutter\s+(build|pub|run)|--dart-define|pubspec\.lock|key\.properties|\.jks|\.keystore' .
```

**Suspicious fragment (candidate):**
```text
RUN flutter build web --dart-define=PRIVATE_TOKEN=example
```

**Contrast / control to verify:**
```text
RUN flutter build web --release
```

**Deep trace and decision:** Trace SDK revision, pub lock, native Gradle/Xcode signing and artifacts, secret delivery, browser/client extraction, web asset base URL, proxy and cache. Native build image is not mobile runtime; final Web image should normally serve assets, not SDK. Sources: D35, D05.

### platform

**Platform compatibility and final artifact**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' '(?:--platform|TARGETARCH|BUILDPLATFORM|musl|glibc|COPY\s+--from)' .
```

**Suspicious fragment (candidate):**
```text
FROM --platform=linux/amd64 node:22
```

**Contrast / control to verify:**
```text
FROM --platform=$BUILDPLATFORM node:22 AS build
```

**Deep trace and decision:** Trace builder/target OS and architecture, native extension ABI/libc, cross compilation and manifest index platform; static frontend artifacts differ from compiled native dependencies. Pinning platform can be deliberate; verify consumers. Sources: D02, D07.

### runtime-patch

**Docker/BuildKit/Compose/runc versions**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'docker/setup-buildx-action|docker\s+version|buildkitd|runc|docker-compose|docker:(dind|[0-9])' .
```

**Suspicious fragment (candidate):**
```text
image: docker:dind
```

**Contrast / control to verify:**
```text
image: docker:<maintained-version>-dind@sha256:<reviewed-digest>
```

**Deep trace and decision:** Find exact component versions and builder/daemon ownership, compare affected ranges and prerequisites in local case index and current advisories if needed. Image scan is not engine scan; unknown host versions must stay unknown. Sources: D07, D19.

### remote-compose

**Remote Compose and frontend resolution**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'include:|extends:|oci://|https?://.*\.ya?ml|^\s*#\s*syntax=' .
```

**Suspicious fragment (candidate):**
```text
include: [oci://registry.example/stack:latest]
```

**Contrast / control to verify:**
```text
include: [./local-reviewed-compose.yml]
```

**Deep trace and decision:** Trace referenced artifact, remote resolver version and trust, exact invocation and credentials. Do not resolve remote files, even via config. See Compose advisory A01; local static review only until authorization and trusted isolated environment. Sources: D11, D15.

