---
title: "Stripe — Create Payment Links"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/payment-links"
raw_files:
  - "stripe-no-code-payment-links-2026-11-07.md"
tags: [stripe, payment-links]
---

## Overview

The November 7, 2026 no-code guide explains how merchants create and share reusable Payment Links in the Dashboard. It covers fixed-price products and subscriptions, one-time customer-chosen amounts, link deactivation and reactivation, payment method configuration, and fulfillment after delayed payments clear.

## Key takeaways and detail locators

- **Pricing models** (`Create a payment link`, `Products or subscriptions`, L11–25). For fixed-price products or subscriptions, select an existing product or add a new one in the Dashboard. Customer-chosen pricing supports tips, donations and pay-what-you-want purchases but excludes recurring payments and recurring donations.
- **Customer-chosen amounts** (`Customers choose what to pay`, L27–35). Add a title, description and image. A suggested amount and minimum and maximum amounts are optional. The November 7, 2026 capture gives a default maximum of 10,000.00 USD and directs merchants to the Stripe Support form to request an increase.
- **Mobile creation** (`Payment Links on mobile`, L37–39). The Stripe Dashboard iOS app supports creating product or subscription links. It does not support creating links where customers choose how much to pay.
- **Sharing and embedding** (`Share payment links`, `Generate a QR code`, `Embed a button on your site`, L41–57). Merchants can share the same URL repeatedly, generate a QR code in the Dashboard or copy website embed code for a product or subscription buy button. The QR code does not expire, but it redirects to an expiration page if the underlying link is deactivated.
- **Link lifecycle** (`Deactivate a link`, `Dashboard`, `API`, L59–67). A created link cannot be deleted. Deactivate it through the Dashboard overflow menu or set `active` to `false` through the API. Customers can no longer finalize purchases through the link and are redirected to an expiration page. Set `active` to `true` through the API to reuse it.
- **Payment method selection** (`Configure payment methods`, L69–84 and L88). Stripe dynamically displays relevant, compatible methods. Stripe enables some by default and may enable others after notifying the merchant. Merchants can enable or disable methods in the Dashboard and review what customers see using a transaction ID or an order amount and currency. The guide also describes specifying `payment_method_types` at API creation. Apple Pay and Google Pay visibility depends on device activation and the browser.
- **Delayed confirmation** (`Configure payment methods`, L86). Bank debits or vouchers may take 2–14 days to confirm. The guide recommends webhook notifications when payment clears so the merchant can begin fulfillment.

## Related

- [[stripe]]
- [[stripe-payment-links]]

## Raw Sources

- [[raw/stripe-no-code-payment-links-2026-11-07|no-code/payment-links · 2026-11-07]]
