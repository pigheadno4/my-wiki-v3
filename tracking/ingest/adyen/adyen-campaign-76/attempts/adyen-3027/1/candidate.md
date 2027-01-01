---
title: "Adyen Balance Platform API v2: PATCH /transactionRules/{transactionRuleId}"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/patch/transactionRules/(transactionRuleId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/patch/transactionRules/(transactionRuleId)/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/patch/transactionRules/(transactionRuleId)/2026-11-03.md"
tags: [adyen, balance-platform, issuing, transaction-rules, api]
---

## Overview

The 2026-12-27 Adyen Balance Platform API v2 TEST reference describes how an API caller updates an existing transaction rule through PATCH /transactionRules/{transactionRuleId}. The path requires the rule’s unique ID. Send only status to change status alone and preserve all other parameters. For any other change, send all existing resource parameters because omissions remove them (lines 5–21).

## Key takeaways

The request table marks description, entityKey, interval, reference, ruleRestrictions and type required, without separately declaring whole-body requiredness. Both entityKey children are optional. interval.type is required. Rolling and sliding intervals require duration, capped at 90 days or equivalent. Only sliding permits minutes or hours (lines 24–41, 45–47, 126).

The rule types include limitUsage. aggregationLevel still names only velocity and maxUsage, defaults to paymentInstrument and must be at or below entityKey. Restriction prose requires both operation and value, although nested rows mark value optional (lines 27, 47–122, 126).

requestType defaults to authorization. outcomeType defaults to hardBlock. Only authentication and authorization permit enforceSCA, which prompts the user for 3D Secure verification when conditions match. Failure or timeout declines the transaction (lines 42–46). A 200 confirms the update and returns rule configuration. It establishes no transaction outcome (lines 154–168, 259–262).

> [!warning] Contradiction
> Conflict between the 2026-11-03 and 2026-12-27 request and 200 response descriptions. November allowed enforceSCA only for authentication. December also allows authorization (both captures, lines 42 and 178). December adds limitUsage to the four earlier rule types and replaces their inline explanations with a guide reference (both captures, lines 126 and 262). November explicitly required the bypassed rule’s ID in overridesRule and an empty ruleRestrictions object for bypass. December retains the override field and general restriction requirements without repeating that exception (lines 43–47, 126, 179–183 and 262). The omission establishes neither repeal nor continued enforcement. Neither December type row specifies what happens at an exact lifetime limit.
>
> The 2026-11-03 wiki’s statement that omitting endDate means evaluation continues until deactivation was too broad for a status-only PATCH. Both captures distinguish a rule with no endDate from a status-only request that preserves an existing endDate (2026-11-03 and 2026-12-27, lines 9–11 and 29). The TEST endpoint, property markers, defaults, response codes and examples otherwise remain unchanged (both captures, lines 5–41, 43–125, 128–177, 179–261 and 265–469). The examples do not establish a runtime change or rollout date.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03 snapshot of the Balance Platform API reference describes `PATCH /transactionRules/{transactionRuleId}` for updating an existing transaction rule. It shows the v2 TEST server `https://balanceplatform-api-test.adyen.com/bcl/v2`; the `latest` URL does not establish live access or a current deployed version. A rule can apply to a balance platform, payment-instrument group, account holder, balance account or payment instrument, and `requestType` also includes bank transfers. See [[adyen]], [[adyen-issuing]] and [[adyen-platforms]].

### Key takeaways · 2026-11-03

- `transactionRuleId` is the required path identifier of the rule being updated. To change only `status`, send only `status`; unspecified parameters stay unchanged. For any other update, the page says to send all existing resource parameters, because omitted parameters are removed. This special status-only instruction must be read alongside the request table's required-property labels; the page does not separately state whole-body requiredness.
- The request table marks `description`, `entityKey`, `interval`, `reference`, `ruleRestrictions` and `type` required. The `entityKey` object scopes the rule and its `entityReference` and `entityType` children are individually labeled optional. Within `interval`, `type` is required. The `ruleRestrictions` prose says each included condition object must have both a `value` and an `operation`, while the nested rows mark `operation` required and `value` optional. Treat this as an unresolved requiredness conflict, not permission to omit a condition value; consult the raw table for each restriction's operations and values.
- Rule types are `blockList`, `maxUsage`, `velocity` and `bypass`. For `bypass`, provide the overridden rule `id` in `overridesRule` and leave `ruleRestrictions` empty, qualifying the general description that it contains conditions. `aggregationLevel` applies to `velocity` and `maxUsage`, must be at or below `entityKey` in the hierarchy, and defaults to `paymentInstrument`.
- `requestType` defaults to `authorization` and can be `authentication`, `tokenization` or `bankTransfer`. `outcomeType` defaults to `hardBlock`; `scoreBased` needs `score` between -100 and 100 and is unavailable for `bankTransfer`; `enforceSCA` is limited to `authentication`. Rolling/sliding intervals require `duration`, capped at 90 days or equivalent; minutes/hours are allowed only for sliding. The fixed-reset descriptions use CET while `timeZone` defaults to UTC, so do not infer one universal reset instant.
- `startDate`, `endDate` and `status` describe rule evaluation timing/state. The request table describes `startDate` defaults and automatic active status specifically when creating a rule; this PATCH reference does not establish that supplying `startDate` activates an existing rule. If no `endDate` is supplied, the table says evaluation continues until the rule status is set to inactive. The 200 response is a returned rule configuration with optional `id` and `status`; 400, 401, 403, 422 and 500 are documented failures. The 422 and 500 generic JSON examples describe payment-instrument operations, so they do not define a transaction-rule-specific failure. A 200 update or the inactive sample does not establish a particular rule evaluation, authorization, authentication, transfer, booking or settlement.

### Detail locators · 2026-11-03

- Endpoint purpose, replacement behavior, TEST base and path ID: pinned raw lines 5–21.
- Request properties, scope, intervals, outcomes and defaults: `## Parameters > ### Request body`, lines 24–47 and 123–126.
- All restriction objects, their operations and conditional velocity prerequisites: same request-body table, lines 48–122.
- Illustrative request, which includes fields beyond `status`: `## Request examples > ### updateTransactionRuleStatus`, lines 128–153. This does not negate the status-only instruction or prescribe every update payload.
- Success response and rule fields: `## Responses > ### 200 Success`, lines 154–262. Error schemas: lines 265–362; illustrative success and generic failure payloads: `## Response examples`, lines 364–468.

### Related · 2026-11-03

- [[adyen-issuing]] — issuing and transaction-rule context.
- [[source-adyen-api-explorer-balanceplatform-latest-post-transactionrules]] — separately captured create operation.
- [[source-adyen-docs-issuing-authorisation-transaction-rules]] — separate conceptual guide.
- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — separate lifecycle guide.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/patch/transactionRules/(transactionRuleId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/patch/transactionRules/(transactionRuleId)/2026-11-03|PATCH transaction rule, 2026-11-03 capture]]
