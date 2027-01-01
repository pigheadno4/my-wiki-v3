---
title: "Adyen Balance Platform API v2 GET account-holder transaction rules"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/get/accountHolders/(id)/transactionRules"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/get/accountHolders/(id)/transactionRules/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/get/accountHolders/(id)/transactionRules/2026-11-02.md"
tags: [adyen, balance-platform, issuing, transaction-rules, api]
---

## Overview

The 2026-12-27 Adyen Balance Platform API v2 TEST reference documents GET /accountHolders/{id}/transactionRules. The caller supplies the required string account-holder ID to retrieve associated rules. A 200 confirms a successful read. The transactionRules array is optional. Retrieval establishes neither rule activation nor a transaction decision (lines 5–27).

## Key takeaways

Each returned rule requires description, entityKey, interval, reference, ruleRestrictions and type. Both entityKey children are optional. The required interval.type determines when conditions apply. Rolling and sliding intervals require interval.duration, capped at 90 days or equivalent (lines 29–41, 45–47, 76).

The type list includes limitUsage. Only velocity and maxUsage are named for aggregationLevel, which defaults to paymentInstrument and must be at or below entityKey in the hierarchy (lines 28, 76).

The requestType default is authorization. When a transaction meets the rule conditions, the default outcomeType hardBlock declines it. A matching enforceSCA rule prompts the user for 3D Secure verification and declines the transaction on authentication failure or timeout. Only authentication and authorization allow enforceSCA. A matching scoreBased rule assigns its required score of −100 to 100. Adyen declines when the total exceeds 100. bankTransfer excludes scoreBased (lines 42, 46, 73).

Restrictions appear at lines 47–72. Error tables cover 400, 401, 403, 422 and 500 (lines 79–176). The generic 422 and 500 examples concern payment-instrument changes and creation (lines 219–245).

> [!warning] Contradiction
> Conflict in the documented conditions for enforceSCA. On 2026-11-02, line 42 allowed it only for authentication. On 2026-12-27, line 42 also allows authorization. Both describe a 3D Secure prompt when the transaction matches the rule and decline if authentication fails or times out.
>
> The 2026-11-02 wiki summary incorrectly applied the −100 to 100 range to scoreBased itself. In both the 2026-11-02 and 2026-12-27 captures, line 73 applies that range to the individual score required for scoreBased. Line 42 specifies decline when the total exceeds 100.
>
> On 2026-11-02, line 76 described blockList, maxUsage, velocity and bypass. For bypass it required the target rule ID in overridesRule and empty ruleRestrictions, an exception to the general one-or-more condition wording at line 47. On 2026-12-27, line 76 adds limitUsage and replaces the individual descriptions with a guide reference. Lines 43 and 47 still mark overridesRule optional and describe one or more conditions. The December reference alone leaves the bypass exception unresolved. It establishes neither removal of the earlier requirements nor how limitUsage operates.
>
> The TEST endpoint, request, other response fields, defaults, error tables and examples are unchanged (2026-11-02 and 2026-12-27, lines 5–41, 43–75, 79–245). Neither capture establishes when any runtime behavior changed.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02 [[adyen]] Balance Platform Configuration API v2 TEST reference describes `GET /accountHolders/{id}/transactionRules`: a read of transaction rules associated with the account holder identified by the required path `id`. Its listed server is `https://balanceplatform-api-test.adyen.com/bcl/v2`. The `latest` documentation URL does not establish current version, live access or account eligibility. See [[adyen-issuing]] for the rule context.

### Key takeaways · 2026-11-02

- The only listed input is the required account-holder path `id`; the page shows no query or request-body parameters (raw lines 12–18). A 200 says the request succeeded and may return an optional `transactionRules` array. This read does not create, update, activate or apply a rule to a specific transaction (raw lines 19–27).
- Returned rule objects describe their own resource scope through `entityKey` (`entityType` and `entityReference`), distinct rule `id`, rule `reference`, `type`, `status`, `requestType`, `ruleRestrictions`, `interval`, `outcomeType`, `score`, start/end dates and optional override ID. The array is optional; within a returned rule, the schema marks `description`, `entityKey`, `interval`, `reference`, `ruleRestrictions` and `type` **Yes**. The children of `entityKey` are individually **No** (raw lines 27–47, 73–76). These are response-field markers, not GET request requirements.
- The rule schema lists `blockList`, `maxUsage`, `velocity` and `bypass` types; `bypass` calls for an `overridesRule` ID and empty restrictions. For velocity/maxUsage, `aggregationLevel` must be no higher than `entityKey` and defaults to `paymentInstrument`. `requestType` defaults to `authorization`; `outcomeType` defaults to `hardBlock`, with `scoreBased` restricted to -100 through 100 and disallowed for `bankTransfer`, while `enforceSCA` is only allowed for `authentication` (raw lines 28, 42–46, 73, 76).
- `interval.type` is marked required within the returned `interval`. Rolling/sliding intervals require `duration`, capped at 90 days or equivalent. The response descriptions give defaults for day of month (1), day of week (Monday), time of day (00:00:00) and time zone (UTC), while fixed daily/weekly/monthly reset wording uses CET. The listed `interval.dayOfWeek` values omit Saturday; consult the table as captured rather than assuming the full week (raw lines 35–41).
- The response schema says that if `startDate` is supplied in a creation request, the rule is automatically created active; omitted `endDate` leaves evaluation until inactive. These describe rule lifecycle fields; this GET response is a readback, not an activation or outcome acknowledgement (raw lines 30, 74–75). Restrictions and operations occupy raw lines 47–72.
- Errors are documented as 400, 401, 403, 422 and 500 (raw lines 79–176). The generic 422 and 500 JSON examples discuss changing a payment instrument's balance account and creating a payment instrument, respectively, so they do not define failures specific to this GET (raw lines 219–244). No idempotency, deletion, propagation or asynchronous outcome is specified here. A returned rule does not prove that it was evaluated for a transaction or that an authorization, bank transfer, booking, settlement or bank receipt occurred.

### Detail locators · 2026-11-02

- Endpoint, purpose, TEST server and required path ID: raw lines 5–17.
- Response object identities, interval/outcome defaults and conditional fields: raw lines 19–47, 73–76.
- All available rule restrictions and operations: raw lines 47–72.
- Error response tables and generic examples: raw lines 79–244.

### Related · 2026-11-02

- [[adyen-issuing]] — rule and Issuing context.
- [[source-adyen-api-explorer-balanceplatform-latest-post-transactionrules]] — separate creation endpoint, with its own request contract.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/get/accountHolders/(id)/transactionRules/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/get/accountHolders/(id)/transactionRules/2026-11-02|GET account-holder transaction rules reference, captured 2026-11-02]]
