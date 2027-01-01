---
title: "GET /paymentInstruments/{id}/transactionRules — List payment-instrument transaction rules | Adyen"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/get/paymentInstruments/(id)/transactionRules"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(id)/transactionRules/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(id)/transactionRules/2026-11-02.md"
tags: [adyen, balance-platform, issuing, payment-instruments, transaction-rules, api-explorer]
---

## Overview

The December 27, 2026 Adyen Balance Platform API reference documents GET /paymentInstruments/{id}/transactionRules on the TEST v2 server. The caller supplies the required payment instrument ID to retrieve associated rule configurations. HTTP 200 confirms request success. The transactionRules array is optional, and the response does not establish rule evaluation or a transaction outcome (lines 5–27).

## Key takeaways

Each returned rule requires description, entityKey, interval, reference, ruleRestrictions and type. Both entityKey children are optional. The interval requires type, with duration required for rolling or sliding intervals and capped at 90 days or equivalent (lines 28–41, 45–47, 76).

The rule types are blockList, maxUsage, limitUsage, velocity and bypass. The aggregationLevel description covers velocity and maxUsage only. It defaults to paymentInstrument and must be at or below the entityKey level (lines 28, 76).

The optional requestType defaults to authorization and outcomeType defaults to hardBlock. Only authentication and authorization allow enforceSCA. Failed or timed-out 3D Secure authentication results in decline (lines 42–46). See lines 47–73 for condition operators and conditional requirements, lines 30 and 74–75 for evaluation dates and status, and lines 79–176 for errors.

> [!warning] Contradiction
> Conflict between the documented enforceSCA restrictions. On 2026-11-02, line 42 allowed only authentication. On 2026-12-27, line 42 also allows authorization. Both retain the same authentication failure and timeout consequences and the same requestType default (both captures, lines 42 and 46). December line 76 adds limitUsage to the four November rule types and replaces their inline descriptions with a reference to further guidance. November line 76 specifically required an empty ruleRestrictions object and the target rule ID in overridesRule for bypass, despite the general one-or-more-condition wording at line 47. December retains the general wording and optional overridesRule field but omits the bypass-specific instructions (2026-11-02 and 2026-12-27, lines 43, 47 and 76). That omission establishes neither a new bypass payload nor a change in enforcement. The November wiki overstated the distinction between entityKey and the path ID. They have different roles, but a payment-instrument entityReference can identify the instrument being queried, and both entityKey children are optional (both captures, lines 17, 31–33 and 187–191). The operation, TEST server, remaining field definitions, error schemas and examples are unchanged (both captures, lines 5–41, 43–75 and 79–305).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This [[adyen]] Balance Platform API Explorer snapshot documents `GET /paymentInstruments/{id}/transactionRules`, which returns a list of transaction rules associated with a payment instrument. The captured server is TEST `https://balanceplatform-api-test.adyen.com/bcl/v2`; the URL says `latest` while the server path identifies `v2`. It reads rule configuration, not transaction decisions. See [[adyen-issuing]] for card and rule context.

### Key takeaways · 2026-11-02

- The only listed input is required string path `id`, the payment-instrument identifier. No query parameters, request body, GET default, pagination or list limit is specified. The 200 response is labeled request success; its `transactionRules` array is optional. Required properties inside an included rule object do not make that top-level array required. [Raw: lines 5–27]
- Within a returned rule, the table requires `description`, `entityKey`, `interval`, `reference`, `ruleRestrictions` and rule `type`; it marks rule `id`, `status`, `outcomeType`, dates and other fields optional. `entityKey` names a resource type and reference for the rule's scope, which can be a balance platform, account holder, balance account, payment-instrument group or payment instrument; it is distinct from the GET path ID. The nested `interval.type` is required if an interval object is included; `duration` is conditionally required for rolling or sliding intervals. [Raw: lines 27–47, 73–76]
- The schema covers `blockList`, `maxUsage`, `velocity` and `bypass` rule types; request types default to authorization and can include authentication, tokenization or bank transfer. `hardBlock` is the default outcome; `scoreBased` and `enforceSCA` have request-type restrictions, and a score-based outcome requires a score from -100 to 100. `aggregationLevel` defaults to payment-instrument level for relevant accumulation rules and must be at the same or a lower hierarchy than `entityKey`. Interval duration is capped at 90 days or equivalent. `matchingValues` and same-amount/counterparty restrictions have velocity-specific prerequisites. See the raw field table for the full condition and operation inventory. [Raw: lines 28–76]

> [!warning] Contradiction
> The `ruleRestrictions` description says the required object contains one or more condition objects [Raw: line 47], while the `bypass` rule description says to leave that object empty and supply `overridesRule` [Raw: line 76]. This GET snapshot does not reconcile the two instructions for a bypass rule; do not infer a valid bypass payload from either sentence alone.

- The example shows two active `blockList` rules under payment-instrument entity keys, one for point-of-sale processing and one for active network tokens. It illustrates schema shape and cannot establish that a real instrument has those rules, that `active` means a specific transaction was evaluated, or that an authorization was declined. [Raw: lines 180–238]
- The page lists 400 request-reading/understanding, 401 authentication, 403 permission, 422 validation and 500 server-processing failures. Generic 422 and 500 examples discuss payment-instrument update/creation, not a transaction-rule GET failure or a rule outcome. [Raw: lines 79–176, 240–304]

### Detail locators · 2026-11-02

- Purpose, TEST v2 server and required path ID: pinned raw lines 5–17.
- 200 response schema, scopes, conditions, intervals, outcomes, defaults and limits: lines 19–76; success example: lines 178–238.
- Error headings/schemas and generic examples: lines 79–176, 240–304.

### Related · 2026-11-02

- [[adyen-issuing]] — issuing card and transaction-rule context.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(id)/transactionRules/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(id)/transactionRules/2026-11-02|GET payment-instrument transaction rules — captured 2026-11-02]]
