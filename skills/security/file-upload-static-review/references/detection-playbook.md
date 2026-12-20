# Detection playbook — file-upload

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

### type

**Bytes versus claimed type and final extension**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'UploadedFile|getClientOriginal(Name|Extension)|getClientMimeType|guessExtension|mime_content_type|finfo|File\(|Image\(|mimetypes|extensions|multer|fileFilter|accept=|data:image' .
```

**Suspicious fragment (candidate):**
```text
$ext = $file->getClientOriginalExtension();
$file->move($publicDir, $id.'.'.$ext);
```

**Contrast / control to verify:**
```text
// decode/validate allowed content and generate a canonical extension
$file->move($privateDir, $serverGeneratedName);
```

**Deep trace and decision:** Compare validated bytes/MIME, original and stored names after case-folding, decoding, trailing dots, multiple extensions and rename. Trace direct/chunk/base64 flows independently. Content signature alone does not exclude active content or parser bugs; determine actual handler before asserting execution.

See [technical detail](frameworks-and-defenses.md).

### storage

**Destination, overwrite and path boundaries**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'move_uploaded_file|->move\(|writeFile|putObject|Storage::|getClientOriginalName|basename\(|realpath|path\.join|path\.resolve|public_path|FileProvider' .
```

**Suspicious fragment (candidate):**
```text
$file->move($root, $request->get('filename'));
```

**Contrast / control to verify:**
```text
$file->move($privateRoot, $generatedOpaqueName);
```

**Deep trace and decision:** Track filename/key through each normalization and storage adapter. Verify containment, uniqueness, overwrite permission, symlink access, shared prefixes and object-store ACL. A file write outside the intended directory is distinct from RCE; identify later consumer.

See [technical detail](sources-and-sinks.md).

### serve

**Active file delivery and authorization**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'BinaryFileResponse|StreamedResponse|Content-Type|Content-Disposition|inline|sendFile|express\.static|public/uploads|image/svg|iframe|srcdoc|readAsDataURL|signedUrl' .
```

**Suspicious fragment (candidate):**
```text
return new BinaryFileResponse($untrustedPath); // public inline route
```

**Contrast / control to verify:**
```text
// authorize resource; deliver with safe type/disposition from isolated origin
```

**Deep trace and decision:** Inspect effective origin/type/disposition/sniffing and client preview, direct navigation, CDN metadata and signed URL scope. For PHP/web handler execution require effective deployment configuration. File served as inert download can still be unauthorized disclosure; do not infer XSS from SVG alone.

See [technical detail](reporting-and-scenarios.md).

### processing

**Decoders, archives and resource amplification**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'ZipArchive|extractTo|unzip|tar|Imagick|imagecreatefrom|sharp\(|convert|ffmpeg|thumbnail|PDF|base64_decode|FileReader|ImagePicker|MultipartFile' .
```

**Suspicious fragment (candidate):**
```text
$zip = new ZipArchive();
$zip->extractTo($destination);
```

**Contrast / control to verify:**
```text
// validate each entry path/type and enforce cumulative extraction budgets
```

**Deep trace and decision:** Follow exact input and parser options, external subprocess, format dispatch, nested archives, image dimensions/frame counts and worker privileges. Verify archive path and receipt type checks apply to extracted entries, not just container. Delegate resource or code execution chains to relevant review when supported.

See [technical detail](frameworks-and-defenses.md).

### alternate

**Alternate upload and draft/import routes**

**Find:** 
```bash
rg -l -i --hidden -g '!.git/**' -g '!vendor/**' -g '!node_modules/**' -g '!dist/**' 'upload|multipart|chunk|presign|completeUpload|draft|rename|import|restore|base64|LiveAction|dropzone|onFileSelected' .
```

**Suspicious fragment (candidate):**
```text
if ($request->get('draft')) { $storage->save($file); }
```

**Contrast / control to verify:**
```text
// same server validation, actor and storage policy for draft/final/replace
```

**Deep trace and decision:** Inventory route/method and auth independently, including direct-to-cloud policy, finalization and asynchronous validation. Verify every part is bound to the same owner/upload session; inspect quarantine and race between publication and validation. Browser checks only improve UX.

See [technical detail](sources-and-sinks.md).
