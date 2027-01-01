---
title: "Stripe — Using the Adobe Commerce admin panel"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/admin"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-admin-2026-12-29.md"
  - "stripe-use-stripe-apps-adobe-commerce-payments-admin-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## December 29, 2026 · Using the Adobe Commerce admin panel

Merchants can use the Adobe Commerce admin panel to manage Stripe refunds, capture authorized card payments, take phone orders or request payment by emailed invoice or bank transfer. **Payment Action** determines whether submitting a card order charges the customer immediately or requires later capture.

- For **Authorize Only**, cancel the order to release the authorization. For **Authorize and Capture**, open the invoice’s **Credit Memo** and choose **Refund** for a Stripe refund. **Refund Offline** affects only Adobe Commerce. **Adjustment Fee** is the amount retained.
- To capture an authorization, open **Invoice** and click **Submit Invoice**. Partial invoices can reduce item quantities only. The bank holds funds for up to 7 days. Missing the window releases the funds, and optional reauthorization through **Expired Authorizations** can fail.

On November 7, 2026 (L23), the guide described capture as often asynchronous after authorization. On December 29, 2026 (L23), it explicitly distinguished immediate automatic capture from asynchronous manual capture. Both captures retained the same authorization window, reauthorization caveat and admin steps (L23–L35, L51).

Evidence — [[raw/stripe-use-stripe-apps-adobe-commerce-payments-admin-2026-12-29|Using the Adobe Commerce admin panel, December 29]] · L11–L19 refunds, L23–L35 delayed capture, L39–L51 phone orders, L55–L62 emailed invoices, L66–L71 bank transfers.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how merchants using the Stripe module in Adobe Commerce could manage refunds, capture card payments later, take phone orders and request payment by emailed invoice or bank transfer from the admin panel.

## Key takeaways and detail locators

- For **Authorize Only**, the guide directed the merchant to cancel the order. For **Authorize and Capture**, the merchant opened the invoice’s **Credit Memo** and chose **Refund** for a live Stripe refund. **Refund Offline** recorded the refund only in Adobe Commerce. For a partial refund, **Adjustment Fee** specified the amount to retain. L11–L19
- For authorization-only card orders, the bank held funds for up to seven days. If the merchant missed the capture window, the authorization expired and the funds were released. The optional **Expired Authorizations** setting could attempt reauthorization without guaranteeing success. L23–L25
- To capture, the merchant opened **Invoice** on the order and clicked **Submit Invoice**. For a partial invoice, item quantities could only be reduced. The guide directed merchants to the Stripe Dashboard to see captured funds. L27–L35
- For phone orders, the merchant selected the customer, store, products and any applicable shipping method before payment. The merchant could use a saved payment method or choose **Add new** to enter a new one securely on the customer page in Stripe. Submitting the order charged the card immediately under **Authorize and Capture**. **Authorize Only** required a separate capture. L39–L51
- When creating an order, the merchant could email the customer a link to a hosted invoice payment form and adjust the due date. The guide described this as more secure because the merchant avoided collecting sensitive payment information by phone. L55–L62
- Choosing bank transfer created a Stripe Billing invoice that accepted only bank transfers. It used the Adobe Commerce invoice number and normally matched the items, discounts, shipping and taxes. If itemization was impossible, for example when shipping was taxed or taxes followed discounts, the invoice listed only the order number and amount due. Adobe Commerce displayed a warning when the order was placed. L64–L71

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-admin-2026-12-29|December 29, 2026 · Using the Adobe Commerce admin panel]]

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-admin-2026-11-07|use-stripe-apps/adobe-commerce/payments/admin · 2026-11-07]]
