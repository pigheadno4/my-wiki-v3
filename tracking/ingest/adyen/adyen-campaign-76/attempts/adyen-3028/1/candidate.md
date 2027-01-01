---
title: "Adyen Balance Platform API v2: DELETE /transactionRules/{transactionRuleId}"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/delete/transactionRules/(transactionRuleId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/delete/transactionRules/(transactionRuleId)/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/delete/transactionRules/(transactionRuleId)/2026-11-03.md"
tags: [adyen, balance-platform, issuing, transaction-rules, api]
---

## Overview

The 2026-12-27 Balance Platform API v2 TEST reference documents DELETE /transactionRules/{transactionRuleId}. The caller identifies one rule by its required string path ID. No request body, credential role or deletion precondition is specified. HTTP 200 confirms request success and describes the returned rule. It does not establish propagation timing, later rule evaluation or payment outcomes (lines 5–33, 150–171).

## Key takeaways

The 200 response requires description, entityKey, interval, reference, ruleRestrictions and type. Within interval, type is required. The rule id and both entityKey children are optional (2026-12-27, lines 27–48, 127).

Rolling and sliding intervals require duration, capped at 90 days or equivalent. Minutes and hours are restricted to sliding intervals. The time zone defaults to UTC, although fixed resets are described in CET (lines 34–42).

The restriction description requires a value and operation for each condition, but nested rows mark only operation required. The countries example illustrates anyMatch. It does not specify a complete blocking rule (lines 48–63).

The response lists limitUsage alongside blockList, maxUsage, velocity and bypass. The aggregation guidance names only velocity and maxUsage and defaults to paymentInstrument at or below the entityKey level (lines 27, 127).

> [!warning] Contradiction
> Conflict in the documented scope of enforceSCA. On 2026-11-03, line 43 allowed it only for authentication. On 2026-12-27, line 43 also allows authorization. Both retain the 3D Secure prompt and decline on failure or timeout. The requestType list and authorization default stayed the same (both captures, line 47). The 2026-12-27 type row adds limitUsage and replaces the 2026-11-03 inline definitions with a reference to rule types (both captures, line 127). November explicitly required overridesRule and empty ruleRestrictions for bypass despite the general one-or-more condition description. December retains that general description and the optional overridesRule field but omits the bypass instructions (both captures, lines 44, 48, 127). This does not establish that the exception ended. The 2026-11-03 wiki summary overstated the inclusion of id in a successful response. Both tables mark id optional, although both examples include it (2026-11-03 and 2026-12-27, lines 33, 263). The TEST endpoint, path input, response codes and examples are unchanged (both captures, lines 5–26, 130–332). Neither capture establishes when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03-captured Balance Platform API v2 reference documents `DELETE /transactionRules/{transactionRuleId}` to delete one transaction rule identified by its unique `transactionRuleId`. The captured server is the TEST base `https://balanceplatform-api-test.adyen.com/bcl/v2`. The `latest` documentation route and this snapshot do not establish live availability or a particular caller's access. See [[adyen]] and [[adyen-issuing]].

### Key takeaways · 2026-11-03

- The only documented request parameter is the required string path `transactionRuleId`. This page specifies no request body, query parameter, idempotency key, caller role, or endpoint-specific deletion precondition.
- The documented 200 response says the request succeeded and gives a transaction-rule representation, including its scope (`entityKey`), `id`, `reference`, `type`, restrictions, interval, optional status and outcome fields. The table marks `description`, `entityKey`, `interval`, `reference`, `ruleRestrictions` and `type` required in that **response**; `interval.type` is required within its object. They are not DELETE inputs. The success example depicts a velocity rule for a payment-instrument group and does not establish the pre-delete or subsequent state of any real rule.
- The response schema's rule configuration spans `blockList`, `maxUsage`, `velocity` and `bypass`; request types include authorization, authentication, tokenization and bank transfer. The schema describes conditional rolling/sliding duration, the 90-day equivalent maximum, aggregation default, outcome restrictions, and active/inactive evaluation dates. These describe returned rule fields and do not impose a DELETE payload or promise how deletion propagates to future evaluations.
- Authentication and authorization failures are documented as 401 and 403; 400, 422 and 500 are also listed. The generic 422 and 500 JSON examples describe payment-instrument operations, so they are not endpoint-specific deletion conditions. This page does not specify reversal, retry, asynchronous completion, propagation timing, version/conflict behavior or payment outcome. A 200 deletion response should not be read as evidence of a card authorization, settled funds, or current account eligibility.

### Detail locators · 2026-11-03

- Endpoint purpose, TEST base, required path ID and 200 response: pinned raw lines 5–27.
- Returned rule identity, scope, intervals, defaults, conditions, outcomes and lifecycle fields: `## Responses > ### 200 Success`, lines 27–127. These are response-schema fields.
- Error codes and shapes: `## Responses`, lines 130–227. Success and generic-error examples: `## Response examples`, lines 229–331.

### Related · 2026-11-03

- [[adyen-issuing]] — Issuing transaction-rule context.
- [[source-adyen-api-explorer-balanceplatform-latest-post-transactionrules]] — separate create-rule reference.
- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — separate lifecycle guide.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/delete/transactionRules/(transactionRuleId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/delete/transactionRules/(transactionRuleId)/2026-11-03|Balance Platform DELETE transaction rule snapshot]]
