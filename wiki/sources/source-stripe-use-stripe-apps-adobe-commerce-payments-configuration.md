---
title: "Stripe — Configure the Stripe Plugin for Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/configuration"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-configuration-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide covered payment configuration for the Stripe plugin for Adobe Commerce, including account keys, checkout methods, authorization recovery, automatic webhooks, 3D Secure order transitions and IC+ capture options.

## Key takeaways and detail locators

- Merchants configured the plugin under **Stores > Configuration > Sales > Payment Methods**. Stripe appeared at checkout only after API key configuration. The guide directed merchants to select their Stripe account, approve the Adobe Commerce app’s permissions, install it in a sandbox or live mode and securely store the generated keys. It recommended sandbox testing before accepting live transactions. L9–L30
- The Marketplace instructions described distinct restricted keys for each integration and said merchants could avoid using a secret key, yet also directed them to configure the generated publishable and secret keys. L18–L25
- Standard checkout offered an embedded iframe-based Payment Element or a redirect to Stripe Checkout. Merchants could select payment method configurations by store view and filter out incompatible methods for virtual carts. Optional Radar holds kept elevated-risk orders on hold pending review. L31–L37, L50
- **Authorize and Capture** charged cards immediately. **Authorize Only** held funds for later capture by invoice. **Order** saved the payment method without authorization or capture and allowed later collection through an admin invoice. L40–L43
- Standard deferred card capture had a seven-day window. Late capture returned an error. With expired authorization recovery enabled, the plugin attempted to recreate the payment using the original card. In **Authorize Only**, the plugin automatically saved the card and prevented customer deletion until invoicing or cancellation. L44, L145

> [!warning] Contradiction
> The guide said **Authorize Only** both created a pending invoice at checkout and produced no invoice at checkout. It separately described **Automatic Invoicing** as generating an invoice when enabled and described the pending invoice becoming paid after capture. The default invoice behavior was unresolved. L45

- Customers sent bank transfers to virtual accounts that Stripe used for reconciliation without exposing the merchant’s real account details. Eligibility depended on supported settlement currencies of the merchant’s Stripe account. The minimum cart amount used the store’s base currency. EU customers could order across the EU, but virtual accounts could be generated in only five unnamed EU countries. The plugin used an eligible billing country or the configured fallback country. L54–L61
- Express Checkout wallet buttons could be enabled independently of regular payments, subject to device support. Financing messaging required supported country and currency combinations and could appear on product pages, in the minicart or in the shopping cart. L66–L76, L82–L90
- From module version 3.0.0, the plugin checked and configured webhooks as needed on installation or upgrade with `setup:upgrade`, admin API key or store URL changes, and database changes detected by hourly checks. It created one endpoint per Stripe account across store views. For multiple domains it used a store view domain instead of the base URL. Webhook signature verification could be disabled only in Magento developer mode. L94–L107, L173–L175
- With **Place order first** enabled and 3DS required, the guide placed payment collection after successful authentication and before order placement. With the setting disabled, the order entered **Pending Payment** before the 3DS dialog opened. Successful authentication redirected the customer to the success page. The subsequent asynchronous `charge.succeeded` webhook moved the order to **Processing** or **Complete**. L115–L119
- After failed or abandoned authentication, inventory remained reserved until a cron job canceled the order after 2–3 hours. Merchants could shorten the pending payment lifetime. The guide specified the **GraphQL** option for custom storefronts using GraphQL. L121–L125
- IC+ overcapture allowed a higher capture amount subject to card network, merchant country and merchant category. The admin invoice field used the store’s base currency. The custom amount was omitted from order and invoice documents and Stripe Tax calculations, risking inaccurate reconciliation. The guide recommended **Payment Action = Order** when dependent products and documents needed to match the final payment. L129–L137
- By default, partial capture released the remaining authorization. Collecting the balance required a new payment that could fail. IC+ multicapture allowed multiple installments against the same authorization. L139–L141
- IC+ extended authorizations required **Authorize Only** and allowed holds of up to 30 days depending on the card network. Merchants had to follow network rules and inform customers. Some networks could restrict eligibility by merchant category code. The guide described checking **Authorization expires** on a test order in Magento Admin. L145–L155
- For Mexico’s **Meses sin intereses**, merchants enabled the payment method in the Stripe Dashboard. When customers selected installments, merchants received the full amount less fees upfront and the customer’s bank collected installments over time. L157–L161
- The missing-order email option covered `charge.succeeded` events for which Stripe could not find the order. Stripe sent the notification to the store’s configured **General Email**. L169–L171

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-configuration-2026-11-07|use-stripe-apps/adobe-commerce/payments/configuration · 2026-11-07]]
