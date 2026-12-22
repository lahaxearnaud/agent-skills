# Detection playbook — sql-injection

Use this file as a read-only discovery and evidence guide, not a scanner or a vulnerability verdict. The examples below are **synthetic, deliberately incomplete code fragments**; comments describe required controls, not drop-in fixes. They assume attacker influence only where stated. Compare exact framework versions, effective configuration and runtime/consumer. Existing family references are the technical basis; no new public case verification is implied.

## Pass 1 — fast inventory

1. Map target stacks, entry points, executable contexts, trust boundaries, dependency versions, relevant manifests/config and library consumer contracts. Begin with the changed code for a diff review, but follow affected callers/consumers beyond the diff.
2. Run only the focused family searches below for relevant surfaces, then expand with project-specific wrapper names, call sites and symbol/import searches. Search from both input sources and dangerous operations. Prefer a filename-only first pass for sensitive code. The commands below use Rust-regex-compatible `rg` syntax; paths and exclusions are examples.
3. Group hits by root cause/flow, rank externally controlled input plus reachable high-privilege/data-sensitive effects or missing controls ahead of isolated keyword hits; retain unresolved plausible paths. Record searched families and paths. No fixed hit count or time cap establishes safety.

Example read-only preflight (do not read actual secret values):

```bash
rg --files --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**'
```

Searches use `-l` (filenames only); narrow to relevant files, then use `rg -n -o -i 'TERM' path/to/file` to print matched tokens and line numbers. Avoid dumping secrets or sensitive lines; inspect only necessary context locally and redact findings. With no `rg`, use an IDE index or `grep -Eilr` with equivalent scope/exclusions; regex dialect may differ. `rg` respects ignore rules; explicitly include relevant ignored dependency, generated, native, build and deployment evidence when material and allowed, without broad `--no-ignore` scans of secret files. Do not execute audited code.

## Pass 2 — establish or reject hypotheses

For every relevant candidate, collect file:line evidence for actor/input or violated requirement → source/producer → transformations and wrappers → actual operation/consumer → effective guard and ordering → supported effect/impact. Trace both directions; use field aliases, interface implementations, dependency injection config, callback/event registrations, generated definitions and storage writers/readers. Check runtime/target-specific branches, alternatives, fallback/catch, authorization/config precedence, async ordering and concurrency when relevant. Compare a safe sibling route or implementation, then look for variants with the same helper or policy but missing controls. For libraries, identify the API contract and concrete misuse or faulty primitive separately from unknown downstream exposure.

Establish whether the guard dominates **every** relevant sink, checks the same representation and authority that is consumed, fails closed, and remains effective after subsequent transformation. Keep the existing skill's verdict vocabulary: an established static finding needs all material links; an incomplete candidate identifies the exact missing source/version/configuration/consumer; a not-established path records the specific guard or absence of relevant flow. No live probes or exploit attempts. Inventory unexamined areas and skipped files; do not treat negative grep as negative security evidence.

## Mechanism recipes

Use one recipe as a seed, not as the only regex to run. On large repositories, replace the final `.` with a relevant controller/service/component/plugin/workflow directory first. Broad tokens (loops, assignments, equality, generic `request`, `await`, `run:`) are second-pass anchors: narrow to files already associated with the relevant feature or operation before using them. Prefer exact API names and configuration keys for initial discovery; do not dump every generic match into the agent context. The suspicious example needs the actor, consumer and preconditions in the trace; the control example is a counterexample only if its stated assumptions hold. See [case-to-search mapping](case-discovery-index.md) for historical analogues and case-specific pivots.

### values

**Direct query construction and binding**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'executeQuery|executeStatement|createQuery\(|prepare\(|query\(|whereRaw|selectRaw|\$queryRawUnsafe|\$executeRawUnsafe|rawQuery|rawInsert|DB::(select|statement|unprepared)' .
```

**Suspicious fragment (candidate):**
```text
$conn->executeQuery('SELECT * FROM user WHERE name = '.$name);
```

**Contrast / control to verify:**
```text
$conn->executeQuery('SELECT * FROM user WHERE name = ?', [$name]);
```

**Deep trace and decision:** Find who controls value, SQL dialect, query text and exact API. Inspect generated queries, wrappers, placeholder correspondence and execution. Do not equate ORM/preparation with universal protection; verify interpolated fragments separately. In Flutter verify local DB and who can influence data.

See [technical detail](frameworks-and-controls.md).

### grammar

**Identifiers, order, filters and operators**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'orderBy|addOrderBy|groupBy|select\(|addSelect|join\(|where\(|andWhere|having|literal\(|setFirstResult|setMaxResults|sortBy|order_by' .
```

**Suspicious fragment (candidate):**
```text
$qb->orderBy($request->get('field'), $request->get('dir'));
```

**Contrast / control to verify:**
```text
$qb->orderBy($approvedColumns[$sort], $ascending ? 'ASC' : 'DESC');
```

**Deep trace and decision:** Separate SQL grammar positions from bound values. Trace field/operator maps, aliases, JSON path, expressions, table names, direction and numeric conversion. Check invalid key fallback, alternate syntax and dialect. Parameters cannot bind identifiers; wildcard semantics of a bound LIKE are separate.

See [technical detail](frameworks-and-controls.md).

### lists

**List expansion, generated placeholders and escaping**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'implode\(|join\(|IN\s*\(|ArrayParameterType|PARAM_STR_ARRAY|PARAM_INT_ARRAY|quote\(|addslashes|escape|sprintf\(|str_replace|executeMany' .
```

**Suspicious fragment (candidate):**
```text
$sql = 'SELECT * FROM item WHERE id IN ('.implode(',', $ids).')';
```

**Contrast / control to verify:**
```text
// generate fixed placeholders for validated count and bind each value, or use supported array binding
```

**Deep trace and decision:** Follow multi-value input types and empty array branch. Verify driver-specific list expansion, exact binding API and connection charset/escaping mode. Check raw fragments concatenated after a safe bound clause and manually quoted values.

See [technical detail](sources-and-sinks.md).

### stored

**Second-order SQL and workflow templates**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'createQuery|executeQuery|executeStatement|sqlTemplate|customSql|queryText|savedFilter|report|schedule|MessageHandler|interpolate|sprintf|replaceAll' .
```

**Suspicious fragment (candidate):**
```text
$sql = 'SELECT * FROM item ORDER BY '.$savedReport->sort;
$conn->executeQuery($sql);
```

**Contrast / control to verify:**
```text
$conn->executeQuery($fixedReportQueryMap[$savedReport->reportType]);
```

**Deep trace and decision:** Trace both write and read, writer privilege and stored field identity; follow scheduled jobs, migrations, reports and workflow engines. Prior validation may use different grammar or version. Do not assume a stored value trusted or user-controlled without the write path.

See [technical detail](sources-and-sinks.md).

### driver

**ORM wrappers, raw fragments and dynamic SQL in DB**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'NativeQuery|ResultSetMapping|createNativeQuery|sequelize\.query|knex\.raw|Prisma\.raw|EXECUTE|sp_executesql|PREPARE|format\(|queryBuilder' .
```

**Suspicious fragment (candidate):**
```text
-- application safely binds arg; stored procedure uses EXECUTE on concatenated SQL
```

**Contrast / control to verify:**
```text
// bind values at dynamic SQL execution and map grammar inside the procedure
```

**Deep trace and decision:** Inspect SQL functions/procedures, generated code and driver version/connection settings; follow actual statement, not just outer bound call. Distinguish dialect, privileges, read/write semantics and error/response observation. Unknown procedure body is incomplete.

See [technical detail](report-and-scenarios.md).

### session-formatting

**Driver-side text substitution and SQL session mode**

**Find:**
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'mysql2|NO_BACKSLASH_ESCAPES|noBackslashEscapes|sql[_-]mode|SqlString|\.query\(|\.execute\(|\.format\(|\.escape\(' .
```

**Suspicious fragment (candidate):**
```text
// mysql2 3.24.6; executing session enables NO_BACKSLASH_ESCAPES
return connection.query('SELECT id FROM users WHERE name = ?', [request.name]);
```

**Contrast / control to verify:**
```text
return connection.execute('SELECT id FROM users WHERE name = ?', [request.name]);
```

**Deep trace and decision:** First locate package/mode configuration and dependency resolution; narrow generic method searches to the actual SQL adapters and wrappers. Distinguish true bound values from text substitution. Trace session initialization, reset and reuse, and all sessionless pool/module formatter outputs to the recipient session. A patched connection-aware formatter or true binding can remove this defect for the value; mismatched mode in sessionless formatting is a separate path. Unknown mode or connection identity remains a candidate, not an established finding. Do not execute SQL. See [technical detail](frameworks-and-controls.md#client-side-formatting-and-session-state).
