---
title: "Stripe — Revenue Recognition credit note examples"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples/credit-notes"
raw_files:
  - "stripe-revenue-recognition-examples-credit-notes-2026-12-29.md"
  - "stripe-revenue-recognition-examples-credit-notes-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## December 29, 2026 · Credit note examples

Stripe’s December 29, 2026 examples correct two previously inconsistent ending balances and revise the post-payment credit note figures. The examples illustrate how payment timing, invoice line allocation and voiding affect revenue recognition.

- Before full payment, a credit note can reduce the amount owed. After payment, it can combine a refund, customer credit and out-of-band credit (L13–28).
- Without specified line items, the credit is allocated proportionally across invoice lines. Specified credit lines adjust their corresponding invoice lines. Negative lines reverse the adjustments for positive lines (L80–88).
- In the finalized, unpaid 181 USD subscription example, the February 1 credit of 90.50 USD reduces receivables and deferred revenue and offsets recognized revenue through contra revenue. Voiding it on May 3 restores receivables, reverses the credit notes account and recognizes the February–April revenue reductions in May (L44–78).

> [!warning] Contradiction
> The December 29 examples describe whole-day recognition as the default unless otherwise stated (L9). The November 7, 2026 setup guide was previously summarized as describing recognition by the second as the default for simple Stripe Billing subscriptions. The credit note examples do not resolve whether those subscriptions have a different default.

November 7, 2026 (L33–36) showed February and March Revenue of +14.00 and +15.50 USD, DeferredRevenue of −43.50 and −15.50 USD, and February Refunds of +5.10 USD and CreditNotes of +10.40 USD. December 29, 2026 (L33–36) shows +13.99 and +15.49 USD, −43.51 and −15.49 USD, +5.16 USD and +10.32 USD respectively. In the example without line items, March ending DeferredRevenue changed from 0.00 to 45.50 USD and June ending CreditNotes from 15.50 to 0.00 USD (November 7 and December 29, L61 and L78). Both balances now reconcile. The examples document no change to the accounting instructions.

Evidence — [[raw/stripe-revenue-recognition-examples-credit-notes-2026-12-29|Credit note examples, December 29]] · Credit note after a payment (L26–38) and Credit note without line items (L44–80), especially the ending balances at L61 and L78.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide illustrated how payment timing and invoice line allocation affected credit note accounting, including contra revenue, deferred revenue and the reversal of a voided credit note. Unless otherwise stated, the examples used whole-day recognition, the documented default. The guide also described settings for recognition by the second or month (L9).

## Key takeaways and detail locators

- A credit note issued before payment or full settlement could reduce the amount owed. In the three-month subscription starting January 1, 2026 at 00:00 UTC, a 30 USD customer balance credit reduced the 120 USD invoice to 90 USD. February payment cleared receivables. Revenue was +31, +28 and +31 USD from January through March (L13–22).
- In the immediately paid 90 USD three-month subscription starting January 1, 2026 at 00:00 UTC, the February 1 credit of 45 USD comprised a 15 USD refund, 10 USD customer balance credit and 20 USD external balance credit. February showed Cash −15, Refunds +5.10, CreditNotes +10.40, CustomerBalance +10, ExternalCustomerBalance +20, Revenue +14 and DeferredRevenue −43.50 USD (L26–38).
- Without specified line items, the guide allocated the credit proportionally across invoice lines. A specified credit line adjusted revenue and other accounts for its corresponding invoice line. Negative lines reversed the adjustments for positive lines (L80–88).
- For a six-month, 181 USD subscription starting January 1, 2026 at 00:00 UTC, the invoice was finalized and unpaid. The February 1 credit of 90.50 USD without line items reduced receivables by 90.50 USD, offset recognized revenue proportionally through CreditNotes (+15.50 USD) and proportionally reduced unrecognized deferred revenue (L44–62).
- Voiding that credit on May 3 reversed CreditNotes (−15.50 USD) and restored receivables (+90.50 USD) to 181 USD. The example recognized the February–April revenue reductions in May and reinstated reduced deferred revenue in May. The May totals were Revenue +75.50 USD and DeferredRevenue −0.50 USD (L64–78).

> [!warning] Contradiction
> Two ending balances in the example without line items do not reconcile. March DeferredRevenue shows 0.00 USD, although +150.00 − 89.00 − 15.50 gives 45.50 USD (L61). The June summary shows ending CreditNotes of 15.50 USD, although February’s +15.50 and May’s −15.50 cancel (L78). The guide leaves both discrepancies unresolved.

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-credit-notes-2026-12-29|December 29, 2026 · Credit note examples]]

- [[raw/stripe-revenue-recognition-examples-credit-notes-2026-11-07|revenue-recognition/examples/credit-notes · 2026-11-07]]
