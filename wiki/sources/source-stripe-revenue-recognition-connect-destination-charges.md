---
title: "Stripe — Revenue Recognition for destination charges"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/connect/destination-charges"
raw_files:
  - "stripe-revenue-recognition-connect-destination-charges-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Revenue Recognition treated platform fees and refunds for Stripe Connect destination charges. Both fee collection methods recognized platform fees immediately. Refund accounting depended on whether the platform recovered transferred funds and refunded its fee. The guide also covered auditing and private preview setup.

## Key takeaways and detail locators

- With `application_fee_amount`, the connected account received the full charge and transferred the application fee back to the platform. With `transfer_data[amount]`, the platform deducted its fee before transferring the remainder. In both January 15 examples, a 10 USD charge with a 2 USD fee produced January Revenue +2.00 USD and Cash +2.00 USD. The respective transfers were 10 USD and 8 USD (L9–42).
- By default, the destination account kept the transferred funds and the platform covered the refund. In the application fee example, the full 10 USD refund on February 21 produced February Cash −10.00 USD and `ConnectTransferLoss` +10.00 USD (L46–63).
- When the platform set both `reverse_transfer=true` and `refund_application_fee=true` on the refund API call, a successful transfer reversal canceled the loss. The refunded application fee was contra revenue. The example showed February Cash −2.00 USD and Refunds +2.00 USD (L65–74).
- In the `transfer_data[amount]` example, the platform transferred 8 USD from the January 15 charge of 10 USD. A 4 USD refund on February 21 accompanied a proportional reversal of 3.20 USD, producing Cash −0.80 USD and Refunds +0.80 USD. A 6 USD refund on March 10 accompanied a 4.80 USD reversal, producing Cash −1.20 USD and Refunds +1.20 USD. Total Refunds and Revenue were each +2.00 USD (L76–90).
- Invoice and line-item CSV reports offered optional columns for platform fee ID, platform fee refund ID, transfer ID, transfer refund ID and charge destination ID. Period summaries included `Revenue from platform fees` and `Refunds from platform fees` (L96–102).
- Applying the private preview retroactively to closed accounting periods generated corrections. The guide advised reopening those periods before entering the preview to avoid corrections. Platforms with destination charge exclusion rules could delete the rules or set an effective period end date to apply the feature (L104–110).

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-connect-destination-charges-2026-11-07|revenue-recognition/connect/destination-charges · 2026-11-07]]
