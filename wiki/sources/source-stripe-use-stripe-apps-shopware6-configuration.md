---
title: "Stripe — Install and configure the Stripe app for Shopware 6"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/shopware6/configuration"
raw_files:
  - "stripe-use-stripe-apps-shopware6-configuration-2026-11-07.md"
tags: [stripe, shopware]
---

## Overview

The November 7, 2026 guide described how merchants could install and configure the Stripe app for Shopware 6, connect Stripe accounts to sales channels, choose a checkout form and control when funds were captured.

## Key takeaways and detail locators

- Merchants installed the app through the Shopware backoffice and added **Pay with Stripe** to the selected sales channel. Making it the default to display it first at checkout was optional. The guide advised testing before production and warned that duplicating a production shop for staging could corrupt the original shop’s data. L13–L35
- **Live Mode** connected Shopware for live payments. **Test Mode** let merchants test app functionality without processing live payments. In the Stripe Dashboard, merchants selected their Shopware account under **Select your platform** and activated payment methods separately from their Stripe account’s payment methods. Connecting a new account required reactivating preferred methods. L57–L73
- Sales channels used the main Stripe account by default. Merchants could clear **Use default account** and connect a different Stripe account for each channel, with separate test and live connection options. L75–L85
- Merchants could embed the Payment Element or redirect customers to Stripe-hosted Checkout. The integrated form supported themes, placement controls and local customization through the Elements Appearance API. Merchants could customize hosted Checkout in the Dashboard. L87–L102
- Stripe recommended collecting and verifying postal codes. Clearing **Never collect the postal code** required a postal code for cards issued in Canada, the United Kingdom or the United States. Selecting the field disabled postal code collection. L104–L110
- With simultaneous authorization and capture, the issuing bank transferred funds automatically after confirming the cardholder could pay. With separate authorization and capture, the merchant captured funds later by changing the order’s payment status from `Authorized` to `Paid` or `Partially paid` in the Shopware administration panel. L112–L118

## Related

- [[stripe]]
- [[stripe-shopware]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-shopware6-configuration-2026-11-07|use-stripe-apps/shopware6/configuration · 2026-11-07]]
