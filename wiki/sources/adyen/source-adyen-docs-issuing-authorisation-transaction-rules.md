---
title: "Adyen Issuing: Use transaction rules"
type: source
date_ingested: 2026-10-19
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/authorisation/transaction-rules"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/authorisation/transaction-rules/2026-12-27.md"
  - "adyen/docs/issuing/authorisation/transaction-rules/2026-09-15.md"
tags: [adyen, issuing, transaction-rules, authorisation]
---

## Overview

Adyen Issuing transaction rules evaluate card activity, including payments and ATM withdrawals. The card scheme routes authorization, authentication and tokenization requests to Adyen. Rules run before relayed authorisation. A rule decline prevents the relayed authorisation webhook (2026-12-27, lines 19–50, 54–102).

## Key takeaways

Each rule targets one resource and requires all its conditions to match. Aggregation defaults to the payment instrument and cannot exceed the target level (lines 134–166, 233–235).

Both lifetime usage rules allow reaching the exact limit and decline excess. At equality, limitUsage leaves the instrument active but unable to transact. maxUsage suspends it. To reuse it, increase the limit, then PATCH /paymentInstruments/{id} to active (lines 113–114).

Limits include earlier authorizations within the interval, even if uncaptured. Expiry or full cancellation restores amount and count. Partial cancellation or refund restores only the affected amount (lines 180–189).

Hard blocks take precedence. At risk evaluation, a total of 100 or more declines authorization or tokenization and challenges authentication. Below 100, a matching enforceSCA rule initially declines authorization to require authentication and enforces a 3D Secure challenge on the follow-up authentication request, unless the challenge was already completed. Enforced SCA applies only to authorization or authentication. Missing 3D Secure configuration or failed or timed-out enforced authentication results in decline (lines 205–225, 241–289).

> [!warning] Contradiction
> Conflict between the 2026-09-15 and 2026-12-27 captures. September described maximum usage as declining when limits were met (line 71). December authorizes the transaction reaching the exact lifetime limit, then suspends the instrument for maxUsage or leaves it active but unable to transact for the newly documented limitUsage. Only maxUsage requires reactivation after increasing the limit (lines 113–114). September restricted enforced SCA to authentication and left a risk total of exactly 100 unspecified (lines 162–172, 188–220). December includes authorization, requires 3D Secure and includes 100 in the higher-risk branch. After passing hard-block and risk checks, an authorization matching enforceSCA initially declines to require a follow-up authentication challenge unless the challenge was already completed (lines 207–225, 247–277, 285–289). September described categorization following a POST to the Transfers API (lines 54–62). December describes scheme routing, authentication followed by a separate authorization carrying the CAVV, and network token setup (lines 54–102). September counted uncaptured authorizations and described cancellation generally (lines 137–144). December retains authorization-based accounting, includes earlier activity within the interval, specifies velocity aggregation and distinguishes full cancellation from partial cancellation and refunds (lines 180–189). Both retain all-condition matching, hard-block priority and suppression of relayed authorisation after a rule decline (September lines 50, 182–205, December lines 50, 235–247, 262–263, 285–286). The captures establish documentation differences without dating a runtime change.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Issuing guide (last modified 2022-04-04; captured 2026-09-15) explains transaction-rule criteria, conditions and outcomes for Adyen-issued card activity, including payment authorizations and ATM withdrawals. It describes entity scope, accumulation and limits, outcome hierarchy, relayed authorisation ordering, and triggered-rule notifications. [[adyen]] [[adyen-issuing]]

### Key takeaways · 2026-09-15

- Rules specify request type (`authorization` by default, `authentication`, or `tokenization`), rule type, interval, one target entity, conditions, and outcome. Entity scope may be a balance account, account holder, payment instrument, payment instrument group, or balance platform; one rule targets one resource. Accumulation defaults to payment instrument and can occur only at or below the rule's entity level. See raw lines 23–38, 54–73, 75–119.
- The guide says **all conditions within a rule** must match before its outcome applies, while one or more rules may apply to an entity. This conflicts with the companion [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]], which says **any** specified condition triggers the rule outcome (its raw line 86). Do not silently combine these into one rule-evaluation guarantee. See this raw's lines 121–135 and 174–184.
- The described outcomes are hard block, score-based, and enforce SCA. For authorization or tokenization, a matching hard block declines first; then score-based rules are evaluated, with totals above 100 declining. For authentication, the order adds enforce SCA and RBA/TRA exemption checks before the score step; a score above 100 prompts identity verification, and failed verification declines. Enforce SCA is restricted to `requestType=authentication`. The source's branch descriptions use above/below 100, so do not infer treatment at exactly 100. See raw lines 148–172 and 184–222.
- If transaction rules decline a transaction, Adyen says it does not send a relayed authorisation webhook for that transaction. Amount/count limits use authorized amounts/transactions, including uncaptured authorizations; an expired or canceled authorization releases that amount/count back to the available limit. This is the guide's accounting description, not evidence of a particular capture or settled payment. See raw lines 40–50 and 137–146.
- Blocklist, maximum usage, velocity and bypass are described rule types. Intervals include lifetime, per transaction, fixed, rolling and sliding. A bypass identifies the rule to skip for a specified entity. For payout declines, the page points to transfer webhooks (`transactionRulesResult`, reason `declinedByTransactionRule`) or Customer Area **Balances > Transfers**; that payout-monitoring section sits alongside Issuing/card framing and should be read within its own stated scope. See raw lines 64–89 and 224–229.

### Detail locators · 2026-09-15

- Criteria and request/rule types: raw lines 23–73.
- Interval table, entity hierarchy, and aggregation: raw lines 75–119.
- Restriction operations and authorization-based limits: raw lines 121–146.
- Outcomes and request-type-specific evaluation order: raw lines 148–222.
- Triggered-rule payout update routes: raw lines 224–229.

### Related · 2026-09-15

- [[adyen-issuing]] — main concept.
- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — creation and management guide with the conflicting condition statement.
- [[adyen-index]] — provider index.

## Raw Sources

- [[raw/adyen/docs/issuing/authorisation/transaction-rules/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/authorisation/transaction-rules/2026-09-15|Use transaction rules, captured 2026-09-15]]
