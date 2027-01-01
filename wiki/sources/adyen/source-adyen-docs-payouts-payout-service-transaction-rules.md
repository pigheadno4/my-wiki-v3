---
title: "Adyen Payout Service transaction rules"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/transaction-rules"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/transaction-rules/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/transaction-rules/2026-09-15.md"
tags: [adyen, payouts, payout-service, transaction-rules, risk, pilot]
---

## Overview

The 2026-12-27 Adyen Payout Service guide describes automatic declines for third-party bank-account or card payouts. Business-account transaction rules are a limited pilot subject to change. Contact Adyen about participation. The guide specifies bankTransfer for third-party requests without identifying a separate card request type (lines 19–26, 36, 47–53).

## Key takeaways

Choose one balance account, account holder or balance platform per rule. blockList tests the current transfer. velocity aggregates previous payouts within the interval separately for each balance account, converting amounts to the holder’s or platform’s default currency. bypass requires the rule ID and skips that rule for the specified entity (lines 57–98).

For totalAmount and matchingTransactions, Adyen counts all transactions authorized with the balance account within the interval, including those before rule creation and those awaiting capture. Expiry or full cancellation restores both amount and count. Partial cancellation or refund restores only the corresponding amount and leaves the transaction counted (lines 132–139).

All conditions within a rule must match. Any applicable matching hardBlock declines the payout. This is the only selectable outcome. Inspect triggered rules in the linked balancePlatform.transfer.created webhook fields or open the declined payout under Balances > Transfers in Customer Area (lines 143–166).

> [!info] Documentation changes
> On 2026-09-15, lines 132–137 described authorized usage regardless of capture and said expiry or cancellation released the amount or count. The 2026-10-21 summary’s unqualified cancellation wording could imply that partial cancellation restores count. The September passage did not distinguish partial cancellation or address refunds. On 2026-12-27, lines 134–139 explicitly include all balance-account authorizations within the interval, even before rule creation. Expiry or full cancellation restores both amount and count. Partial cancellation and refunds restore only the respective amounts, with count still consumed. Capture remains irrelevant to initial usage. December lines 63–67 add the exact enum spellings blockList, velocity and bypass to the three behaviors already described on September lines 63–65. Pilot status, the bankTransfer instruction and hard-block evaluation remain unchanged (2026-09-15 lines 19–24, 36, 143–157 and 2026-12-27 lines 19–24, 36, 145–159).

## Related

- [[adyen]] · [[adyen-payouts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2022-modified, 2026-09-15-captured [[adyen]] Payout Service-path guide describes rules that evaluate **third-party bank-account or card payout requests** and can decline requests meeting defined conditions. It labels **transaction rules for business accounts** a **limited-availability pilot** whose processes and documentation may change; the page does not prove this feature is enabled for a particular balance platform. A rule decision belongs to payout-request evaluation, not to fund booking, settlement or beneficiary receipt. [[adyen-payouts]]

### Key takeaways · 2026-09-15

- A rule defines **criteria**, **conditions** and an **outcome**. The criteria include request type, rule type, time interval and one balance-platform resource. The page says to set request `type` to **bankTransfer** for third-party payouts even while its overview includes cards; do not infer a distinct card request type or guaranteed card-rule coverage from this page alone. See raw lines 24–53.
- **Blocklist** tests the current request against conditions; **velocity** uses accumulated previous payouts within an interval; **bypass** skips a specified rule for an entity and requires that rule's ID. Bypass is not a general “allow” outcome and does not disable other applicable hard-block rules. Per-transaction, fixed, rolling and sliding windows have different reset/decision behavior. See raw lines 55–80 and 145–157.
- A rule applies to one **balance account**, **account holder** or **balance platform**; each scope expands differently. Velocity totals nevertheless aggregate at the **balance-account level**, and amount aggregation converts payout amounts to the holder/platform default currency. See raw lines 82–96.
- Rule restrictions include counterparty, account/country, description, priority, available-balance percentage, matching-transaction count and total amount. A rule with multiple conditions applies only when **all** match; among multiple applicable rules, **any one** matching `hardBlock` declines the request. The only selectable outcome described is `hardBlock`, not an approval action. See raw lines 98–128 and 141–157.
- For amount/count limits, this page says **authorised** amounts and transactions consume limit even before capture; expiry or cancellation releases the limit. That is a rule-limit accounting claim, not proof of captured, booked or settled payout funds. A rule-declined payout can be inspected in Transfer webhooks via `transactionRulesResult` and `reason: declinedByTransactionRule`, or in Customer Area. See raw lines 130–164.

### Detail locators · 2026-09-15

- **Pilot scope and request-rule setup:** raw lines 19–53.
- **Blocklist, velocity, bypass, time windows and resource scope:** raw lines 55–96.
- **Restriction fields and authorised-limit accounting:** raw lines 98–139.
- **Hard-block hierarchy and decline evidence:** raw lines 141–164.

### Related · 2026-09-15

- [[adyen-payouts]]
- [Create transaction rules](https://docs.adyen.com/payouts/payout-service/transaction-rules/create-and-manage)

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/transaction-rules/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/transaction-rules/2026-09-15|Adyen Payout Service transaction rules — collected 2026-09-15]]
