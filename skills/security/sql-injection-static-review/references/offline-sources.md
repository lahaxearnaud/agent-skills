# SQL injection sources (offline notes)

These attributed paraphrases provide the source details needed for ordinary offline static review; they are not full copies. Read them first. When online, consult a suitable primary source only if a material version, dialect, configuration, or API detail is not established by these notes or the reviewed repository. This is optional; offline, state the unknown. Never send private code or repository data to an external service. Version-specific claims apply only to the version named below.

Research snapshot: **2026-11-03**.

## Query-builder and prevention guidance

| Source | Local summary and limits |
|---|---|
| [Doctrine DBAL 4.4 Query Builder](https://www.doctrine-project.org/projects/doctrine-dbal/en/4.4/reference/query-builder.html) | In documented DBAL 4.4, only `setFirstResult()` and `setMaxResults()` have built-in protection for their arguments. Most methods accept SQL expressions; bind data values, and map structural choices such as column names and sort directions to fixed code-owned values. Do not generalize this version-specific statement to Doctrine ORM, other DBAL versions, or other query builders. |
| [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) | Prefer parameterized queries for values. When SQL structure must vary, choose from an allowlist of code-owned identifiers or expressions. Stored procedures require safe parameter use internally; escaping is a fallback tied to a specific database/dialect, not a universal substitute. Least privilege reduces consequences but does not remove an injection flaw. |
| [CodeQL JavaScript SQL injection query help](https://codeql.github.com/codeql-query-help/javascript/js-sql-injection/) | The `js/sql-injection` query uses taint tracking to find an untrusted value that can affect a SQL query string passed to a modeled database API. Query source/sink models and library coverage vary by CodeQL pack and version. Inspect the reported path, query-building code, database API and reachable execution. An empty result does not establish safety, and a finding is a lead rather than proof that a particular deployment is exploitable. |

## Published examples

| Advisory | Local case summary |
|---|---|
| [Django ORM alias issue, GHSA-hpr9-3m2g-3j9p](https://github.com/advisories/GHSA-hpr9-3m2g-3j9p) | Crafted dictionary keys expanded as keyword arguments to ORM methods such as `annotate`, `alias`, `aggregate`, or `extra` could affect column-alias SQL on MySQL/MariaDB. The relevant lesson is dialect-specific structural escaping: trace the key into the generated query and do not assume the same behavior on every backend. |
| [Admidio stored list configuration, GHSA-3x67-4c2c-w45m](https://github.com/admidio/admidio/security/advisories/GHSA-3x67-4c2c-w45m) | Authenticated list column names, sort directions, and filter conditions were stored using prepared statements, then interpolated into generated SQL later. Safe persistence did not make later structural use safe; trace second-order values through storage to their eventual query sink. |
| [NocoBase workflow SQL template, GHSA-vx58-fwwq-5g8j](https://github.com/nocobase/nocobase/security/advisories/GHSA-vx58-fwwq-5g8j) | Workflow template values were substituted into raw SQL passed to Sequelize without parameterization; the advisory identifies affected releases through 2.0.8. Inspect post-substitution text and the raw-query call: the driver cannot infer which parts of a completed SQL string were untrusted. |

The case summaries are examples of source-to-sink shapes, not claims about an audited repository. Confirm the exact package version, SQL dialect, caller control, and query execution path in the current source.

## mysql2: placeholder formatting and session SQL mode (CVE-2026-139877)

Consulted 2026-12-22: [maintainer advisory GHSA-f763-mv98-7rv9](https://github.com/sidorares/node-mysql2/security/advisories/GHSA-f763-mv98-7rv9), published 2026-11-30; [GitHub reviewed record](https://github.com/advisories/GHSA-f763-mv98-7rv9), updated 2026-12-21; [fix commit](https://github.com/sidorares/node-mysql2/commit/ef0dfa494a4fd30d82fa8ce5af3d2e46049d85ea). Affected npm mysql2 through 3.24.6; patched 3.25.0. Maintainer attributes the SQL grammar change to a mismatch between client-side backslash escaping and server string-literal interpretation when the actual MySQL session enables `NO_BACKSLASH_ESCAPES` (not the MySQL default). A caller with control of a value can reach the text-protocol formatter even via a constant SQL string with a placeholder array. The advisory identifies connection `query`, `format` and `escape`; `execute` uses server-side prepared statements and is outside this defect. The fix tracks session status; the commit also addresses mode transitions for queued queries. Inspect version, configuration, per-session initialization and the connection that consumes the formatted string. Untrusted value reachability and database privileges remain application-specific.

**Important boundary after upgrade:** pool/module-level `escape` and `format` have no live connection session to consult; even on 3.25.0 the maintainer says these require the matching `noBackslashEscapes: true` pool option or explicit mode argument when the receiving session disables backslash escaping. Verify the formatter's mode matches the actual consumer session in either direction; a patched version alone is not proof of safe manual formatting. Prefer actual prepared value binding rather than moving preformatted SQL between sessions. No payload, runtime test or reproduction was performed.
