---
title: "Stripe — Installing, upgrading and uninstalling the payments module for Adobe Commerce (Magento 2)"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/install"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-install-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide documented Marketplace and raw package installation, upgrades and removal of the Stripe payments module for Adobe Commerce (Magento 2). It also described compatibility and maintenance policies and version 4.1 changes to subscription accounting, captures and refunds.

## Key takeaways and detail locators

- Stripe recommended testing before production installation. The recommended Marketplace route required ordering the module through Adobe Marketplace and running `composer require stripe/stripe-payments` in the Adobe Commerce directory. Composer could request Adobe Commerce authentication keys. The raw package route used an extracted Stripe archive and `composer require stripe/stripe-php:~17.6`. Both routes required module setup and, in production mode, compilation and static file deployment (L9–L38, L40–L69).
- Before upgrading, the guide directed operators to back up files and the database, start in a sandbox, preserve customizations and review the changelog. It described patch releases as backward compatible, while minor and major releases could introduce incompatible changes. Operators with customized code needed to port their changes and resolve conflicts after upgrading (L71–L80).
- Marketplace upgrades removed and reinstalled the Composer module. Raw package upgrades disabled the module, deleted `app/code/StripeIntegration/Payments`, extracted the replacement and re-enabled the module. The final raw package upgrade command appeared as `php bin/magento cache:cleanStripeIntegration_Payments`. Its intended syntax was unresolved (L82–L108).
- Before uninstalling, the guide called for file and database backups and a copy of customizations. Marketplace removal used Composer to remove `stripe/stripe-payments`. Raw package removal disabled the module, removed `stripe/stripe-php` through Composer and deleted the module directory. Both procedures included setup, compilation, static deployment and cache maintenance (L111–L143).
- The captured policy listed Adobe Commerce 2.3.7–2.4.x as supported. Support had ended for Adobe Commerce 2.0–2.3.6, with payments module 2.9.5 identified as the last compatible release. Separately, Stripe provided bug fixes and security patches for payments module 4.5.x and later and recommended upgrading to the latest published release (L145–L154).
- Version 4.1.0 changed how the module handled orders invoiced without collecting payment for trial subscriptions, future subscription starts and existing plan upgrades or downgrades. Previously, the module automatically refunded and closed those orders using offline credit memos. It deprecated those automatic refunds, priced affected items at zero and excluded them from shipping calculations. Subtotal, shipping and tax were zero for those items, with only regular products contributing to those amounts in mixed orders (L160–L174).
- Previously, partial captures or refunds initiated in the Stripe Dashboard automatically created Magento invoices or credit memos without order items, causing tax reporting issues. In version 4.1, only full captures and full refunds generated those documents automatically. Stripe advised merchants to perform partial captures and refunds in Magento admin to preserve tax breakdowns and accurate reporting to the Stripe API (L176–L186).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-install-2026-11-07|use-stripe-apps/adobe-commerce/payments/install · 2026-11-07]]
