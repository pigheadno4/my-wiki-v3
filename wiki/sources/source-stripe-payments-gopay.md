---
title: "Stripe — GoPay payments"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/gopay"
raw_files:
  - "stripe-payments-gopay-2026-12-29.md"
  - "stripe-payments-gopay-2026-11-07.md"
tags: [stripe, gopay]
---

## December 29, 2026 · GoPay payments

Stripe’s December 29, 2026 guide marks off-session GoPay payments as a private preview. GoPay activation requires approval, and the guide lists preview access for businesses in Indonesia, Singapore and the United States serving customers in Indonesia.

- GoPay supports recurring payments and lists Subscriptions under Billing. In-app payments support one-time payments only. Connect remains unsupported. (L45–46, L113–141)
- Reuse the saved `PaymentMethod` for variable-amount off-session payments. Linking the same phone number to the same business again can fail. Stripe sends `mandate.updated` when authorization becomes inactive, and future payments using that mandate fail. (L93–111)
- Present prices in IDR ending in `.00`. The minimum is the IDR equivalent of USD 0.50. Per-transaction limits are 2,000,000 IDR for unverified GoPay accounts and 20,000,000 IDR for verified accounts. (L32–43)

On November 7, 2026, Stripe listed off-session GoPay payments as supported without a preview qualifier (L128–133). On December 29, 2026, Stripe explicitly marked them as private preview and named Subscriptions under Billing (L123–133). Confirm access before relying on off-session payments. The new wording does not establish when access changed. The December guide omits November’s explicit merchant-only account row and domestic coverage label but still excludes Connect and confirms cross-border support (November L17–20, L33–36, L126, December L17–20, L32–35, L139). Those omissions establish neither expanded account eligibility nor withdrawal of domestic support.

Evidence — [[raw/stripe-payments-gopay-2026-12-29|GoPay payments, December 29]] · December 29, 2026, Account eligibility L17–30, Payment support L32–43, Mandates L93–111 and Stripe product support L113–141, especially the off-session API entry at L128.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide describes GoPay as a reusable wallet for customers in Indonesia, available in preview to approved merchants in Indonesia, Singapore and the United States. Customers authorize payments in GoPay or Gojek through a mobile redirect or desktop QR code. Stripe reports the final result immediately, while settlement can take up to four business days.

## Key takeaways and detail locators

- The preview covers B2B and B2C merchants and excludes Connect platforms and marketplaces. Stripe may review eligibility after activation. Merchants must meet Stripe’s website requirements for account activation. (L12–31)
- Domestic and cross-border payments use IDR, with prices ending in `.00`. The minimum is the IDR equivalent of USD 0.50. The per-transaction maximum is 2,000,000 IDR for unverified GoPay accounts and 20,000,000 IDR for verified accounts. (L33–44)
- Customers have 15 minutes to authorize payment. Mobile customers return automatically to the merchant’s return URL. Desktop customers keep the payment page open while the QR payment completes. (L136–152)
- GoPay supports recurring payments but excludes manual and partial capture, multiple captures and over-capture. The guide lists unsupported authorization adjustments at L49–54. (L46–60)
- Merchants can request refunds within 45 days for one-time payments or 180 days for the initial payment that saves GoPay and subsequent payments using it. If the customer scanned the QR code with any app other than Gojek, requests made more than seven days after payment fail. Full and multiple partial refunds are supported up to the original amount. Submitted refunds cannot be canceled and can take up to 20 days. (L69–75)
- Stripe reports the final refund status through `refund.updated` or `refund.failed`. If a refund fails, Stripe returns the funds to the merchant’s balance and the merchant must refund the customer another way. GoPay has no standard chargeback process. Customers raise concerns directly with the merchant. (L77–87)
- To save GoPay, customers enter their phone number on the partner’s page, link their account using an OTP or PIN in GoPay or Gojek, and authorize the initial payment. A PaymentIntent with `setup_future_usage` uses the purchase amount. A SetupIntent creates an immediately refunded 1 IDR payment. Successful linking creates an active Mandate and attaches a reusable PaymentMethod to the Customer. (L97–99, L154–156)
- The multi-use mandate permits variable-amount off-session payments without an intrinsic expiration. Reuse the saved PaymentMethod because linking the same phone number to the same business again can fail. The merchant can detach the PaymentMethod or the customer can unlink the business in either app. Stripe sends `mandate.updated` when authorization becomes inactive, and subsequent payments using that mandate fail. (L89–107)
- Stripe recommends full-page Checkout and Checkout Sessions. In-app payments support one-time payments only. The guide excludes Express Checkout Element, Payment Method Messaging Element, Managed Payments, Terminal and Connect. The full product and API support table appears at L109–135.
- Customer statements show the Stripe account’s business name. GoPay ignores custom `statement_descriptor` values. The guide directs merchants using Stripe front-end products to payment method settings and links separately to manual configuration instructions. (L158–168)

## Related

- [[stripe]]
- [[stripe-gopay]]

## Raw Sources

- [[raw/stripe-payments-gopay-2026-12-29|December 29, 2026 · GoPay payments]]

- [[raw/stripe-payments-gopay-2026-11-07|payments/gopay · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. They leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-gopay-accept-a-payment-2026-11-07|payments/gopay/accept-a-payment · 2026-11-07]]
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)

- [[raw/stripe-payments-gopay-save-during-payment-2026-11-07|payments/gopay/save-during-payment · 2026-11-07]]
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)

- [[raw/stripe-payments-gopay-set-up-future-payments-2026-11-07|payments/gopay/set-up-future-payments · 2026-11-07]]
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)
