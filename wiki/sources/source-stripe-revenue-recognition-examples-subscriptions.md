---
title: "Stripe — Revenue recognition for subscriptions"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples/subscriptions"
raw_files:
  - "stripe-revenue-recognition-examples-subscriptions-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide illustrated how Stripe Revenue Recognition allocated subscription revenue across service periods and accounted for unbilled adjustments when customers upgraded or downgraded before the next invoice.

## Key takeaways and detail locators

- Unless otherwise stated, the examples used the default whole-day recognition increments. The guide also described recognition by the second or by the month. All account changes below are illustrative and in USD. (L9, L19–26, L36–41, L57–63, L79–85)
- **Monthly subscription.** Service began January 15, 2026 at 00:00:00 UTC and ran through February 14. The invoice finalized and the customer paid 31 USD. The January summary showed revenue of +17.00 for 17 days and deferred revenue of +14.00 for the 14 days in February. (L15–26)
- **Annual subscription.** Service began January 1, 2026 at 00:00:00 UTC and ran through December 31. The invoice finalized and the customer paid 365 USD. Daily recognition produced illustrative January, February and March revenue changes of +31.00, +28.00 and +31.00, with corresponding deferred revenue changes of +334.00, -28.00 and -31.00. (L32–41)
- **Plan changes.** Both examples began April 1 at 00:00 UTC with a 90 USD monthly subscription. The invoice finalized April 1 and the customer paid 90 USD. A change on April 21 at 00:00 UTC created two unbilled items covering April 21 to May 1, both at 00:00 UTC. The invoice finalized May 1 at 00:00:00 UTC and included both adjustments plus service from May 1 to June 1, both at 00:00 UTC. Neither example stated that the customer paid the May invoice. (L47–55, L69–77)
- **Upgrade to 120 USD monthly.** The invoice included -30 USD for unused service, +40 USD for the replacement service and +120 USD for May. The April and May summaries respectively showed revenue of +100.00 and +120.00, accounts receivable of +90.00 and +130.00, and unbilled accounts receivable of +10.00 and -10.00. (L47–63)
- **Downgrade to 30 USD monthly.** The invoice included -30 USD for unused service, +10 USD for the replacement service and +30 USD for May. The April and May summaries respectively showed revenue of +70.00 and +30.00, accounts receivable of +90.00 and +10.00, and unbilled accounts receivable of -20.00 and +20.00. (L69–85)

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-subscriptions-2026-11-07|revenue-recognition/examples/subscriptions · 2026-11-07]]
