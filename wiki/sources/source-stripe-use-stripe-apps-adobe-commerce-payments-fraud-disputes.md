---
title: "Stripe — Manage fraud and disputes in Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/fraud-disputes"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-fraud-disputes-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for Adobe Commerce used Radar for fraud reviews and webhook events to update orders during payment disputes. Refund procedures depended on invoice status and whether the merchant was handling a review or had lost a dispute.

## Key takeaways and detail locators

- Radar could place a high-risk payment under review with an `Elevated` risk status. Merchants whose plans supported custom rules could automatically decline elevated-risk charges or flag them for manual review. The guide described the Adobe Commerce payment status as `Manual Review Required` and used `manual review` in its webhook workflow description. L13–L22
- To simulate a fraudulent payment, the guide instructed merchants to switch the module to a sandbox and place an order using test card `4000 0000 0000 9235`. L18
- An administrator had to review the payment and choose **Approve** or **Refund**. Approval restored the order’s previous status so fulfillment could proceed. The Stripe Dashboard payment and Adobe Commerce order both recorded the approving administrator’s name. L22–L28
- For a fraudulent payment, the guide described **Refund** on the order page as returning the payment and closing the order, with an online credit memo and administrator details recorded in Adobe Commerce. An open (unsent) invoice or no invoices meant cancellation without a refund because payment had not completed. Orders with one or more paid invoices required a refund through the Stripe Dashboard. L32–L36
- Administrators could also approve or refund review items in the Stripe Dashboard, triggering the same order updates. They could select a refund reason for the order comment. L38–L40
- Merchants had to respond to disputes in the Stripe Dashboard. On receiving a dispute creation webhook, Adobe Commerce marked the order `Disputed`, stopped invoicing and shipping, and recorded the reason and any Stripe balance debits in order comments. L46–L56
- A resolution in the merchant’s favor closed the dispute in the Dashboard and restored the order’s pre-dispute state. Order comments recorded the dispute status and any reinstated funds. L57–L59
- If the merchant lost, previously withdrawn funds covered the customer refund and dispute fees. Adobe Commerce recorded the status and funds movement. For an invoiced order, the guide described creation of a credit memo against the invoice and closure of the order. With multiple invoices, the merchant had to refund the invoices manually offline. L60–L62

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-fraud-disputes-2026-11-07|use-stripe-apps/adobe-commerce/payments/fraud-disputes · 2026-11-07]]
