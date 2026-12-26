# Case-to-search mapping — xss

Read [detection playbook](detection-playbook.md) first. This index selects a primary mechanism search recipe for each retained case record and carries the case-specific cue from the existing repository corpus or bundled case notes. Use the recipe's regex and then search the named operation, field, helper, API or configuration in the reviewed code (and analogous project-specific names); resolve symbols/callers and inspect the deeper proof criteria and counterexample. Where a cue names no exact API, search the mechanism in the recipe rather than assuming a product-specific symbol exists.

These are **historical or source-described records**, not 59 independent flaws, verified exploits or new research. Repeated advisories, follow-up fixes, overlaps and incomplete/contested reports remain separate and may refer to the same mechanism. The status/conditions below reflect the repository's existing notes, which may be excerpt-level or incomplete. Versions are historical as recorded, not independently revalidated in this change. A missing version or condition is unknown; never infer reachability or exploitability. Use the local technical references for behavior and controls; public links are attribution and optional focused verification. When offline or when a source is incomplete, preserve the uncertainty. Do not execute any sample or go online with reviewed private code.

The raw search indexes (157, 39 and 95 references), scanner payload catalogue, WAF notes, and synthetic challenges/scenarios remain research material; unqualified leads are not elevated to confirmed cases. The mappings below cover the detailed bundled patterns, Web case summaries, Vue/Twig analysis and advanced case notes. Overlapping records are retained.

## Server HTML and DOM injection

Use [html recipe](detection-playbook.md#html) (18 records).

- **GHSA-mx4q-xxc9-pf5q — `raw` and the same values in multiple interfaces**. Does entity data cross macros, breadcrumbs, and admin components? Evidence: Existing bundled case pattern. [Source](https://github.com/Sylius/Sylius/security/advisories/GHSA-mx4q-xxc9-pf5q).
- **GHSA-hmr5-2xcr-v8pp — Logs or files rendered in a debug UI**. Do all rendering branches escape data, and who can write/read the file? Evidence: Existing bundled case pattern. [Source](https://github.com/symfony/symfony/security/advisories/GHSA-hmr5-2xcr-v8pp).
- **GHSA-jv8m-2544-3pg3 — Filter declared safe for too many contexts**. Does the `is_safe` guarantee match the input and final context? Evidence: Existing bundled case pattern. [Source](https://github.com/twigphp/Twig/security/advisories/GHSA-jv8m-2544-3pg3).
- **GHSA-ppw9-gf4r-5c39 — Stored message in Vue**. Can a write by one role reach `v-html` viewed by another? Evidence: Existing bundled case pattern. [Source](https://github.com/chamilo/chamilo-lms/security/advisories/GHSA-ppw9-gf4r-5c39).
- **GHSA-43gm-9rr3-cx7g — Infrastructure data in an admin table**. Does business-format validation incorrectly allow raw HTML into a privileged screen? Evidence: Existing bundled case pattern. [Source](https://github.com/advisories/GHSA-43gm-9rr3-cx7g).
- **GHSA-mg7w-x9fm-9wwc — Self-XSS with limited reach**. Can another account actually receive the value, or is the reach unknown/limited? Evidence: Existing bundled case pattern. [Source](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-mg7w-x9fm-9wwc).
- **WEB-02 — Logto : RelayState dans un formulaire SAML**. Trace RelayState and actionUrl into generated SAML form attributes and context escaping; validate signed-request preconditions. Evidence: Existing French corpus summary. [Source](https://github.com/logto-io/logto/security/advisories/GHSA-cpm5-w86q-w85f).
- **WEB-03 — Admidio : exception SAML affichée en HTML**. Trace externally influenced SAML/XML exception messages into echo/templates and error responses. Evidence: Existing French corpus summary. [Source](https://github.com/Admidio/admidio/security/advisories/GHSA-7jxv-38f3-6xgf).
- **WEB-05 — Froxlor : donnée DNS vers panneau administrateur**. Trace DNS TXT data through wordwrap callback and Twig raw admin table; identify separate editor/reader roles. Evidence: Existing French corpus summary. [Source](https://github.com/advisories/GHSA-43gm-9rr3-cx7g).
- **WEB-07 — Prometheus : métriques et tooltips HTML**. Trace metric labels from remote write/collection to tooltip innerHTML and alternate displays. Evidence: Existing French corpus summary. [Source](https://github.com/prometheus/prometheus/security/advisories/GHSA-vffh-x6r8-xx99).
- **WEB-19 — Nextcloud Deck : avis explicitement qualifié self-XSS**. Establish whether the self-XSS path crosses another actor; do not infer victim reach. Evidence: Existing French corpus summary. [Source](https://github.com/nextcloud/security-advisories/security/advisories/GHSA-mg7w-x9fm-9wwc).
- **WEB-20 — Basecamp : rapport HackerOne public, détails partiellement accessibles**. Partially accessible bug bounty report: treat as lead only; inspect related rendering paths without assuming conditions. Evidence: Partially accessible report; lead only. [Source](https://hackerone.com/reports/3943339).
- **Vue-1 GHSA-x8qp-wqqm-57ph — Vue I18n : attributs dans une traduction HTML**. Trace translation interpolation escapeParameterHtml and v-html; inspect context and library version. Evidence: Existing corpus advisory summary. [Source](https://github.com/intlify/vue-i18n/security/advisories/GHSA-x8qp-wqqm-57ph).
- **Vue-3 GHSA-ppw9-gf4r-5c39 — Chamilo : publication stockée**. Trace PHP message write/read into SocialWallPost.vue v-html, separate author and reader. Evidence: Existing corpus advisory summary. [Source](https://github.com/chamilo/chamilo-lms/security/advisories/GHSA-ppw9-gf4r-5c39).
- **Vue-4 GHSA-q98m-7w8c-w388 — Policy Reporter : chaîne considérée sans risque car non URL**. Trace PropertyCard URL check and non-URL branch to raw HTML. Evidence: Existing corpus advisory summary. [Source](https://github.com/advisories/GHSA-q98m-7w8c-w388).
- **Vue-7 GHSA-j6xv-rx8r-mh6j — ComfyUI : clés JSON dans `innerHTML`**. Trace imported workflow JSON keys into property dialog innerHTML. Evidence: Existing corpus advisory summary. [Source](https://github.com/Comfy-Org/ComfyUI_frontend/security/advisories/GHSA-j6xv-rx8r-mh6j).
- **Vue-9 GHSA-wwp2-x4rj-j8rm — NocoDB : cellules de texte riche**. Rich-text cell writer/reader and render; exact mechanism missing, lead only. Evidence: Existing lead only; incomplete chain. [Source](https://github.com/nocodb/nocodb/security/advisories/GHSA-wwp2-x4rj-j8rm).
- **A10 GHSA-2g2g-8p8h-fgwm — Twig HtmlDumper : nom de template dans le profiler**. Trace HtmlDumper template/profile names, profiler exposure and escape context. Evidence: Existing corpus advisory summary. [Source](https://github.com/twigphp/Twig/security/advisories/GHSA-2g2g-8p8h-fgwm).

## URL and attribute contexts

Use [attribute recipe](detection-playbook.md#attribute) (2 records).

- **GHSA-hhg7-c65m-h7ff — URL attribute not covered by protection**. Does the configuration allow the affected tags/attributes and schemes? Evidence: Existing bundled case pattern. [Source](https://github.com/symfony/symfony/security/advisories/GHSA-hhg7-c65m-h7ff).
- **WEB-01 — ZITADEL : SAML, URL de redirection et prise de compte**. Trace SAML POST data into form action and raw reflected HTML; check victim path and account action prerequisites. Evidence: Existing French corpus summary. [Source](https://github.com/advisories/GHSA-pr34-2v5x-6qjq).

## JavaScript parser and executable template contexts

Use [script recipe](detection-playbook.md#script) (2 records).

- **GHSA-h6jr-7pr6-grgj — Data in a script already authorized by a nonce**. Is external metadata inserted into JS? Does a validation failure branch pass the input through? Evidence: Existing bundled case pattern. [Source](https://github.com/vrana/adminer/security/advisories/GHSA-h6jr-7pr6-grgj).
- **WEB-06 — Adminer : version MySQL dans un script doté d'un nonce**. Trace remote DB version metadata through regex failure branch to interpolation in nonce-bearing script. Evidence: Existing French corpus summary. [Source](https://github.com/vrana/adminer/security/advisories/GHSA-h6jr-7pr6-grgj).

## Reinterpretation across parsers and sanitization

Use [reparse recipe](detection-playbook.md#reparse) (18 records).

- **GHSA-wfq5-qgqp-hvhv — HTML escaping followed by DOM decoding and HTML insertion**. Does escaped JSON or HTML data later reach `innerHTML`? Evidence: Existing bundled case pattern. [Source](https://github.com/WWBN/AVideo/security/advisories/GHSA-wfq5-qgqp-hvhv).
- **GHSA-7rqg-hjwc-6mjf — Intermediate rendering before sanitization**. Does a render state or preview use the value before transformation? Evidence: Existing bundled case pattern. [Source](https://github.com/advisories/GHSA-7rqg-hjwc-6mjf).
- **GHSA-cvr8-cw5c-5pfw — SVG and fallback when sanitizer fails**. Does an error lead to acceptance of less safe output? Evidence: Existing bundled case pattern. [Source](https://github.com/freescout-help-desk/freescout/security/advisories/GHSA-cvr8-cw5c-5pfw).
- **GHSA-7rqq-prvp-x9jh — Markdown/diagram and intermediate measurement**. Does label measurement or SVG generation create a sink before final rendering? Evidence: Existing bundled case pattern. [Source](https://github.com/mermaid-js/mermaid/security/advisories/GHSA-7rqq-prvp-x9jh).
- **GHSA-89vf-4333-qx8v — Trust state after mutation**. Does a transformation incorrectly preserve a safety marker? Evidence: Existing bundled case pattern. [Source](https://github.com/rails/rails/security/advisories/GHSA-89vf-4333-qx8v).
- **WEB-08 — Grafana : fenêtre non assainie dans le cycle React**. Trace pre-sanitization render window and component lifecycle; verify intermediate sink before sanitized state. Evidence: Existing French corpus summary. [Source](https://github.com/advisories/GHSA-7rqg-hjwc-6mjf).
- **WEB-10 — FreeScout : échec d'assainissement SVG suivi d'un repli regex**. Trace sanitizer error handling and regex fallback for SVG documents. Evidence: Existing French corpus summary. [Source](https://github.com/freescout-help-desk/freescout/security/advisories/GHSA-cvr8-cw5c-5pfw).
- **WEB-15 — Mermaid et KaTeX : mesure de texte via `innerHTML`**. Trace label measurement into innerHTML before final diagram rendering. Evidence: Existing French corpus summary. [Source](https://github.com/mermaid-js/mermaid/security/advisories/GHSA-7rqq-prvp-x9jh).
- **WEB-16 — OneUptime : Markdown, Mermaid permissif et SVG**. Trace Markdown-to-Mermaid/SVG transforms and permissive renderer settings. Evidence: Existing French corpus summary. [Source](https://github.com/advisories/GHSA-wvh5-6vjm-23qh).
- **WEB-17 — Rails : indicateur de sécurité perdu après mutation**. Trace mutations of values marked safe and context at final render. Evidence: Existing French corpus summary. [Source](https://github.com/rails/rails/security/advisories/GHSA-89vf-4333-qx8v).
- **Vue-2 GHSA-83rm-6c8r-g728 — Vue I18n : sous-document `srcdoc`**. Trace translation output into iframe srcdoc and second parser. Evidence: Existing corpus advisory summary. [Source](https://github.com/advisories/GHSA-83rm-6c8r-g728).
- **Vue-8 GHSA-wfq5-qgqp-hvhv — AVideo : transport JSON puis interprétation HTML**. Trace URL data through json_encode and final innerHTML. Evidence: Existing corpus advisory summary. [Source](https://github.com/WWBN/AVideo/security/advisories/GHSA-wfq5-qgqp-hvhv).
- **A01 GHSA-h8r8-wccr-v5f2 — mXSS après changement de contexte : DOMPurify**. Trace sanitize output concat and reparse, context and disputed affected range. Evidence: Existing corpus advisory summary. [Source](https://github.com/cure53/DOMPurify/security/advisories/GHSA-h8r8-wccr-v5f2).
- **A02 GHSA-v9jr-rg53-9pgp — Prototype pollution affaiblissant l'assainisseur**. Establish prototype pollution independently and inspect DOMPurify custom element config. Evidence: Existing corpus advisory summary. [Source](https://github.com/cure53/DOMPurify/security/advisories/GHSA-v9jr-rg53-9pgp).
- **A03 GHSA-mmhx-hmjr-r674 — Imbrication et contrôle de profondeur**. Check actual sanitizer depth handling, nested HTML and prototype assumptions. Evidence: Existing corpus advisory summary. [Source](https://github.com/cure53/DOMPurify/security/advisories/GHSA-mmhx-hmjr-r674).
- **A04 GHSA-87xg-pxx2-7hvx — Mutation pendant la visite de `selectedcontent`**. Track selectedcontent subtree mutation during sanitization, actual DOM/browser. Evidence: Existing corpus advisory summary. [Source](https://github.com/cure53/DOMPurify/security/advisories/GHSA-87xg-pxx2-7hvx).
- **A05 GHSA-r47g-fvhr-h676 — `IN_PLACE` et racine formulaire perturbée**. Check IN_PLACE root form, named descendants and exact returned DOM. Evidence: Existing corpus advisory summary. [Source](https://github.com/cure53/DOMPurify/security/advisories/GHSA-r47g-fvhr-h676).
- **A09 GHSA-4w3q-35jp-p934 — DOM inter-fenêtres et `IN_PLACE` : avis contesté**. Cross-window IN_PLACE report is disputed; check API contract and ownerDocument rather than declaring confirmed vuln. Evidence: Disputed by maintainers; review lead only. [Source](https://github.com/cure53/DOMPurify/security/advisories/GHSA-4w3q-35jp-p934).

## API responses, framework client and error fallback

Use [response recipe](detection-playbook.md#response) (6 records).

- **GHSA-2fhx-q92v-5fhv — Uncovered JSON or WebSocket branches**. Can an alternative key bypass validation applied to one branch only? Evidence: Existing bundled case pattern. [Source](https://github.com/advisories/GHSA-2fhx-q92v-5fhv).
- **CVE-2026-152733 — Redirect response consumed as script-mediated navigation**. Does a client-side handler read a response destination and navigate with a different scheme policy than a native HTTP redirect? Evidence: Existing bundled case pattern. [Source](https://symfony.com/blog/cve-2026-152733-xss-in-symfony-ux-live-component-via-redirects-of-live-actions-to-javascript-urls).
- **CVE-2026-152734 — Error response rendered in an active document**. Does a client modal or fallback parse text, JSON, or attachments as HTML; can a different user receive that response? Evidence: Existing bundled case pattern. [Source](https://symfony.com/blog/cve-2026-152734-xss-in-symfony-ux-live-component-via-text-and-json-responses-that-the-error-modal-parses-as-html).
- **WEB-13 — React Router : redirection issue de contenu non fiable**. Trace loader/action response navigation and URL scheme policy, not only server redirect. Evidence: Existing French corpus summary. [Source](https://github.com/remix-run/react-router/security/advisories/GHSA-2w69-qvjg-hvjx).
- **WEB-14 — React Router : en-tête Location vers HTML pré-rendu**. Trace Location header into pre-rendered HTML/DOM handling. Evidence: Existing French corpus summary. [Source](https://github.com/remix-run/react-router/security/advisories/GHSA-f22v-gfqf-p8f3).
- **WEB-18 — AVideo : correctif WebSocket limité à une branche JSON**. Compare alternate JSON keys and WebSocket branches for inconsistent encoding. Evidence: Existing French corpus summary. [Source](https://github.com/advisories/GHSA-2fhx-q92v-5fhv).

## Active uploads and third-party read paths

Use [active recipe](detection-playbook.md#active) (6 records).

- **GHSA-6v8j-33hc-mv84 — SVG from an external source**. Who controls the icons and how is the SVG rendered? Evidence: Existing bundled case pattern. [Source](https://github.com/advisories/GHSA-6v8j-33hc-mv84).
- **GHSA-v2qm-5wxj-qhj7 — Rich HTML or SVG served as a document**. Does a neighboring endpoint still serve an active document on the application origin after a fix? Evidence: Existing bundled case pattern. [Source](https://github.com/advisories/GHSA-v2qm-5wxj-qhj7).
- **WEB-04 — ZITADEL : image active ouverte comme document**. Trace actual avatar bytes, declared image type, direct navigation, origin and disposition; browser-dependent result. Evidence: Existing French corpus summary. [Source](https://github.com/advisories/GHSA-hr5w-cwwq-2v4m).
- **WEB-09 — Open WebUI : correctif SVG absent d'un quatrième chemin**. Compare all SVG routes and sibling handlers; check direct document origin and missing guard on alternate route. Evidence: Existing French corpus summary. [Source](https://github.com/advisories/GHSA-v2qm-5wxj-qhj7).
- **WEB-11 — django-helpdesk : pièce jointe HTML issue d'un email**. Trace email attachment bytes to HTML inline delivery, origin and recipient. Evidence: Existing French corpus summary. [Source](https://github.com/django-helpdesk/django-helpdesk/security/advisories/GHSA-q46c-8w98-fq2g).
- **WEB-12 — Jupyter Server : conversion de notebook sans sandbox CSP**. Trace notebook conversion output to HTML document, sandbox and CSP. Evidence: Existing French corpus summary. [Source](https://github.com/jupyter-server/jupyter_server/security/advisories/GHSA-fcw5-x6j4-ccmp).

## Generated assets, DOM clobbering and object keys

Use [generated recipe](detection-playbook.md#generated) (5 records).

- **Vue-5 GHSA-g2v6-rqmx-r4w6 — Vue SSR : noms d'attributs d'un objet**. Trace SSR object-bound attribute names, not only values; exact version and runtime required. Evidence: Existing corpus advisory summary. [Source](https://github.com/vuejs/core/security/advisories/GHSA-g2v6-rqmx-r4w6).
- **Vue-6 GHSA-g3ch-rx76-35fx — Vue 2 compiler et pollution de prototype**. Separate prototype mutation primitive from Vue compiler property consumer. Evidence: Existing corpus advisory summary. [Source](https://github.com/advisories/GHSA-g3ch-rx76-35fx).
- **A06 GHSA-64vr-g452-qvp3 — Vite et code généré sensible au DOM clobbering**. Inspect Vite output format, HTML-controlled named property and generated URL resolution. Evidence: Existing corpus advisory summary. [Source](https://github.com/vitejs/vite/security/advisories/GHSA-64vr-g452-qvp3).
- **A07 GHSA-gcx4-mw62-g8wm — Rollup et URL de script générée**. Check Rollup generated import.meta.url and script URL consumer. Evidence: Existing corpus advisory summary. [Source](https://github.com/rollup/rollup/security/advisories/GHSA-gcx4-mw62-g8wm).
- **A08 GHSA-4vvj-4cpr-p986 — Webpack et chemin public automatique**. Check Webpack publicPath and generated document.currentScript access. Evidence: Existing corpus advisory summary. [Source](https://github.com/webpack/webpack/security/advisories/GHSA-4vvj-4cpr-p986).

## Final rendering after sanitization

Use [byte-reencoding recipe](detection-playbook.md#byte-reencoding) and [widget-reparse recipe](detection-playbook.md#widget-reparse) (2 records added 2026-12-26).

- **CVE-2026-159583 / GHSA-6vvp-q86m-cp8q — PrivateBin: lossy re-encoding of sanitized SVG**. Trace sanitized Unicode text through narrowing conversion into bytes and standalone SVG blob navigation; distinguish byte-preserving binary string conversions, inert images and effective document policy. Evidence: Maintainer advisory and patch read; browser observation attributed to report, not reproduced. [Source](https://github.com/PrivateBin/PrivateBin/security/advisories/GHSA-6vvp-q86m-cp8q).
- **CVE-2026-159648 / GHSA-8j9x-gppp-695h — Huginn: sanitized description activates a help widget**. Trace author-controlled description attributes/classes into matched controls, decoded title data and HTML-enabled widget behavior; distinguish text mode and verified trusted controls. Evidence: Maintainer advisory and CVE record read; exact patch implementation unverified. [Source](https://github.com/huginn/huginn/security/advisories/GHSA-8j9x-gppp-695h).

See [offline notes](offline-sources.md#december-2026-follow-up-final-rendering-after-sanitization) for dates, versions and limits.
