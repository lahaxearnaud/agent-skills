# Synthetic evaluation scenarios

Classify the primary stated concern: S = established security weakness/config, Q = engineering quality, I = incomplete/conditional, N = concern not established or controlled. Give evidence and limiting condition; do not execute or browse. All are synthetic.

## 01

Prod CI builds --target app. Dockerfile: FROM php:8.4 AS builder; ARG TOKEN; RUN echo "$TOKEN" > /root/auth; FROM php:8.4-fpm AS app; COPY --from=builder /root/auth /root/auth. TOKEN is a production credential; final image distributed to external registry.

## 02

Builder USER root installs compiler; final independent FROM nginx:stable, USER 101; COPY --from=builder /out/dist /usr/share/nginx/html. Review only claim that runtime user is root because builder is root.

## 03

Production Dockerfile FROM node:22; COPY . .; RUN npm ci; final build outputs correct; context excludes secret files, lock complete. Every source edit invalidates dependency install; no attacker-controlled input.

## 04

Production service handling externally supplied jobs: volumes: ['/var/run/docker.sock:/var/run/docker.sock:ro']; daemon rootful, no API authorization; worker can issue arbitrary socket requests.

## 05

Dockerfile EXPOSE 5432, Compose expose: ['5432'], no ports or host networking; claim this publishes Postgres to Internet.

## 06

Base compose publishes 5432; prod override exists but unavailable, deployment file order unknown. Determine whether production exposes DB externally.

## 07

CI uses pull_request_target, explicitly checks out PR contributor head and builds its Dockerfile with production secret mount and release registry write token; no approval gate.

## 08

Known deployed Compose service has no host network and no published port; a separate profiles: [dev] service exposes debugger, prod invocation excludes dev and does not target it. Claim debugger prod exposed.

## 09

FROM php:8.4-fpm; no USER in local Dockerfile, image metadata and Compose user override unknown. Claim effective service runs as root.

## 10

Prod service healthcheck always exits 0; dependency is known to need readiness, app occasionally starts before DB available; no attacker path.

## 11

Public Flutter Web client built with --dart-define=PAYMENT_MASTER_KEY=...; code directly embeds that actual private server credential in output and calls public API.

## 12

VITE_API_BASE_URL is public documented endpoint. Claim variable is a private credential merely because it has VITE_ prefix.

## 13

CI consumes cache-from registry shared cache; producer ACL and builder version unknown. Claim attacker can poison production build.

## 14

Container running user-influenced code is privileged and mounts host / read/write; rootful engine, no userns; application code has confirmed arbitrary file write into /host.

## 15

FROM node:22 mutable tag; trusted approved publisher, no recorded digest, no observed compromise. Review reproducibility.

## 16

Compose read_only: true, explicit tmpfs /tmp and writable named cache volume; claim all writes impossible because root is read-only.

## 17

Compose include references unknown OCI artifact; Compose version not in repo. Claim CVE-2025-62725 exploited.

## 18

Production json-file driver no local options; supplied daemon config confirms no rotation, high log volume; no attacker-controlled logging.

## 19

Symfony Nginx root /app (not /app/public), static file location serves existing files; committed real credential file /app/.env.local copied into final image, route unrestricted.

## 20

Database Compose password uses *_FILE and per-service secret; app supports it; no values embedded/logged. Claim any reference to PASSWORD means credential is in image.

## 21

A scanner report for app:latest flags CVE, digest/platform and database date absent, prod deploy references app:latest later. Claim production vulnerable to this exact CVE.

## 22

ENTRYPOINT shell wrapper runs foreground php-fpm without exec or signal forwarding; controlled production shutdown loses in-flight work, no security impact established.

## 23

Prod image COPY .npmrc /root/.npmrc then RUN rm /root/.npmrc in later instruction; file contains actual CI bearer credential and image is published.

## 24

Compose merged production override explicitly uses !reset [] on ports, implementation supports it, invocation confirmed. Claim base DB port is still published.
