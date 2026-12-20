# Discover effective trust paths

Inventory only supplied files; record exact tool version and command from CI/build scripts, not by executing tools.

| Technology | Evidence |
| --- | --- |
| PHP/Symfony | composer.json/lock, root/global repositories and source/dist metadata, scripts, allow-plugins, Flex recipes/symfony.lock, auth placeholders |
| npm/Yarn/pnpm/Vue | package.json, package/shrinkwrap/yarn/pnpm lock, workspace, .npmrc/.yarnrc/.yarnrc.yml, pnpm-workspace.yaml, packageManager, vendored manager/plugins/cache, Vite/Nuxt/webpack config and publish files |
| Dart/Flutter | pubspec.yaml/lock, pubspec_overrides.yaml, PUB_HOSTED_URL, SDK pin, hook/, local dependencies/plugin metadata, native and Web templates |
| Native | Gradle settings/build/init, wrapper properties/JAR, catalog/locks/verification metadata; Podfile/lock/podspec, Gemfile, Xcode project phases, Package.swift/Package.resolved |
| CI | Workflow/action files including reusable/composite, scripts, runner/image, event and token scope, environment gates, artifact/cache and release inputs |
| Delivery | Dockerfile, generated dist/bundle, CDN imports, package files/exports, registry and signing/provenance enforcement |

Map actual source and stage, runner permissions, transitive graph and publication. A private mirror may proxy public sources but the hostname doesn't establish its upstream policy; missing local config isn't a fallback finding. A dependency's declared configuration may not govern root consumers. Evidence of trust comes from effective configuration, producer identity, bytes, enforcement and consumption; if infrastructure unknown, ask for supplied redacted policy/static evidence, never probe. OWASP [Software Supply Chain Security](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) spans source, dependencies, development/build tools, CI and distribution (consulted 2026-12-20). Inventory/SBOM is one input, not audit outcome.
