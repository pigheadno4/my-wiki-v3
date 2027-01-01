---
title: "Adyen payments lifecycle statuses"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/account/payments-lifecycle"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/payments-lifecycle/2026-12-27.md"
  - "adyen/docs/account/payments-lifecycle/2026-09-15.md"
tags: [adyen, payment-lifecycle, customer-area, statuses, reconciliation]
---

## Overview

Adyen’s Customer Area guide explains payment statuses and when merchants should act. Any Adyen payments integration qualifies for tracking. Users need View payments or View key payments data. Select the PSP reference to see the payment’s status history under Payment lifecycle (lines 19–49).

## Key takeaways

Received and Open offers await authorization. Authorised reserves funds. Adyen recommends waiting for capture before delivery. Capture is automatic by default. Manual, delayed or partial capture depends on payment method support. Expired payments cannot be captured. Card authorizations usually last 28 days, with scheme exceptions (lines 69–95, 111–133, 198–210, 228–232).

SentForSettle prevents cancellation. Settled confirms Adyen received funds. Merchant payout depends on the payout model (lines 240–262).

For Sales day payout only, SettledReversed debits the payable batch when Adyen has not received funds within 30 days of capture. RefundNotCleared credits it when the shopper received funds but the acquirer did not process the refund within 30 days of initiation. Adyen adjusts both automatically (lines 354–366, 537–549).

Refunded can precede shopper receipt by up to 40 days. Refund letters have payment method and acquirer restrictions (lines 409–419, 447–471). See lines 509–595 for refund exceptions, 597–671 for disputes, 673–810 for online payouts to other receivers and 812–858 for stored value.

> [!warning] Contradiction
> Conflict. On 2026-09-15, SettledReversed advised waiting up to 30 days and contacting Support if the payment was not captured again. Late receipt was described as a change to Settled (lines 354–364). On 2026-12-27, this status applies only to Sales day payout. After 30 days without receipt following capture, Adyen automatically debits the payment amount from the payable batch. No merchant action is required. Late receipt produces an additional Settled booking in the Settlement Details Report (lines 354–366). The earlier escalation advice and assumption of a status change should not guide reconciliation.
> 
> RefundNotCleared retains shopper receipt, the 30-day threshold from refund initiation and an additional Refunded record for late processing (2026-09-15 lines 533–539). The 2026-12-27 guide specifies Sales day payout only, automatic credit of the refund amount to the payable batch, no merchant action and the Settlement Details Report as the location of the late booking (lines 537–549). Both revised entries describe webhook notification for subscribers to the respective event type (lines 358, 541).
> 
> The 40-day Refunded follow-up and advice to contact the acquiring partner for missing external refunds remain (2026-09-15 lines 407–417, 445–467). The 2026-12-27 guide limits refund letters to some methods acquired by Adyen and excludes payments settled and refunded through an external acquirer (lines 409–419, 447–471).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen account guide (2025-09-18 last-modified metadata; captured 2026-09-15) explains how a payment appears and changes status in Customer Area, then catalogs status meanings across offers, authorization, capture/settlement, refunds, disputes, online payouts, and stored value. It is a status interpretation and navigation reference, not a live transaction record or a guarantee of merchant payout or shopper receipt. Use [[adyen-online-payments]] for the integration route, [[adyen-payment-capture]] for capture-specific behavior, and [[adyen]] for provider context.

### Key takeaways · 2026-09-15

- Customer Area tracking applies to any Adyen payments integration; viewing payments requires `View Payments` or `View key payments data` role. Each payment entry is identified by PSP reference and merchant reference; subsequent statuses update that entry, and the **Payment lifecycle** journal lists each status. A status requiring action should be investigated until an appropriate final outcome is known. [Raw lines 19–49]
- An **offer** precedes completion/authorization for flows such as redirect; `Received` and `Open` are not authorization. `Authorised` means shopper authorization and financial-institution approval, with funds reserved. Capture is distinct; Adyen recommends waiting for capture before delivering goods/services, and authorization can expire if not captured in its payment-method-specific validity period. [Raw lines 69–117, 123–133, 198–210]
- `SentForSettle` awaits the institution's funds and is no longer cancellable. `Settled` means Adyen received funds and is final for a successful payment, **not** that Adyen paid the merchant. `SettleScheduled` is Sales day payout-specific and appears as `Settled` in reports; `SettledReversed` can later return to `Settled`, while `CaptureFailed` describes failed capture with a possible subsequent resolution attempt. [Raw lines 228–294, 354–377]
- Refund states differ: `SentForRefund` awaits confirmation; `Refunded` says the merchant account was debited and the financial institution intends to credit the shopper, which can still take up to 40 days. `RefundScheduled` appears as `Refunded` in reports, while `RefundedReversed`, `RefundFailed`, and `RefundScheduledUnconfirmed` have different money-movement meanings. [Raw lines 387–443, 505–577]
- Online **payout** statuses concern sending funds from the account to another receiver, not Adyen's ordinary merchant settlement payout. `ReceivedPayout` is request receipt, `PayoutAuthorised` precedes sending, `SentForPayout` awaits completion, and `PaidOut` means transfer to receiver. Sales day payout-specific `PaidOutScheduled` appears as `PaidOut` in reports. [Raw lines 663–727]

### Detail locators · 2026-09-15

- Customer Area roles, payment list, PSP/merchant-reference identity, journal: raw lines 23–49. Offer and authorization states, including final refusal/cancellation/error and expiry: raw lines 69–226.
- Capture and settlement statuses, conditional acquiring/installment/Sales day payout cases, and failure/reversal: raw lines 228–385. Refund statuses and shopper-receipt distinctions: raw lines 387–585.
- Dispute/chargeback statuses and balance movement: raw lines 587–661. Online payout statuses: raw lines 663–800. Stored-value load/unload statuses: raw lines 802–848.
- The page labels some states final within their own status flow, but that label does not collapse later merchant settlement, shopper credit, disputes, payout processing, or external-acquirer follow-up into one universal financial-finality claim. Report aliases such as `SettleScheduled` → `Settled`, `RefundScheduled` → `Refunded`, and `PaidOutScheduled` → `PaidOut` are context-specific, not proof that the underlying live payment completed another stage.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-payment-capture]]
- [[adyen]]
- [[source-adyen-docs-online-payments-build-your-integration-payment-result-codes]]

## Raw Sources

- [[raw/adyen/docs/account/payments-lifecycle/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/payments-lifecycle/2026-09-15|Adyen payments lifecycle, 2026-09-15 snapshot]]
