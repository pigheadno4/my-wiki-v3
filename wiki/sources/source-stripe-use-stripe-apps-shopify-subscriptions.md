---
title: "Stripe — Subscriptions for Shopify"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/shopify-subscriptions"
raw_files:
  - "stripe-use-stripe-apps-shopify-subscriptions-2026-11-07.md"
tags: [stripe, app-integrations]
---

## Overview

The November 7, 2026 guide described how merchants could install and authorize the Stripe Subscriptions app for Shopify, configure recurring billing and customer self-service, manage payment failures, and report on synchronized subscription data. It distinguished default Shopify-managed payment methods from direct Stripe processing and explained the consequences for fulfillment.

## Key takeaways and detail locators

- Merchants needed a Shopify plan that supported apps, a Stripe account and at least one product to sell by subscription. They had to review the app permissions, install the app, connect their Stripe account and authorize the app to access it before accepting subscription payments. The guide stated that the app never stored the merchant’s Stripe password. (L11–L17, L29–L52)
- Optional test mode connected to the Stripe test environment without processing real payments and allowed merchants to skip account activation. Shopify testing required Shopify Payments in test mode or a supported payment provider. Subscription payments through Shopify’s Bogus Gateway failed. (L49–L54)
- Stripe handled recurring payment attempts, while payment processing on Shopify required a provider that supported subscriptions. Merchants could create pay-as-you-go plans for products or variants with daily, weekly, monthly or yearly billing, optional trials and discounts. The product widget displayed subscription options. The account extension and menu link enabled customer self-service, with a setting that let merchants allow customers to pause and resume subscriptions. (L19–L27, L56–L117, L186–L193)
- Shopify did not send recurring-order payment success or failure emails. For Shopify-managed methods, merchants could notify customers of failures through custom Stripe webhook notifications or Shopify Flow. The Flow option required the `Subscription billing attempt failure` trigger and a third-party Shopify app for the email action. For Stripe-managed methods, merchants could configure emails in the Stripe Dashboard. (L130–L140)
- Stripe automatically retried failed payments according to the merchant’s dunning settings, independently of optional customer notifications. Shopify’s payment platform supported standard retry schedules but lacked Smart Retries. After all retries failed, the configured policy paused or canceled the subscription. Both systems recorded a payment failure event. (L161–L184)
- The app synchronized subscription data on creation and update. It created corresponding Stripe products and prices when the first customer subscribed to a plan. The app copied Shopify contract custom attributes to Stripe subscription metadata only at creation, excluding `nil` values. Later attribute changes did not sync automatically. (L195–L213, L253–L275)
- Shopify metadata supported Stripe Sigma queries and Dashboard financial reports. The monthly recurring revenue example included only active subscriptions with monthly prices, grouped by shop domain and currency. It divided the sum of quantity times unit amount by 100. (L292–L310, L386–L403, L452–L461)
- Shopify-managed payment methods were the default. When migration or a payment method update in Stripe moved a subscription to a Stripe-managed method, Stripe processed payments directly. The subscription remained visible in Shopify, but Shopify created neither orders nor payment records for it. This could disrupt Shopify fulfillment. The guide directed merchants to process refunds through Shopify. (L465–L474, L484–L486)
- The guide directed merchants to support for a dedicated migration process that could preserve customer payment methods. During bulk migrations, setting `disable_shopify_webhook_processing` to `true` on a Shopify subscription contract caused webhooks for that contract to be ignored. (L284–L290, L480–L482)

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-shopify-subscriptions-2026-11-07|use-stripe-apps/shopify-subscriptions · 2026-11-07]]
