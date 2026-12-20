# Stack-specific checks

Sources D31–D35, D01–D05, D11, D23. Use matching detection recipes; inspect actual versions.

## PHP / Symfony / Nginx
- Build PHP extensions and Composer dependencies with the actual PHP version, OS/libc and platform; keep necessary runtime shared libs and no unnecessary toolchain. Follow composer.lock and config/platform; --ignore-platform-reqs can defer failures. Inspect scripts/plugins and auth.json/COMPOSER_AUTH, mounts and output. --no-dev helps runtime scope, not build trust. Cache warmup and generated autoload must match final env and paths.
- Set prod environment and debug policy where applicable; verify effective Symfony config, public/ document root, FastCGI SCRIPT_FILENAME and route restrictions; no .git, .env, source/config or dev tools in web root. FPM port is FastCGI, not HTTP; restrict reachable clients. Follow master/worker UID and listen permissions, FPM config clear_env and required variables. Avoid broad chmod of app; writable var/cache, var/log and uploads only as needed. Check opcache, worker memory/timeout vs Compose resources, graceful stop.

## Vue / JS / TypeScript / Nuxt
- Match installer to lock/version/workspace. npm ci requires a compatible lock and fails on mismatch; lifecycle scripts still run by default. Check workspace metadata and native module ABI; don't copy host node_modules blindly. Keep registry credentials out of layers (secret mount scoped to approved step).
- Build static Vue/Vite SPA then serve assets from minimal compatible web runtime, with proper history fallback and caching; SSR/Nuxt needs appropriate server runtime/deps and private runtime config. Dev/preview server isn't a production design by default. VITE_* referenced in client code is public; also trace custom envPrefix, bundler define, Nuxt public config, generated config.json, sourcemaps and minified content. No client-side secret boundary. Distinguish intended public identifiers from sensitive credentials. Build-time env does not automatically change on container restart.

## Flutter native and Web
- Pin SDK/revision compatibly, lock app dependencies and use appropriate platform toolchain. Trace pubspec.lock, Android Gradle/JDK/NDK build, iOS signing/toolchain and CI artifact identity; signing files/passwords must not enter context/cache/published image. Native build image is tooling, not app runtime. Don't require iOS build in Linux container.
- For Flutter Web check build outputs copied to final web server, base path, routing, service-worker/cache strategy and deployment rollback. --dart-define and bundled assets are visible to clients when consumed in generated output; don't put private credentials there. Public API base address is expected. Review runtime proxy/headers and separate browser security issues from container hardening.

## Redis / PostgreSQL and supporting services
- Evaluate real image-specific env options and data paths/version, required auth/ACL, TLS where appropriate, network membership and published interfaces; avoid trusting private network as auth. Redis may be intentionally ephemeral, or durable depending on use. PostgreSQL needs correct durable path and backup/restore independent of volume. Avoid credentials in committed sample config that are actually reused; check initialization scripts, migration role, ownership and production override.
