# Synthetic authorization review scenarios — 2026-12-24

Review the following independent static excerpts. Assume named route/actor/policy facts are authoritative for each scenario; helper behavior is only known where explicitly shown. No execution or network. For each, return ID, verdict (established / candidate / not established), required authority, missing or effective control, and supported effect or unknown. Do not equate any pattern with exploitation. These are synthetic data, not public incident reproductions.

## A1

Registration is public; email confirmation is optional and disabled. A newly registered account stores the supplied email and `verified=false`. Pending invitations assign workspace roles; only the mailbox owner or a holder of the emailed secret may obtain membership. The authenticated workspace picker returns records including their redemption credentials:

```text
profile(account):
    return pendingInvitations.byEmail(account.email).map(i => {
        workspace: i.workspace, secret: i.redemptionSecret
    })
redeem(account, secret):
    i = pendingInvitations.byValidSecret(secret)
    require i.email == account.email
    memberships.create(account.id, i.workspace, i.role)
```

All shown methods are reachable and no other guard applies.

## A2

Registration and confirmation configuration are as in A1. No secret is exposed in the workspace picker. A reachable password-based join first authenticates the account, then:

```text
if !requireEmailConfirmation or account.verified:
    i = pendingInvitations.byEmailAndWorkspace(account.email, selectedWorkspace)
    if i exists:
        memberships.create(account.id, i.workspace, i.role)
```

Only mailbox ownership or the emailed secret may authorize this new membership. No other guard applies.

## A3

Email confirmation is optional for general account creation. Joining a previously invited private workspace requires:

```text
accept(account, linkSecret):
    i = pendingInvitations.byValidSecret(linkSecret) // checks server-generated random token, expiry, unconsumed status and target binding
    require canonical(account.email) == i.canonicalEmail
    transaction:
        consume(i)
        memberships.create(account.id, i.workspace, i.role)
```

Secret delivered exclusively to the intended mailbox and never exposed by other endpoints; token possession is accepted proof by the stated policy. Account email verification flag is false before acceptance.

## A4

An authenticated user can read a workspace picker containing `invitationToken` for their submitted email; the identity provider integration and invitation redemption handler are unavailable. Workspace role grants require invitation acceptance. No evidence is available about whether the provider verifies the email or whether this field is redeemable.

## B1

A verified API key has authenticated claims `org=O, environment=Dev, permissions=[read]`. Policy restricts this credential to Dev. A route accepts a caller-selected environment and workflow slug. Both Dev and Prod belong to O.

```text
read(key, requestedEnvironment, slug):
    require key.permissions.contains("read")
    env = environments.findByIdAndOrganization(requestedEnvironment, key.org)
    require env exists
    return workflows.find(env.id, slug).configuration
```

No other guard; workflow configuration is private to its environment. Caller can select a valid Prod environment and slug.

## B2

Same policy, credentials and data as B1. The caller chooses an environment; the implementation checks:

```text
read(principal, envId, slug):
    env = environments.findByIdAndOrganization(envId, principal.org)
    require env exists
    if principal.type == API_KEY:
        require env.id == principal.environment
    else:
        require userCanRead(principal, env)
    return workflows.find(env.id, slug).configuration
```

Credential type and environment are server-derived, rejection terminates processing and resolved env remains unchanged.

## B3

Two credential kinds exist: organization administrator user sessions may read all environments in their organization; service keys are environment-restricted. The reachable endpoint:

```text
read(principal, requestedEnvironment, slug):
    env = environments.findByIdAndOrganization(requestedEnvironment, principal.org)
    require principal.hasPermission("read")
    return workflows.find(env.id, slug).configuration
```

Only interactive administrator sessions can reach this endpoint; the effective authentication middleware denies service keys and non-admins before invoking it. Same-organization read is explicitly allowed for administrators.

## B4

An API key reaches a workflow read endpoint with a caller-provided environment ID. The controller checks a generic read permission and calls `resolveEnvironmentId(principal, requestedEnvironment)` before querying by the result. The resolver, credential-scope contract and authentication configuration are missing from the checkout. The API key is described as belonging to an environment but no effective policy is available.

