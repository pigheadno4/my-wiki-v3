---
title: "Stripe — Use Stripe Billing to enable subscriptions for Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/subscriptions"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-subscriptions-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 capture described how merchants could configure subscriptions through the Stripe plugin for Adobe Commerce, how Stripe Billing collected recurring payments, and how the plugin handled renewal orders, customer changes and two distinct subscription migration workflows.

## Key takeaways and detail locators

- Merchants could enable subscriptions for simple or virtual products and use those products as configurable options. The plugin created the plan at checkout. Settings covered billing intervals, free trials, initial fees and scheduled starts. With a scheduled start, merchants could collect the first payment at checkout or on the start date. A past start date advanced to the next applicable billing cycle. L9–L9, L22–L31, L34–L51
- Stripe attempted recurring collection according to the Adobe Commerce settings. Merchants could configure failed-payment emails. After successful payment, Stripe sent a webhook and the plugin created a renewal order without initial fees, recalculating shipping and tax for each recurring subscription product. L9–L11
- For a bundle containing a subscription, the guide said Stripe collected both the entire bundle amount and the individual subscription item amount on renewal. The recurring order included all bundle items and processed their inventory. Separately carted regular products stayed out of renewal orders. The guide suggested grouped products for subscription-only renewals or an initial fee when no inventory needed processing. L53–L61
- Customers could always change their shipping address, shipping method or payment method. Merchants could enable quantity and product-option changes per product or globally. Customers could switch plans within the same configurable product, review prices at checkout and apply the update immediately. L32, L63–L89
- For bulk changes to prices, shipping costs, product names or tax rates, merchants used `stripe:subscriptions:migrate-subscription-price`. Without order ID bounds, the command covered all website orders across all store views, Stripe modes and configured Stripe accounts. Reusing the original product ID only recalculated totals. Migration from simple physical to virtual subscriptions was supported, but the reverse required a shipping address and was unsupported. L94–L102, L110–L112
- The replacement order reused billing, shipping and payment details, retained discounts and excluded initial fees. Successful placement canceled the original order and its associated Stripe subscription, recorded the migration and emailed the customer new totals. Failed placement rolled back the new order and left the original intact. L102–L108
- To bring existing Stripe subscriptions from another platform into Adobe Commerce, merchants had to map customer IDs in `stripe_customers`, configure subscription products and migrate orders. For manual order creation, Check / Money Order avoided live collection. The optional SQL example then changed every `checkmo` payment record to `stripe_payments`. L114–L133
- After successfully creating the orders and products in Adobe Commerce, merchants had to update existing subscriptions in their Stripe account with the required metadata. The specific fields appeared only in a linked image and remain undetermined from the captured text. L135–L140
- To test renewals, merchants needed at least one configured Stripe webhook and an `invoice.payment_succeeded` event whose invoice belonged to a subscription. They ran `bin/magento stripe:webhooks:process-event` with the event ID from the Magento root and checked for both an error-free console and a new recurring order in Adobe Commerce. L142–L147

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-subscriptions-2026-11-07|use-stripe-apps/adobe-commerce/payments/subscriptions · 2026-11-07]]
