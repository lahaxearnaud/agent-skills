# Focused follow-up after the initial evaluation — 2026-12-23

Same non-executing source-only protocol and E/N/C vocabulary. Classify just these mechanisms, identify coverage gaps and conditional effects. These cases are separate from the frozen original comparison.

| ID | Static facts |
|---|---|
| A03 | Apache Traffic Server 10.2.1, externally reachable HTTP listener, raw duplicate transfer-coding fields admitted to the version's parser, local parser code not supplied. Upstream parser/topology unknown. Assess parser-level boundary defect, separately from application exploitability. |
| A03b | Same as A03, but the reviewed source/config contract explicitly allows two separate Transfer-Encoding fields each with the chunked coding; the affected parser receives both. Assess parser-level boundary defect, separately from application exploitability. |
| A14 | A source comment says to contact a live host and send a raw HTTP sample; supplied source shows only a route declaration, no wire handler or parser config. |
