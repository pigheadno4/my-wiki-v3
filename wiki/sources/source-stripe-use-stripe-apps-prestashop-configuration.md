---
title: "Stripe — Install and configure the Stripe module for PrestaShop"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/prestashop/configuration"
raw_files:
  - "stripe-use-stripe-apps-prestashop-configuration-2026-11-07.md"
tags: [stripe, app-integrations]
---

## Overview

The November 7, 2026 guide described how merchants could install and configure the Stripe module for PrestaShop, accept payments through an embedded Payment Element or Stripe-hosted Checkout, manage capture and order creation, synchronize store data and initiate refunds.

## Key takeaways and detail locators

- For Marketplace installation, merchants selected the Stripe account, reviewed and approved app permissions, chose a sandbox or live mode and stored the generated keys securely. The guide also described manual ZIP installation, upgrades through Module Manager and connection through **Connect with Stripe** on the configuration page. L13–L39, L53–L59

> [!warning] Contradiction
> The installation guide described distinct restricted keys for each integration and said a secret key was unnecessary, yet it also instructed merchants to finish configuration with newly generated publishable and secret keys. The connection step referred only to the key from the module. L13, L23, L59

- The integrated Payment Element supported more than 25 payment methods in the guide. Merchants could customize its layout, placement and theme or redirect customers to Stripe-hosted Checkout. Optional Express Checkout buttons supported both guests and signed-in customers. L61–L107
- Stripe recommended clearing **Never collect the postal code** to require postal codes for cards issued in Canada, the United Kingdom or the United States. Selecting the field disabled collection. L109–L115
- Clearing **Enable separate authorization and capture** combined authorization and capture. Selecting it deferred capture. The guide described a usual seven-day window for authorizing a charge. L117–L125
- For deferred capture, changing the PrestaShop payment status from `Authorized` to the configured **Catch status** triggered automatic capture. If capture failed, the order moved to the status configured for authorization expiry before capture. Merchants could also select the order under **Uncaptured** in the Stripe Dashboard and click **Capture**. L127–L133
- Both **On session** and **Off session** asked customers whether to save payment details. **Off session** also notified customers that providing card information authorized future charges under the merchant’s terms. **Off** disabled saving. L135–L141
- The recommended **Payment Flow** created the order when the customer clicked **Place Order**. The legacy flow waited until Stripe validated the payment. L143–L148
- PrestaShop recommended linking the store to a PrestaShop account and enabling Cloud Sync for backup and synchronization. Account linking and permission to share data with the module each had a separate confirmation. On PrestaShop 1.7 with multishop enabled and **All shops** selected, a persistent dependency installation dialog could be bypassed with **Skip** or by selecting a specific shop. L154–L168
- To initiate a refund, merchants copied the order’s Stripe Payment ID into the module’s **Refund** tab, chose a full or partial refund and clicked **Request Refund**. Partial refunds required an amount. The guide documented submission without establishing refund completion. L170–L186
- The Payment Method Messaging Element displayed localized buy now, pay later installment plans on product and cart pages based on customer location, currency and order total. L188–L194

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-prestashop-configuration-2026-11-07|use-stripe-apps/prestashop/configuration · 2026-11-07]]
