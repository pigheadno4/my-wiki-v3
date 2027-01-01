---
title: "Adyen Business Accounts: Use transfer limits"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/use-transfer-limits"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/use-transfer-limits/2026-12-27.md"
  - "adyen/docs/business-accounts/use-transfer-limits/2026-09-15.md"
tags: [adyen, business-accounts, transfer-limits, balance-accounts]
---

## Overview

Adyen Business Accounts lets platforms configure amount limits on users’ outgoing transfers to external bank accounts. A transfer fails if it exceeds an applicable active limit. The guide attributes to EU regulations a duty to offer users limits on outgoing instant transfers. Users choose whether to use them (2026-12-27, lines 19–26, 35–40).

## Key takeaways

Platform limits apply by default. The overview broadly says an account limit overrides any platform defaults. The balance account must be linked to an Adyen business account, and the user must authenticate with SCA for account-level configuration (lines 30–33).

The start defaults to request time. Without an end date, the limit remains valid until overridden. The four statuses are pendingSCA, scheduled, active and inactive (lines 42–56).

Scope selects each transfer or the daily total. Transfer type selects instant priority only or all transfers. Only one scheduled or pendingSCA limit may exist per combination. Delete it first or wait until it becomes active. Its successor overrides it upon activation. The example mistakenly compares TRLI_1 with itself (lines 62–89).

Authorized amounts count even before capture. Cancellation, refund or expiry of an authorization restores the amount. The guide does not explain how authorizations map to outgoing transfers (lines 91–97). Inspect limit declines through Transfer webhooks or Customer Area under Balances > Transfers (lines 99–110).

> [!info] Documentation changes
> On 2026-09-15, lines 93–95 counted authorizations regardless of capture and described releasing the amount or count on expiry or cancellation. On 2026-12-27, lines 93–95 still count authorized amounts regardless of capture and explicitly add refunds alongside cancellation and expiry as reasons to restore the amount. The revised wording no longer mentions releasing a count. It establishes neither a change in count handling nor when refund handling began. Both captures retain the external-transfer amount check, configuration rules and decline reporting (2026-09-15 and 2026-12-27, lines 26–69 and 99–110). Neither explains how authorization releases map to transfer outcomes.

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen Business Accounts guide describes configured amount limits on outgoing external-bank transfers from users' balance accounts. A limit may be configured at balance-platform level as a default or at an individual balance-account level when that balance account is linked to an Adyen business account. A configured limit, its status, and an API response do not prove account opening, transfer execution or beneficiary bank receipt. The guide attributes an EU requirement to offer users a choice to configure limits on outgoing instant transfers; this dated statement is not a current legal determination.

### Key takeaways · 2026-09-15

- The balance-platform limit is described as the default for all balance accounts. A balance-account limit is specific to one account, requires linkage to an Adyen business account and user SCA when configured for that user. The overview says it overrides **any** platform default; the detailed account guide narrows precedence to the same `scope` and `transferType`, leaving other applicable platform limits. Consult that guide and effective-limit readback before assuming all defaults disappear.
- `scope` selects per-transfer versus daily total; `transferType` selects instant-priority only versus all transfers. After creation, the limit becomes `active` at its start, is checked on an outgoing request to an external bank account, and causes failure if the amount exceeds it. It becomes `inactive` after its end. With no start date it defaults to request time; with no end date it remains valid until overridden.
- Limit statuses are `pendingSCA`, `scheduled`, `active` and `inactive`. This overview allows only one scheduled or pendingSCA limit for each `scope`/`transferType` combination at a time, while describing multiple limits with different combinations; after a limit becomes active, a new scheduled limit with the same combination can override it when active. The detailed balance-account guide's `startsAt` row instead says, without that qualification, “You cannot schedule more than one limit in the future” (its raw line 134). The concurrent-future-limit rule therefore remains unresolved across these pages. The overview example also mistakenly compares TRLI_1 with itself where it evidently contrasts TRLI_1 and TRLI_2.
- For declines, the page routes to Transfer webhooks or Customer Area. It names `transactionRulesResult`, `reason: declinedByTransactionRule`, the limit reference and a description containing `transferLimitId`. Its calculation section instead speaks of balance-account **authorizations**, capture and release when an authorization expires or is canceled. That wording is not reconciled with the outgoing-transfer amount check; do not infer a complete transfer counter or bank settlement model from it.

### Detail locators · 2026-09-15

- Raw lines 15–26: purpose, validity/scope/type framing and dated EU statement. `## How it works` (28–40): platform/account hierarchy, Business Account linkage, SCA and active-period failure check.
- `## Transfer limit validity`, `## Transfer limit status`, and `## Transfer limit conditions` (42–89): date defaults, four statuses, scope/type combinations, one pending/scheduled rule, later override and example typo.
- `## Transfer limit calculation` (91–97): authorized amounts, uncaptured authorizations and release wording. `## Get updates when a limit is triggered` (99–110): webhook fields and Customer Area decline path. `## Next steps` (112–126): child configuration and effective-limit guides.

### Related · 2026-09-15

- [[adyen-business-accounts]] — product and resource context.
- [[adyen]] — provider context.
- [[source-adyen-docs-business-accounts-use-transfer-limits-balance-accounts]] — detailed account-level precedence, SCA and effective-limit readback.
- [[source-adyen-docs-business-accounts-view-available-limits]] — available-limit lookup.

## Raw Sources

- [[raw/adyen/docs/business-accounts/use-transfer-limits/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/use-transfer-limits/2026-09-15|Use transfer limits (captured 2026-09-15)]]
