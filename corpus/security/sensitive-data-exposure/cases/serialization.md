# serialization (4 cases)

Initially consulted 2026-12-20; January follow-up carries its own consultation date. Original summaries of public advisories; no reproduction. Versions are source-reported ranges, not independently tested. See [index](../README.md).

## SDE-014 — File Browser

- Source: [GHSA-833g-cqhp-h72j](https://github.com/advisories/GHSA-833g-cqhp-h72j), published Jul 4, 2026; GitHub Reviewed advisory.
- Affected: <=2.63.16. Fixed: 2.63.17.
- Sensitive material: Share password hash and bypass token.
- Flow and control defect: Storage struct serialized directly into share creation/list JSON.
- Actors/conditions: Authenticated owner or admin listing shares.
- Reported impact: Weak password guessing and bypass-token access; admin wider scope.
- Correction: Separate internal model from response allowlist.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-015 — phpMyFAQ

- Source: [GHSA-xhgx-2wj8-g4pj](https://github.com/thorsten/phpMyFAQ/security/advisories/GHSA-xhgx-2wj8-g4pj), published Aug 20, 2026; maintainer advisory.
- Affected: <=4.1.7. Fixed: 4.1.8.
- Sensitive material: Live TOTP seed.
- Flow and control defect: Self-service ZIP export omits password hash but includes seed.
- Actors/conditions: Account owner exporting; subsequent archive reader.
- Reported impact: OTP generation until enrollment reset.
- Correction: Allowlist export, reset exposed enrollment.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-052 — DFIR-IRIS

- Source: [GHSA-g588-5gmf-p5cx](https://github.com/dfir-iris/iris-web/security/advisories/GHSA-g588-5gmf-p5cx), published May 28, 2026; maintainer advisory.
- Affected: <=2.4.27. Fixed: 2.4.28.
- Sensitive material: Password hashes, MFA seeds, internal paths.
- Flow and control defect: Account update/password change and datastore responses expose surplus fields.
- Actors/conditions: Authorized operation by ordinary user/admin; actual output includes internals.
- Reported impact: Unneeded credential and path disclosure.
- Correction: Use explicit DTO allowlists.
- Limit: Source advisory only; no independent reproduction or target observation. Deployment and credential validity must be established separately.

## SDE-057 — ARTEX chat bridge approval excerpts

- Source: [CVE-2026-162821](https://github.com/BaaRai/ARTEX/security/advisories/GHSA-hx8x-gv73-7wxh), published Dec 30, 2026; maintainer advisory, consulted 2027-01-01. [Correction](https://github.com/BaaRai/ARTEX/commit/cd420f6f73d5f4529c4e904b41bada23dbc91b2f) consulted.
- Affected: Maintainer <=0.7.2; CNA >=0.7.1,<0.7.3. Fixed: 0.7.3.
- Sensitive material: Secret values in tool arguments.
- Flow and control defect: Render arguments with nested serialized JSON; SafeText matchers miss escaped representations; send excerpt to chat recipient.
- Actors/conditions: Share text enabled; sensitive value in nested serialized form; matcher mismatch; configured unintended chat recipient.
- Reported impact: Sensitive value exposed in approval excerpt; further effects depend on data and audience.
- Correction: Prefer allowlisted safe excerpts or structured format-aware redaction before serialization; verify emitted representation. Linked patch extends escaped representation matching.
- Limit: Does not establish every format affected or universal parsing in patch; configured receiver and remaining sensitivity must be proven. No secret or execution.
