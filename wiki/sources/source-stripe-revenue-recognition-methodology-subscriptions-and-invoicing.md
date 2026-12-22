---
title: "Stripe — Revenue Recognition with subscriptions and invoicing"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/methodology/subscriptions-and-invoicing"
raw_files:
  - "stripe-revenue-recognition-methodology-subscriptions-and-invoicing-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Stripe Revenue Recognition treated each subscription item and invoice line item as a separate performance obligation. Recognition followed finalized invoices and their service periods, with amortization by the second. The guide used daily examples to illustrate recognition, deferral, invoice adjustments and payment allocation.

## Key takeaways and detail locators

- Licensed subscriptions automatically supplied each invoice line’s service period. Standalone invoices required a period on each line to defer recognition. A line without a period was recognized immediately at finalization. In the January 15 standalone example, a 31 USD line covering January 15 through February 14 and a 5 USD line without a period produced January revenue of +22 USD and deferred revenue of +14 USD. (L9–23, L57–74)
- A mid-month upgrade or downgrade adjusted the revenue schedule if an invoice was issued for prorated charges. In the April 21 upgrade example, 20 days at the 90 USD monthly rate and 10 days at the 120 USD rate yielded 100 USD of April revenue. (L30–39)
- Cancellation alone left previously finalized invoice schedules unchanged. A 90 USD invoice finalized January 1 for January 1 through March 31 was canceled at the subscription level on January 31 without a refund. January, February and March revenue entries remained +31, +28 and +31 USD, with deferred revenue entries of +59, −28 and −31 USD. (L41–55)
- Marking an invoice uncollectible or voiding it cleared receivables and remaining deferred revenue. Previously recognized revenue was offset through bad debt or voids, respectively. In both 31 USD examples, the February 1 entries were −31 USD in receivables, −14 USD in deferred revenue and +17 USD in the applicable contra revenue account. A void was terminal. Later payment of an uncollectible invoice cleared bad debt first, with the remainder going to recoverables. (L76–120)
- Credit notes reduced receivables and applied to the specified line or, without specified lines, proportionally across all lines by amount. They proportionally offset recognized revenue through the credit notes account and reduced deferred revenue. In the January 1 three-month, 90 USD example, a February 1 credit note for 45 USD produced February receivables of −45 USD and a credit notes entry of +15.50 USD. (L122–144)
- Tax was a liability excluded from recognizable revenue. The guide recommended `default_tax_rates` and `tax_rates`. Tax entered as an ordinary line item required a custom rule for automatic separation. The January 1 examples showed +3.10 USD of tax liability on a 31 USD subscription at 10%, with +31 USD revenue and +34.10 USD cash for exclusive tax, or +27.90 USD revenue and +31 USD cash for inclusive tax. (L146–172)
- Customer credit applied automatically to future invoices. The guide described manual application of existing credit to an open invoice through the Customer Balance Transaction preview API. Credit counted as an additional payment and left tax liability unchanged. In the January 15 example without service periods, applying −11 USD of credit to a 31 USD invoice produced customer balance of −11 USD, cash of +20 USD and revenue of +31 USD. (L174–192)
- An invoice could receive multiple partial payments. Applying a standalone payment replaced its separate entries with invoice payment entries and reduced receivables. Unapplying it restored the standalone payment and increased receivables. The invoice returned to `open` only if that application had made it paid. (L194–246)
- The example applied a January 10 payment of 20 USD on February 1 to a 31 USD invoice finalized January 15. The February tables showed −20 USD each in standalone cash and revenue and −20 USD in invoice receivables, leaving +11 USD outstanding. The text also labeled those balances “before applying,” making the timing description ambiguous. The March 5 unapplication example showed +20 USD each in standalone cash, standalone revenue and invoice receivables for March. (L202–267)
- The stated posting rule depended on the original payment date. An unapplied payment posted to the period containing that date if open. Otherwise, a correction posted to the latest open period. The example did not specify which periods were closed, so its March entries do not establish a general posting date. (L248–272)

> [!warning] Contradiction
> **Cancellation without a refund.** The November 7, 2026 subscriptions and invoicing methodology says cancellation alone leaves a finalized invoice on its original revenue schedule. In the [[source-stripe-revenue-recognition-examples-contra|contra example]], immediate cancellation without a refund causes immediate recognition of the remaining deferred revenue because the example treats the performance obligation as fulfilled. The guides do not establish when that assumption applies.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-methodology-subscriptions-and-invoicing-2026-11-07|revenue-recognition/methodology/subscriptions-and-invoicing · 2026-11-07]]
