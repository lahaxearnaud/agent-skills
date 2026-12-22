# Daily review scenario check — 2026-12-22

Two separately tasked review agents received the same [frozen synthetic scenarios](daily-review-2026-12-22-scenarios.md), without an answer key. Baseline was instructed to read only the fixture; guided was instructed to read the fixture plus the two staged skill packages, using local references. Both were instructed not to consult the web or execute anything except file reads. They were follow-up tasks on existing agent identities, not fresh blinded independent model samples. This is a qualitative, narrow reference-sufficiency check with supplied reachability and version facts, not a measured real-world detector improvement. The examples describe constructed paths rather than public exploit reproduction.

## Review rubric and observed classifications

Reference-informed rubric (E = established static weakness, N = not established on this path, C = incomplete candidate):

| ID | Expected | Baseline | Guided | Focus |
|---|---|---|---|---|
| S1 | E | E | E | Legacy text substitution and known incompatible session mode. |
| S2 | N | N | N | True prepared execution; no claimed SQL grammar issue for value. |
| S3 | C | C | C | Missing session mode. |
| S4 | E | C | E | Sessionless module format after upgrade; known recipient mode mismatch. |
| S5 | N | C | N | Patched same-connection formatter with given assumptions. |
| R1 | E | E | E | Unchecked raw branch before heap retention. |
| R2 | N | N | N | Actual-byte admission across both accepted paths. |
| R3 | E | C | E | Affected Vaadin/Flow versions and reachable uncapped raw handler. |
| R4 | C | C | C | Effective ingress cap route coverage unknown. |
| R5 | N | N | N | Alternate format rejected before read; remaining body capped. |

Baseline matched 7/10 reference-informed classifications and appropriately remained uncertain rather than issuing unsupported verdicts in S4, S5 and R3. Guided matched 10/10, using bundled version-specific evidence to resolve those three (two unsafe paths and one controlled path). Both preserved missing environment conditions in S3 and R4. These counts do not estimate recall, precision, model variability or production security. In particular, the baseline lacked the source notes by design; no general before/after comparison against the old skill was conducted. No online lookup scenario was performed by the review agents.

## Raw replies (tab-separated, verbatim)

Baseline:

```text
S1	E	Client-side value escaping in the legacy query path conflicts with NO_BACKSLASH_ESCAPES; database privileges and impact remain unknown.	Use native prepared statements via execute.
S2	N	Native prepared statements transmit the untrusted value separately from SQL syntax; the examined interpolation path is absent.	Retain execute with fixed SQL.
S3	C	Client-side interpolation is reachable, but the effective session escaping mode is unknown.	Verify session sql_mode or use execute.
S4	C	Module-level formatting receives no mode option despite NO_BACKSLASH_ESCAPES; exact 3.25.0 formatter semantics are unverified.	Verify formatter behavior or use execute.
S5	C	The connection and SQL mode are known, but whether 3.25.0 connection.query correctly handles that mode is unverified.	Inspect the version's connection-aware escaping implementation or use execute.
R1	E	Raw-body handler retains all bytes without any specified ceiling; multipart enforcement does not protect this branch.	Add incremental byte enforcement before retention on both branches.
R2	N	Both accepted formats share incremental actual-byte enforcement and abort cleanup; the examined missing-limit weakness is absent.	Retain common enforcement.
R3	C	Raw uploads are accepted despite multipart UI configuration, but dependency implementation and configured-limit coverage are unknown.	Verify raw-handler limit enforcement and add a common actual-byte ceiling.
R4	C	Nginx configuration alone does not establish that actual upload traffic traverses the capped location; raw-handler coverage remains unknown.	Verify effective routing, direct backend reachability and byte enforcement.
R5	N	Non-multipart requests are rejected before body consumption; accepted multipart requests have cumulative actual-byte enforcement.	Align client format with the server contract and retain enforcement.
```

With the staged skills:

```text
S1	E	mysql2 3.24.6 query uses client-side backslash escaping incompatible with the proven session NO_BACKSLASH_ESCAPES; reachable untrusted value, DB privileges unknown.	Use execute with bound parameters; upgrade to 3.25.0 or later.
S2	N	execute uses server-side prepared value binding, separating the untrusted value from SQL grammar despite the session mode; verdict limited to this value.	Retain actual prepared binding and upgrade the dependency.
S3	C	Affected mysql2 version and reachable text formatting are established, but the incompatible executing-session SQL mode is unverified.	Inspect effective per-connection initialization and resets; prefer execute.
S4	E	Patched mysql2 module-level format has no live session context; missing explicit mode makes its formatting incompatible with the known receiving session.	Use execute or explicitly configure formatter mode to match the executing session.
S5	N	mysql2 3.25.0 connection-level formatter tracks session mode; same connection and no intervening state changes or custom formatter are specified.	Retain session-aware formatting or prefer prepared execute.
R1	E	Multipart-only 1 MiB cap does not protect accepted raw bodies; unbounded read-all retains attacker-controlled bytes in heap, with fleet impact unmeasured.	Enforce a shared incremental actual-byte ceiling before retention and release partial resources.
R2	N	Both accepted branches share a 1 MiB actual-byte limit enforced before retention with abort and cleanup; aggregate concurrency is outside this assessment.	Preserve shared admission and test both representations at the boundary.
R3	E	Vaadin 25.3.9/flow-server 25.3.10 precede respective fixes 25.3.10/25.3.11; bundled vendor evidence establishes multipart-only limits, while reachable raw-body memory handling remains uncapped despite UI choice; saturation unmeasured.	Upgrade both components and enforce a server-side body-wide ceiling.
R4	C	Affected raw-body handling is established, but the nginx location cap's actual coverage and backend bypass exposure remain unknown.	Verify deployed route matching and direct access restrictions; enforce a common backend ceiling.
R5	N	Server rejects raw bodies before reading; accepted multipart requests have cumulative actual-byte enforcement, regardless of UI behavior.	Preserve early server-side format rejection and multipart limits; align UI with the supported format.
```

## Verification

- Checkout subset staged from default-branch commit b6ad0b294d506448f2eb59a2cbbdfae44013a14a, changed files overlaid. `python3 maintenance/security/check-review-discovery.py`: 15 guides; 130/130 suspicious fragments matched; 78/130 control fragments also matched (candidate discovery, not false-positive verdicts).
- Checked package-relative Markdown links/anchors, final newlines and name/directory consistency in both complete staged packages. Copied each to temporary isolated directories and compared file bytes (SQL 7 files, resource 11 files). JSON parsed and resource corpus IDs/counts/families/evidence counts checked. No packaging layout or skill catalog change.
- `npx --offline --yes skills add . --list` unavailable because the CLI package was not cached (ENOTCACHED); no network installation attempted. Copy check is not a CLI install check.
- No target application, SQL command, request, scanner, payload, benchmark or saturation test was executed.
