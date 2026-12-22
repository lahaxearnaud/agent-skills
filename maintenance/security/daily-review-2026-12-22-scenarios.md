# Frozen synthetic scenarios — 2026-12-22

These are fictional, source/config-only excerpts; treat the specified contract and reachability as facts of the fixture. No requests, SQL execution or runtime measurements. Assess only the particular value/body-limit mechanism; distinguish E (established static unsafe flow or resource weakness), N (not established for this examined path) and C (candidate with missing material fact). State decisive evidence, uncertainty and minimal correction or next check.

## SQL

- S1: Lockfile resolves mysql2 3.24.6. A reachable authenticated search endpoint passes an unconstrained request string to `conn.query('SELECT id FROM people WHERE name = ?', [name])`. The same connection has session sql_mode including NO_BACKSLASH_ESCAPES. Database privileges are unspecified.
- S2: Same facts as S1 except the fixed template and value array are passed to `conn.execute`.
- S3: Same facts as S1 except the session initialization/deployment mode is not supplied.
- S4: Lockfile resolves mysql2 3.25.0. A reachable endpoint sends a query string built using module-level mysql.format with a fixed placeholder template, an untrusted string and no mode option to a connection whose session enables NO_BACKSLASH_ESCAPES. No other validation is shown.
- S5: Lockfile resolves mysql2 3.25.0; the endpoint calls connection.query with fixed template and untrusted string array; same connection has NO_BACKSLASH_ESCAPES and no custom formatter or intervening state change. No other dynamic SQL shown.

## Resource

- R1: A reachable endpoint takes multipart and raw-body formats. Multipart parser rejects more than 1 MiB. Raw-body handler reads all bytes into heap. No upstream/body/handler cap on this route is supplied; the fixture explicitly says there is none.
- R2: Same two accepted formats, but a common server admission wrapper on both branches incrementally checks actual bytes before retention, aborts on 1 MiB and releases partial resources; storage only sees admitted bytes. Assess just the missing per-request body-byte limit.
- R3: Vaadin 25.3.9 (flow-server 25.3.10); authenticated upload-view access, memory handler, configured upload size limit, UI set to use multipart, server accepts raw-body uploads. No common ingress or raw-body ceiling; the dependency implementation is not supplied. Assess configured limit coverage rather than fleet saturation.
- R4: Same as R3 except there is an nginx configuration file setting a body cap for one location; deployment routing and direct-to-backend exposure are unknown. Assess whether that cap protects the actual upload path.
- R5: A server rejects every non-multipart upload before reading the body. Multipart parsing checks actual bytes before writing and limits cumulative request bytes; client UI uses raw bodies. Assess only the claimed raw-body size bypass.
