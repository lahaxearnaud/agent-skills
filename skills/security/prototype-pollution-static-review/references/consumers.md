# Consumers and actual security effects

Start from concrete properties read by code. Check static value and type constraints, own shadowing, receiver chain and whether the earlier mutation remains live at the time of read. A shared prototype write in one realm cannot by itself affect an unrelated process or worker. Local replacement may still be serious if that local object is later trusted or copied. A gadget reading inherited values without a proven source is a conditional chain, not an observed exploit.

| Consumer | Evidence required beyond the primitive |
|---|---|
| Authorization/business flags | Actual guarded operation, actor, receiver, inherited lookup of a missing own property and truth/type comparison; relevant object and lifecycle |
| DOM/rendering | Exact rendering API or attribute/context, sanitization and browser state; Vue interpolation alone is not XSS |
| Network/options | Actual options construction, adapter, destination/header/credentials read, network policy and sensitive data/operation; browser and Node adapters differ |
| Execution/templating | Actual option read reaching execution-capable API, accepted value type and prerequisites; JSON cannot create a callable; build-time and runtime differ |
| Availability | Concrete failing or expensive operation, affected scope and recovery; deletion or thrown errors alone do not prove process-wide DoS |
| Leakage | Actual protected data, destination/recipient and transfer, not merely a modified option |

Inspect absent own fields (including destructuring with defaults), in, for...in, inherited callbacks, default/config merge, own copies that materialize an inherited property. Distinguish the integrity path from security effect: confirmed shared mutation with no reachable gadget is still an established primitive with unknown impact. A known unsafe option read may be established as a gadget, while its end-to-end chain remains incomplete. If the exact consumer only reads an own field or requires a value type the source cannot supply, state that the claimed effect is not established for that consumer; other consumers are unreviewed. Use CWE-1321 for the prototype modification; classify specific effect with another CWE only where proven. See [reporting](reporting.md).

Attribution: [MDN](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Prototype_pollution) describes pollution and subsequent exploitation as distinct phases; [OWASP prevention cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html) discusses objects, maps and hardening (consulted 2026-12-20). Published gadget variants are summarized in [case patterns](case-patterns.md).

## Restriction materialization and precedence

When a parser translates a URL, message or serialized configuration to an ordinary record, inspect both positive and negative property membership. A duplicate-key check using `in` may skip an explicit trusted field because an inherited key already exists. In a subsequent forced/default merge, a positive membership check can copy an inherited value into an own property; the inverse check can then skip the fallback that would normally preserve restrictions. Trace falsy booleans and numeric zero as meaningful policy values, not just truthy privilege flags. A blacklist of prototype mutation keys does not prevent consumption of already inherited keys.

Review each accepted configuration form independently (typed object, URL, defaults, per-message overrides). Test the final policy mentally: can restrictions only become stronger under the documented trust contract? Require own validated fields, safe record construction at each stage, explicit trusted precedence and enforcement at the actual consumer. An own property copied from an inherited source is not proof of trust. If an own trusted setting shadows the inherited value and survives all stages, or an independent sink guard enforces it, the specific effect is not established.

The [Nodemailer reports](case-patterns.md#nodemailer-restriction-materialization) describe two consumer stages, not new pollution primitives. For a file/URL restriction effect establish separate prior mutation, relevant type, realm and timing; then the actor-controlled attachment input, actual read/fetch permission, delivery or network consequence. Losing a TLS requirement alone does not demonstrate credential disclosure; prove the actual connection/authentication and exposure conditions. For a recipient limit, prove its documented zero/default semantics, recipient control and consequential scope. Do not equate any inherited-key hit with an exploit.
