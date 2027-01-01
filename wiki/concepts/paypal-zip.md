---
title: "Zip via PayPal"
type: concept
category: technology
tags: [paypal, apm, zip, bnpl, checkout]
---

## Zip via PayPal

PayPal’s January 1, 2027 limited-release guide describes Zip as a redirect checkout with US Pay in 4 and Australian credit products. Buyers repay Zip separately from the merchant’s settlement. See [[paypal-apm|PayPal alternative payment methods]] and [[paypal]].

## Availability and setup

A verified PayPal Business account with completed KYC and an eligible merchant category is required. The guide lists US and Australian sellers and buyers. A buyer can pay without a PayPal account. PayPal captures the full amount on approval and describes settlement within three business days. [[source-paypal-portal-zip-overview|Zip overview]]

US Pay in 4 covers USD 35–1,500. Zip Pay and Zip Money list AUD 0.01 minimums. Zip Plus has no stated minimum in the table. Australian credit limits vary by buyer. Check both the shared exclusions and the Australian list. [[source-paypal-portal-zip-supported-countries-payment-options|Product limits and exclusions]]

Eligible merchants can activate Zip from Payment Methods or ask their PayPal account manager for approval. Partners set `products` to `["ZIP"]` in Partner Referrals v2, redirect once to `action_url` and GET `self` for a replacement link. [[source-paypal-portal-zip-set-up|Account and partner setup]]

## Checkout and payment status

Send `CAPTURE` and `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Zip requires a name, country, phone, return and cancel URLs, amount and invoice ID. A billing address is optional, but if supplied it must be complete. [[source-paypal-portal-zip-create-order|Orders v2 request]]

Use the `payer-action` link for Zip’s hosted page. The session lasts 10 minutes in the US or 168 hours (7 days) in Australia. On timeout the buyer goes to `cancel_url`. [[source-paypal-portal-zip-redirect-buyer|Approval and expiry]]

Track `CHECKOUT.ORDER.COMPLETED` at order level. Verify `PAYMENT.CAPTURE.COMPLETED` for capture success or `PAYMENT.CAPTURE.DENIED` for failure. Match the capture to its order through the webhook’s `up` link. [[source-paypal-portal-zip-track-payment-status|Order and capture events]]

Inspect the payload for the failure reason. For `CHECKOUT.ORDER.DECLINED` or `PAYMENT.CAPTURE.DENIED`, localize the message and offer a Zip retry or another method. A session timeout follows the cancellation path. [[source-paypal-portal-zip-handle-errors|Failure handling]]

Read case-insensitive cancel URL parameters for diagnostic detail. The error table names USD 1,500 for US Pay in 4 and AUD 50,000 for Zip Money as maximums. The Australian figure applies to Zip Money and individual credit limits can be lower. [[source-paypal-portal-zip-error-codes|Cancel URL reference]]

## Refunds

The guide sets no time limit after capture. Supply the full or partial amount against the capture ID. The cumulative refund must stay within the captured amount. Each successful refund produces `PAYMENT.CAPTURE.REFUNDED`. [[source-paypal-portal-zip-manage-refunds|Refund procedure]]

## Sources

- [[source-paypal-portal-zip-overview]] — Zip through PayPal covers US and Australian buyers, capture on approval and T+3 settlement.
- [[source-paypal-portal-zip-supported-countries-payment-options]] — Zip product tables distinguish US transaction limits from Australian credit limits and category restrictions.
- [[source-paypal-portal-zip-set-up]] — Zip activation covers merchant eligibility, sandbox and live webhooks and Partner Referrals v2.
- [[source-paypal-portal-zip-create-order]] — Zip order creation requires a phone number, invoice ID and explicit capture-on-approval setting.
- [[source-paypal-portal-zip-redirect-buyer]] — Zip buyer sessions expire after 10 minutes in the US and 168 hours in Australia.
- [[source-paypal-portal-zip-track-payment-status]] — Zip reconciliation distinguishes order completion, capture success and capture denial.
- [[source-paypal-portal-zip-handle-errors]] — Zip errors separate capture denial from order decline and session expiry.
- [[source-paypal-portal-zip-error-codes]] — Zip cancellation codes identify missing fields, seller setup, amount limits and session timeout.
- [[source-paypal-portal-zip-manage-refunds]] — Zip supports full and multiple partial refunds without a stated time limit and confirms each by webhook.
