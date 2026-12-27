---
title: "PayPal developer portal · Enable Pay Later Messaging on Magento PayPal Express Checkout · France"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/pay-later/magento-2/paypal/fr"
raw_files:
  - "paypal-new/v5/pay-later/magento-2/paypal/fr-2026-12-26.md"
  - "paypal-new/v5/platforms/pay-later/magento-2/paypal/fr-2026-07-15.md"
tags: [paypal, pay-later]
---

## Overview

The French Magento PayPal Express Checkout guide covers Pay Later Messaging for Pay in 4X and Pay in 6, 12 or 24X for eligible French buyers. Merchants must meet PayPal’s eligibility criteria for France and use Magento 2.4.3 or higher. Messaging is enabled for new merchants. Existing merchants must enable it themselves (lines 17–25).

In Magento admin, open **Stores** > **Configuration** > **Sales** > **Payment Methods** and select **Configure** beside **PayPal Express Checkout** (lines 45–48). Connect with PayPal or select **Sandbox Credentials** for testing. After agreeing to share credentials with Magento, sign back in to Magento admin and set **Enable PayPal Pay Later Experience** to **Yes** to activate messaging and buttons (lines 52–54). **Authorize** delays capture, **Sale** captures immediately and **Order** is also listed (line 57).

The [[source-paypal-portal-pay-later-overview|December overview]] requires a France-based PayPal merchant, a site serving France that is accessible in French, EUR transactions and a PayPal one-time payment integration. Reference Transaction and Recurring Payment integrations are excluded. Eligibility also depends on merchant status, sector and integration.

## Related July 15, 2026 guide

The guides have different URLs. July describes Pay in 4X for €30–€2,000 and says only the US Pay Later button is available (July lines 13 and 51), while December also lists Pay in 6, 12 or 24X and omits the US-only warning without confirming French Pay Later button availability (December lines 17 and 54). The July Magento range conflicts with the [[source-paypal-portal-pay-later-overview|July and December Pay Later overviews]], which both give €20–€3,000 for the French four-payment product. December Magento gives no purchase range. July excludes certain categories, including digital or non-physical goods. December does not establish that these exclusions were lifted.

## Related

- Company [[paypal]]
- Topic [[paypal-pay-later]]

## Raw Sources

- [[raw/paypal-new/v5/pay-later/magento-2/paypal/fr-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/platforms/pay-later/magento-2/paypal/fr-2026-07-15|July 15, 2026 related guide, different URL]]
