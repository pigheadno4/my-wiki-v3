---
title: "Stripe — Payments and payouts using the Mirakl app"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/mirakl/payments"
raw_files:
  - "stripe-use-stripe-apps-mirakl-payments-2026-11-07.md"
tags: [stripe, mirakl]
---

## Overview

The November 7, 2026 capture described how marketplace operators could use the Stripe Mirakl app to accept payments, validate orders, split funds, process refunds and settle seller invoices. The guide instructed operators to avoid all Connect charge types because the plugin split funds based on Mirakl orders (L5–L11).

## Key takeaways and detail locators

- The guide listed cards, bank debits and credit transfers for payment on acceptance, delivery or the due date. It listed bank redirects, buy now, pay later, vouchers and wallets only for payment on acceptance (L15–L25).
- For card payments on acceptance, operators had to set `capture_method` to `manual` when completing the PaymentIntent to authorize without capturing. All sellers had to accept or refuse their respective orders within seven days. The connector captured automatically once all decisions were in. For bank redirects, wallets and buy now, pay later, Stripe recommended automatic order acceptance and refunds for unfulfilled orders because payment confirmation was immediate (L27–L31).
- For payment on delivery, operators could authorize cards at checkout only if their business rules ensured capture within seven days. Otherwise, the guide directed them to save the card at checkout and authorize later. Operators could save a bank account at checkout and initiate a debit after seller acceptance. For payment on the due date, they could send a Stripe Billing invoice payable through the hosted invoice page (L33–L39).
- Operators could use the built-in validation job or call Mirakl’s PA01 API themselves for specific needs such as coupons. The built-in job required mapping the Mirakl order to the successful Stripe Charge through `metadata[mirakl_commercial_order_id]`. A seller’s acceptance of a logistic order started the workflow. The job fetched newly accepted orders, the plugin validated payment in Mirakl, and card capture waited until all logistic orders were accepted or refused (L41–L57).
- Splitting required both Mirakl validation and Stripe capture. The plugin transferred the order amount to the seller after deducting the operator’s commission (L60–L65).
- When the operator requested a refund on a Mirakl order, the refund job fetched newly refunded orders. The plugin created the Stripe refund, validated it in Mirakl and then reversed the original split transfer (L68–L73).
- Mirakl controlled seller payout amounts and frequency using the operator’s settings. The default payout dates were the 1st, 11th and 21st of each month. Operators could change billing cycles under **Settings** > **Shops** > **Billing Cycles** (L76–L78).
- When Mirakl generated an invoice, the payout job fetched it. `total_other_credits_incl_tax` triggered a transfer from operator to seller. `total_other_invoices_incl_tax` and `total_subscription_incl_tax` triggered transfers from seller to operator. `amount_transferred` triggered a payout to the seller’s external account. The plugin had already accounted for commissions during the payment split (L78–L94).

## Related

- [[stripe]]
- [[stripe-mirakl]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-mirakl-payments-2026-11-07|use-stripe-apps/mirakl/payments · 2026-11-07]]
