---
title: "Klarna via PayPal"
type: concept
category: technology
tags: [paypal, apm, klarna, bnpl, checkout]
---

## Klarna via PayPal

PayPal’s January 1, 2027 limited-release guide describes a Klarna checkout in which buyer approval, authorization and capture are separate decisions. See [[paypal-apm|PayPal alternative payment methods]] and [[paypal]].

## Availability and onboarding

Buyers select an available plan with Klarna. The merchant captures an authorization and receives settlement through PayPal in the presentment currency. The overview allows full or partial refunds for up to 365 days. [[source-paypal-portal-klarna-overview|Checkout overview]]

Check the seller list first, then the buyer market, currency and plan limits. A buyer row cannot establish merchant eligibility. For Belgium, the Pay Later ceiling also depends on whether the buyer is returning. [[source-paypal-portal-klarna-supported-countries-payment-options|Country tables]]

> [!warning] Contradiction · Merchant and buyer markets on January 1, 2027
> The [[source-paypal-portal-klarna-overview|overview]] describes Europe and North America for merchants (line 70). The [[source-paypal-portal-klarna-supported-countries-payment-options|merchant list]] names only European countries (lines 16–44). The US appears as a buyer row with all four options marked NA (line 76). These pages cannot establish US merchant eligibility or a US buyer plan. The overview’s four-installment and card options also lack a matching country column.

PayPal’s guide calls for market-specific Klarna terms and privacy links. Both confirmation emails should carry the order reference, Klarna branding and the support and app links. [[source-paypal-portal-klarna-legal-privacy-requirements|Disclosure checklist]]

Use a verified business account with Expanded Checkout enabled. Eligible merchants use Payment Methods in the dashboard. Otherwise they request approval for the seller country. Partners specify `KLARNA` in Partner Referrals v2. [[source-paypal-portal-klarna-set-up|Merchant setup]]

## Order and authorization

Choose two things independently. Decide whether PayPal or the merchant initiates authorization after buyer approval, then decide when to attach `payment_source.klarna`. The guide recommends automatic authorization with the source included at creation. [[source-paypal-portal-klarna-create-order|Flow selection]]

For automatic authorization, create an `AUTHORIZE` order with `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. After approval, obtain the authorization ID from order details and capture separately. [[source-paypal-portal-klarna-create-order-auto-authorization|Automatic flow]]

> [!warning] Contradiction · Omitted processing instruction, January 1, 2027
> The [[source-paypal-portal-klarna-create-order|order guide]] assigns omission to manual authorization (lines 22–23). The [[source-paypal-portal-klarna-create-order-auto-authorization|automatic guide]] explicitly sets `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` in both procedures (lines 23 and 260), yet its parameter table also allows omission for automatic authorization (line 468). The default is unresolved. Use an explicit value for the intended flow.

For manual authorization, the guide explicitly allows `NO_INSTRUCTION`. After `APPROVED`, authorize the order, then use the returned authorization ID to capture. The order ID and authorization ID serve different operations. [[source-paypal-portal-klarna-create-order-manual-authorization|Manual flow]]

Follow the returned `payer-action` link when the order contains Klarna. Cancellation or an error sends the buyer to `cancel_url` while the order stays `PAYER_ACTION_REQUIRED`. [[source-paypal-portal-klarna-redirect-buyer|Buyer return]]

Wait for `CHECKOUT.ORDER.APPROVED` or verify `APPROVED` on the order before posting to `/authorize`. Even when the order says `COMPLETED`, the nested authorization can still be `CREATED`. [[source-paypal-portal-klarna-authorize-payment|Authorization response]]

## Capture and payment status

Capture by authorization ID before the 28-day expiry. For split shipments, specify each amount and set `final_capture` to `false` while more captures are due. Track the cumulative total against the original authorization. [[source-paypal-portal-klarna-capture-payment|Capture instructions]]

Use verified `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DENIED` events for the capture result. Inspect the target of `rel: up` before using the ID. The guide describes an order link in a webhook, while capture API examples point to authorizations. [[source-paypal-portal-klarna-track-payment-status|Capture events]]

Handle `CHECKOUT.ORDER.DECLINED` separately from a failed capture. For `CHECKOUT.PAYMENT-APPROVAL.REVERSED`, tell the buyer that the order was reversed and explain the next step. [[source-paypal-portal-klarna-handle-errors|Failure handling]]

> [!warning] Contradiction · Capture timing, January 1, 2027
> The [[source-paypal-portal-klarna-handle-errors|error guide]] describes reversal before “auto-capture” (line 21). The [[source-paypal-portal-klarna-create-order-auto-authorization|automatic authorization procedure]] and [[source-paypal-portal-klarna-capture-payment|capture guide]] still call for a separate capture by authorization ID. The error description alone cannot establish an automatic capture flow.

## Renewal, refunds and disputes

Reauthorize before expiry. The default 28 days restart on the renewal date. Store the new authorization ID and use its links for subsequent capture or void. [[source-paypal-portal-klarna-reauthorize-order|Renewal instructions]]

> [!warning] Contradiction · Renewal timing, January 1, 2027
> The [[source-paypal-portal-klarna-authorize-payment|authorize response table]] suggests using the link if authorization expires before capture (line 179). The [[source-paypal-portal-klarna-reauthorize-order|renewal procedure]] says to renew before expiry (line 16). Schedule renewal before the deadline. These pages do not establish that an expired authorization can be restored.

Submit a full refund with an empty body or specify an amount for each partial refund. Multiple refunds against one capture must stay within that capture’s amount. [[source-paypal-portal-klarna-manage-refunds|Refund procedure]]

Klarna or the buyer’s payment processor decides the case. Respond within 5 calendar days for unauthorized transactions or 10 calendar days for other claims. Missing the deadline triggers automatic reversal of funds. [[source-paypal-portal-klarna-handle-disputes|Dispute deadlines]]

## Sources

- [[source-paypal-portal-klarna-overview]] — Klarna through PayPal covers deferred payment choices, merchant eligibility, capture and the refund window.
- [[source-paypal-portal-klarna-supported-countries-payment-options]] — Klarna merchant locations, buyer options and transaction limits are separate checks.
- [[source-paypal-portal-klarna-legal-privacy-requirements]] — Klarna disclosures cover checkout data and both order and shipping emails.
- [[source-paypal-portal-klarna-set-up]] — Klarna setup covers Expanded Checkout, dashboard activation and Partner Referrals v2.
- [[source-paypal-portal-klarna-create-order]] — Klarna order creation combines the choice of authorization timing with the timing of payment-source submission.
- [[source-paypal-portal-klarna-create-order-auto-authorization]] — Klarna automatic authorization on approval still needs a separate capture by authorization ID.
- [[source-paypal-portal-klarna-create-order-manual-authorization]] — Klarna manual authorization separates buyer approval, the authorize call and capture.
- [[source-paypal-portal-klarna-redirect-buyer]] — Klarna buyer redirects distinguish approval, cancellation and the next authorization step.
- [[source-paypal-portal-klarna-authorize-payment]] — Klarna manual authorization returns an order ID and a distinct authorization for capture.
- [[source-paypal-portal-klarna-capture-payment]] — Klarna capture supports partial shipments within the authorization amount and a 28-day window.
- [[source-paypal-portal-klarna-track-payment-status]] — Klarna payment reconciliation uses verified capture webhooks and a fallback order lookup.
- [[source-paypal-portal-klarna-handle-errors]] — Klarna errors distinguish order declines, capture denials and approval reversals.
- [[source-paypal-portal-klarna-reauthorize-order]] — Klarna renewal resets the default 28-day clock and issues a fresh authorization ID.
- [[source-paypal-portal-klarna-manage-refunds]] — Klarna full and partial refunds use the capture ID and a per-capture ceiling.
- [[source-paypal-portal-klarna-handle-disputes]] — Klarna disputes have five- or ten-calendar-day response periods depending on the claim.
