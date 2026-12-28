# Command and process execution

## What to trace

Find direct process and shell APIs, framework process helpers, wrappers and commands invoked by dependencies. Trace remote input through concatenation, formatting, option construction, executable selection, current-directory selection, environment, scripts, configuration and stored/queued values to process creation.

Determine the actual process semantics:

1. Is a system shell invoked? Identify the option, helper or string API that selects it.
2. If no shell is used, can input alter the executable, argument boundary, option, response file, input script, plugin name, URL, config or secondary command understood by the called program?
3. Does a wrapper script reinterpret the arguments as shell, Python, PowerShell, SQL, a template or another language?
4. Which platform and library version are used, and what do their exact APIs do?

An argument vector usually avoids shell metacharacter parsing, but does not stop option injection or unsafe semantics in the child program. A user-controlled executable path is a distinct direct execution risk. A fixed executable with a remote filename argument may still be unsafe if the program accepts special options or loads code from that file. See [OS-01–OS-07](offline-sources.md#os-01) and [process patterns](case-patterns.md#process-execution).

## Indirect mail transport and charset contracts

PHP's `mail()` can launch the configured shell-based mail transport through its fifth argument (`additional_params`). Trace the actual argument, call wrappers, `sendmail_path`, and administrator-controlled `mail.force_extra_parameters`; distinguish a shell-based sendmail path from a transport that does not invoke that shell. Do not equate attacker control of subject or body with control of process arguments.

For `escapeshellcmd()` and `escapeshellarg()`, inspect the final executed command, PHP release, OS and both producer and receiving shell's character interpretation (not just HTTP input encoding). Inspect `setlocale`, process `LC_CTYPE`, inherited `LANG`/`LC_ALL`, FPM pool, Docker/worker configuration and Windows code-page settings; separate observations from deployment assumptions. Encoding or concatenation after an escape operation is a new parser boundary. A fixed executable and structured argv with no shell is preferable, but still validate child options.

[PHP maintainer case CVE-2026-128988](offline-sources.md#os-28) documents a conditional failure when multi-byte character interpretation and shell parsing differ. Treat affected dependency plus a lexical match as candidate only; require externally influenced data, effective execution consumer and relevant runtime conditions. Matching C/UTF-8 locales exclude that documented trigger, not general command/option injection. Some platform/charset mismatches remain constrained even after the fix; verify the exact deployed contract.

## Candidate threshold

At least one value with a plausible remote or network-controlled origin reaches process construction. Then establish whether it changes executable behavior. If the source is a trusted constant, a validated enum mapped to fixed values, or a data argument whose target semantics are safe, do not label shell injection. If only a dangerous process API is visible, report an incomplete candidate until the source and interpretation are known.

## Controls to verify

- Prefer a non-process library where practical.
- Use a fixed executable and fixed option structure; pass distinct arguments without shell mode.
- Validate values against the invoked program's accepted domain, including whether leading option markers or special file/URL schemes carry meaning.
- Use a trusted working directory and controlled environment; consider inherited variables that change runtime/module loading.
- Avoid string shell helpers. If a shell feature is essential, verify context-specific escaping for the exact shell/platform and separately validate the target program's argument semantics.
- Run with least privilege and avoid secrets in command-line arguments. These controls reduce consequences but do not prove the flow safe.

## Common false positives and incomplete reports

- `ProcessBuilder`/`Symfony Process`/`subprocess.run([...])` with no shell does not alone establish shell injection.
- `execFile` differs from shell-based APIs only if the actual option configuration leaves shell mode disabled and the executable semantics are safe.
- A library may spawn internally, so inspect its documented API/version and wrapper path.
- A command used only in a local developer tool is not a remote RCE path without application-controlled reachability.
- A sanitized argument can still select a dangerous option. Conversely, a raw argument that the child treats strictly as data is not automatically command execution.
- An error or return-code difference alone is not proof of arbitrary execution.

Use the [report standard](report-standard.md) to name the exact parser boundary, not just the API call.

## Configuration-selected executable

A connection string can be a serialized configuration object, not simply a destination. Trace its scheme, query or embedded options through parser, defaults, object/URL variants, transport/strategy selection and nested process wrappers. A nominal network protocol can dispatch to a process-backed implementation if untrusted options are accepted by the factory. Check the effective executable path and argument vector independently of shell parsing. Selecting an executable is dangerous even when `shell: false`; ordinary data arguments to a fixed trusted executable need separate semantic analysis.

For remote service integrations, identify who may submit or persist connection settings, whether the same values reach a send/test/job operation, the strategy chosen by the actual version, and process identity. Prefer a narrowly validated schema of allowed connection fields, construct a typed configuration without forwarding an untrusted full URL or option object, and keep strategy, executable and security policy under trusted control. Confirm there is no later arbitrary-option merge. If the code only constructs a fixed SMTP transport from typed fields, or configuration is exclusively deployment-controlled, the specific remote process path is not established. Missing dispatch/version or trigger is incomplete, not evidence of arbitrary execution.

[Nodemailer maintainer report](https://github.com/nodemailer/nodemailer/security/advisories/GHSA-7pv9-32cg-2c45) (consulted 2026-12-28) illustrates a URL configuration converted into transport options prior to dispatch; see [offline source notes](offline-sources.md#nodemailer-url-transport-dispatch). This mechanism does not require prior prototype pollution.
