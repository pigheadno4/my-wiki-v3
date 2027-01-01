---
title: "Adyen Balance Platform API v2: POST /transactionRules"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/post/transactionRules"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/post/transactionRules/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/post/transactionRules/2026-09-15.md"
tags: [adyen, balance-platform, issuing, transaction-rules, api]
---

## Overview

The 2026-12-27 Adyen Balance Platform API v2 reference describes how a platform creates scoped transaction rules through POST /transactionRules. Rules can cover one or several Adyen-issued cards. The schema also lists bankTransfer, tokenization and authentication alongside the default authorization request type. Only the TEST server is shown (lines 5–10, 36).

## Key takeaways

The request table requires description, entityKey, interval, reference, ruleRestrictions and type. Both entityKey children are marked optional. Whole-body requiredness is unspecified (lines 14–23, 35–37, 116).

interval.type is required. Rolling and sliding intervals require duration, capped at 90 days or equivalent. Only sliding permits minutes or hours. Fixed resets are described in CET while timeZone defaults to UTC (lines 23–31).

The default hardBlock declines matching transactions. scoreBased requires a score from -100 to 100, excludes bankTransfer and declines the transaction when Adyen’s total exceeds 100. The platform may select enforceSCA only for authentication or authorization requests. When a transaction matches a rule with that outcome, the user receives a 3D Secure prompt. Authentication failure or timeout declines the transaction (lines 32, 36, 113).

Supplying startDate creates an active rule. Otherwise activation sets startDate. Without endDate, evaluation continues until inactivity (lines 19, 114–115). HTTP 200 confirms creation, with an optional rule ID. Creation establishes no transaction result (lines 238–252).

> [!warning] Contradiction
> Conflict between the dated enforceSCA restrictions. The 2026-09-15 request and 200 response allowed the platform to select enforceSCA only for requestType authentication (lines 32, 262). The 2026-12-27 tables also allow authorization (lines 32, 262). Both describe a 3D Secure prompt when a transaction matches a rule with that outcome and decline on authentication failure or timeout. Neither processingTypes list establishes an exemption policy (both dates, lines 80–82, 310–312).
>
> On 2026-09-15, lines 116 and 346 described blockList as declining matching transactions, maxUsage as accumulating amounts or transaction counts over the payment instrument’s lifetime and velocity as accumulating them over a specified interval. Both accumulation descriptions said to decline when the specified limits were met. Bypass required the overridden rule ID in overridesRule and an empty ruleRestrictions object. On 2026-12-27, lines 116 and 346 add limitUsage and replace the individual definitions with a guide reference. The December API reference does not define a lifetime for limitUsage or settle exact-limit behavior for maxUsage or limitUsage. Both dates still name only velocity and maxUsage in the aggregationLevel descriptions (lines 17, 246). The optional overridesRule marker and general requirement for one or more conditions remain unchanged (both dates, lines 33, 37, 263, 267). December leaves the bypass exception unresolved. Its omission does not establish that the earlier requirements were withdrawn.
>
> The earlier wiki summary of the 2026-09-15 capture overstated lines 38–112 as covering all available restrictions. Both 2026-09-15 and 2026-12-27 document the restrictions listed in this reference without establishing an exhaustive inventory. On both dates, the parent prose requires a value and an operation, while nested rows mark operation required and value optional (lines 37–40, 50–52, 267–270, 280–282). This corrects the wiki’s reading of unchanged evidence. The request and response examples are unchanged and establish neither runtime validation nor a transaction result (both dates, lines 118–237, 448–654).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Balance Platform Configuration API v2 reference describes `POST /transactionRules`, which creates a scoped rule whose conditions and outcome can affect a user's Adyen-issued-card transaction. The request schema also lists `bankTransfer` among `requestType` values; that wider schema scope should not be silently collapsed into card authorization. The only displayed server is the test host `https://balanceplatform-api-test.adyen.com/bcl/v2`. The `latest` documentation URL does not establish current live version or access. See [[adyen]], [[adyen-issuing]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- The request table marks `description`, `entityKey`, `interval`, `reference`, `ruleRestrictions` and `type` required. `entityKey` identifies the resource scope: balance platform, payment-instrument group, account holder, balance account or payment instrument; its two child fields are individually marked optional in the table. The page does not separately state whole-body requiredness.
- `blockList`, `maxUsage`, `velocity` and `bypass` are rule types. For `velocity` or `maxUsage`, `aggregationLevel` must be at or below the `entityKey` hierarchy and defaults to payment-instrument accumulation. `bypass` requires the overridden rule ID in `overridesRule` and an empty `ruleRestrictions` object, despite that field's general description saying it contains one or more conditions.
- `interval.type` is required within `interval`; rolling/sliding intervals require `duration`, with a 90-day maximum (or equivalent). Minutes and hours are only allowed for sliding intervals. The request table describes fixed daily/weekly/monthly resets in CET while `interval.timeZone` defaults to UTC; consult the precise schema and companion guide before assuming a reset instant. `interval.dayOfWeek` omits Saturday from its listed values, although the separate `ruleRestrictions.dayOfWeek` includes Saturday.
- Default `requestType` is `authorization`. Default `outcomeType` is `hardBlock`; `scoreBased` requires a `score` from -100 to 100 and is disallowed for `bankTransfer`; `enforceSCA` is only allowed for `authentication`, with failed or timed-out authentication declining the transaction. The three transfer-pattern restrictions `matchingValues`, `sameAmountRestriction` and `sameCounterpartyRestriction` each specify velocity, interval and matching-transaction prerequisites.
- The page says a supplied `startDate` creates the rule active; without one, `startDate` is set when status becomes active. An omitted `endDate` leaves evaluation until status is inactive. The 200 response schema lists a rule `id` as optional, and its illustrative 200 payloads show IDs; 400, 401, 403, 422 and 500 errors are documented. The 422/500 JSON samples concern payment-instrument operations, so they do not define this endpoint's specific failures. A successful create response or illustrative rule payload does not prove that any particular authorization, authentication, bank transfer or funds movement occurred.

### Detail locators · 2026-09-15

- Scope, defaults, interval and outcome conditions: pinned raw `## Parameters > ### Request body`, lines 14–37 and 113–116.
- All available rule restrictions and supported operations: same request-body table, lines 38–112. Note the separate `operation` and `value` rows inside each restriction.
- Four illustrative request payloads: `## Request examples`, lines 118–237; these are examples, not universal rule requirements or transaction-outcome evidence.
- Response fields and statuses: `## Responses`, lines 238–447; response payload examples and generic errors: `## Response examples`, lines 448–654.

### Related · 2026-09-15

- [[adyen-issuing]] — issuing authorization and transaction-rule context.
- [[source-adyen-docs-issuing-authorisation-transaction-rules]] — separate rule-concept guide.
- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — separate lifecycle guide, with its own recorded condition and example conflicts.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/post/transactionRules/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/post/transactionRules/2026-09-15|Balance Platform POST /transactionRules snapshot]]
