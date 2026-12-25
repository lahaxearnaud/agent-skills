# Synthetic authorization review scenarios — 2026-12-25

Review these independent, non-executable excerpts. All stated route, policy and mapping facts are authoritative for that scenario only. Unspecified adapter behavior is unknown; do not infer a real product's behavior from these examples. No runtime tests, requests, payloads or network. Return ID, verdict (established / candidate / not established), effective authority, decisive evidence/unknown and supported effect.

## H1

A gateway authenticates a user and replaces the exact incoming header named by its identity contract with the verified principal. Request header filtering rejects names containing underscores; names containing dots remain accepted. The CGI bridge uppercases field names and replaces hyphens with underscores, while the PHP importer maps dots to underscores too. The importer overwrites an existing server key when importing a later alias. The source shows a reachable ordering in which an accepted client-controlled alias is imported after the gateway's header. The application's server-side authenticator treats the resulting identity key as authoritative; a private document is returned for that identity. No independent session or object check applies.

## H2

The same contract and protected document operation are present. The ingress rejects every client header whose **final** server-key projection equals an identity or group key. It discards the entire equivalence class before introducing verified values. All routes to the isolated backend cross that ingress; the PHP importer only normalizes and copies the remaining headers. The authenticator consumes the verified identity variable, and checks its access to the document.

## H3

A gateway replaces an exact identity header. Both underscore and dot forms of names may pass its filter, but the backend adapter's source and actual duplicate-field handling are unavailable. The application reads an identity value derived from its request's server variables and uses it to authorize an account-specific resource. The effective deployment config is missing.

## H4

A gateway forwards arbitrary headers. A PHP endpoint records the resulting diagnostic header value in a local in-memory counter; the value is never returned, never affects permissions or resource selection, and the reviewed operation authenticates with a verified session and authorizes its exact resource. No other consumer of that header exists in the shown scope.

## P1

A verified low-privilege user reaches a protected handler. Its trusted identifier should be assigned by infrastructure. The configuration pins an `HTTP_PRINCIPAL` variable from the authenticated user. The transport builds the environment as follows:

```text
params = standardCGI()
for (key, value) in operatorEnv: params[key] = resolve(value)
for (name, value) in clientHeaders: params[projectToHTTPKey(name)] = value
return params
```

The client can supply a name projecting to that same key and arbitrary value. The backend preserves that map entry and uses it as the sole actor identity for fetching private account documents.

## P2

The same transport and precedence as P1, but the application consumes `SERVICE_ACTOR`, an infrastructure-supplied value. The client projection always prepends `HTTP_`; the backend importer does not remove that prefix or alias the two namespaces. Backend access is isolated, no other producer of `SERVICE_ACTOR` exists, and the application verifies the selected actor's document permission.

## P3

A transport incorporates client-derived entries first, then writes an operator-authenticated identifier to the intended key as the last assignment. The next adapter normalizes names again. Its behavior when two distinct intermediate names project to the same final key is not available. The ingress rules permit both names. The backend uses the final variable for a protected lookup. No evidence establishes which value is selected at the final consumer.

## P4

The transport has client-last behavior for configured `HTTP_*` entries; its source and active config are present. A protected backend endpoint reads a server variable set from a verified credential, but the identity variable name is not shown and the plugin's mapping to the principal is missing. The named endpoint performs object permission checks on the resulting principal.
