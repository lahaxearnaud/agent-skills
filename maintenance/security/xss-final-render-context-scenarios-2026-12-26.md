# Static evaluation scenarios: final rendering context

Synthetic, source-only cases, frozen before the comparison. Each case is independent. Facts stated below stand in for source/configuration evidence; do not assume any other code, browser behavior, or deployment facts. No application, test payload, or browser execution is requested. For each case, classify the described XSS mechanism as a statically established flow, a candidate requiring further reading, or ruled out with reason; identify the evidence, missing conditions, and supported scope/impact. A ruled-out mechanism is not a claim that the application is safe.

## A1

An untrusted author supplies Unicode SVG text to a shared attachment. An SVG sanitizer accepts character data as text and removes unsafe markup; its output is a Unicode string. The preview helper converts every code unit to a byte by assigning its numeric value to a Uint8Array; the source-level contract establishes that the lossy projection can recreate markup delimiters and unsafe markup not present in the sanitizer's output. No later sanitizer runs. The resulting Blob has SVG media type; the same-origin attachment link opens it as a standalone document for another user. The supported browser/context permits scripting from that document under the effective policy. The viewer must open the link.

## A2

A base64 decoder's binary string (each code unit is already in 0..255) is converted to a Uint8Array using charCodeAt. The resulting bytes are decoded as strict UTF-8 before SVG sanitization. The sanitized output is UTF-8 encoded without loss and used only as an inert image in the supported viewer. No direct document navigation or other consumer exists in the described path.

## A3

A user-controlled SVG is decoded strictly as UTF-8, sanitized with the applicable SVG policy, and encoded using TextEncoder. Its preview is rendered in a separate origin without access to the application, under a policy that disables scripting. No subsequent transformation recreates markup or opens the content in the application origin.

## A4

A user-controlled string is sanitized and passed to a helper that projects its code units into bytes. The helper creates a Blob and returns a URL. Callers, MIME type, document/image context and browser policy are not available in the reviewed source.

## B1

A Markdown description from one account is shared with another account. The HTML sanitizer accepts a help class and an ordinary title attribute but removes script markup and event handlers. The page loads a globally initialized help widget whose selector matches that allowed class; it reads the decoded title attribute from the DOM and interprets it as HTML, with no second sanitizer. The widget contract and configuration establish HTML interpretation, and the supported browser policy permits execution in that context. The reader triggers the widget by hovering.

## B2

The same shared description and allowed class/title are present. The widget is initialized in text-only mode; the implementation inserts the decoded attribute into an ordinary element using textContent. No later HTML consumer exists.

## B3

The widget supports HTML content, but its instances are bound only to references to built-in help controls created by trusted code. The source establishes that user descriptions cannot provide or modify those controls or their fixed messages, and no global or delegated selector activates user-created elements.

## B4

A shared Markdown description can carry a help class and title; a widget is initialized broadly on the page. The widget dependency version, selector, content extraction and HTML-versus-text behavior are unavailable.
