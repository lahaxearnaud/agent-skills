# Detection playbook — path-traversal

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

### read

**File reads, downloads and static loaders**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'readfile|file_get_contents|fopen|BinaryFileResponse|sendFile|createReadStream|readFile|express\.static|FileSystemResource|File\(|Directory\(' .
```

**Suspicious fragment (candidate):**
```text
return new BinaryFileResponse($root.'/'.$request->get('file'));
```

**Contrast / control to verify:**
```text
return new BinaryFileResponse($authorizedRecord->serverPath());
```

**Deep trace and decision:** Track input path components and decoding into actual OS/filesystem call; check trusted root, absolute paths and separators for platform. An authorized logical identifier selecting a fixed path can be safe. Separate read from disclosure to actor and file permissions.

See [technical detail](source-sink-catalog.md).

### write

**Writes, deletes, rename and copy**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'file_put_contents|unlink\(|rename\(|copy\(|move_uploaded_file|writeFile|copyFile|rmSync|remove\(|writeAsBytes|deleteSync|path\.resolve' .
```

**Suspicious fragment (candidate):**
```text
file_put_contents($root.'/'.$name, $bytes);
```

**Contrast / control to verify:**
```text
// select server-generated key under fixed root; verify parent and no attacker-writable links
```

**Deep trace and decision:** Trace every operand (source and destination), not just filename. Check missing target/canonical parent, permissions and overwrite policy. Follow later consumers of written files; write is not automatically execution. Test reasoning across Windows/POSIX based on target.

See [technical detail](path-confinement.md).

### boundary

**Incomplete containment and canonicalization**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'realpath|str_starts_with|startsWith|basename|normalize\(|path\.join|path\.relative|Path::canonicalize|urldecode|decodeURIComponent' .
```

**Suspicious fragment (candidate):**
```text
if (str_starts_with($canonical, $root)) { read($canonical); }
```

**Contrast / control to verify:**
```text
// require canonical root or root plus separator boundary; fail closed on resolution failure
```

**Deep trace and decision:** Compare component-wise containment rather than shared prefix; inspect `realpath` failure, double decoding, relative roots and actual sink argument. Check if validated path is reconstructed later. Require canonicalization appropriate to platform and operation.

See [technical detail](path-confinement.md).

### archive

**Archive entries, symlinks and race windows**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'extractTo|ZipArchive|unzip|tar|archive|symlink|readlink|lstat|followSymlinks|NOFOLLOW|createSymbolicLink|Link\(' .
```

**Suspicious fragment (candidate):**
```text
$zip->extractTo($root);
```

**Contrast / control to verify:**
```text
// check each entry name/type and links against root immediately at extraction
```

**Deep trace and decision:** Check extractor implementation, absolute/relative entries, symlink/hardlink ordering, nested extraction and filesystem ownership. Determine whether check-to-use substitution is possible. Distinguish extraction escape from a mere archive name; do not run archive payloads.

See [technical detail](archive-and-symlink.md).

### template

**Dynamic templates, includes and logical namespaces**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'include\s*\(|require\s*\(|include_once|render\(|Twig|FilesystemLoader|addPath|source\(|getTemplate|view\(|import\(|require\(' .
```

**Suspicious fragment (candidate):**
```text
return $twig->render($request->get('template'));
```

**Contrast / control to verify:**
```text
return $twig->render($approvedTemplateNames[$choice]);
```

**Deep trace and decision:** Resolve actual loader and namespaces, installed version, extensions and allowed template choices. Verify whether template name is path, logical key or source; trace file disclosure vs evaluation separately. Inspect theme/locale/custom views and storage imports.

See [technical detail](review-workflow.md).
