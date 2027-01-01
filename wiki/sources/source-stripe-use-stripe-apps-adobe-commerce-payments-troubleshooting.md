---
title: "Stripe — Troubleshooting the Adobe Commerce payments plugin"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/troubleshooting"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-troubleshooting-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide covered installation and upgrade problems, missing payment methods and wallets, stalled orders, and server errors in the Stripe payments plugin for Adobe Commerce. It explained how store operators could diagnose webhook failures and recover missed payment notifications.

## Key takeaways and detail locators

- For a Composer error finding `stripe/stripe-payments`, the guide directed operators to order the module from Adobe Marketplace, delete `~/.composer/auth.json` if they had entered incorrect keys, and retry Composer with the Adobe Commerce API keys of the account that placed the order. L11–L23
- If upgrade changes were missing, the guide linked separate Adobe Commerce 2.3 and 2.4 directory deletion instructions. After clearing those directories, operators were to run `php bin/magento setup:upgrade` and `php bin/magento cache:flush`. Production mode also required `php bin/magento setup:di:compile` and `php bin/magento setup:static-content:deploy`. Varnish users had to restart Varnish after deleting `var/cache/*` files. L25–L43
- For a missing checkout payment method, the guide suggested checking for a missing or outdated Stripe PHP library, another active Stripe module using an older library, incorrect Stripe API keys, and country or currency restrictions. L45–L52
- For missing Apple Pay or Google Pay after Express Checkout setup, the guide recommended checking Dashboard wallet settings, domain registration and enablement, the module’s Express Checkout setting, and the default fallback country. Both `www` and bare domains needed registration if both were valid. L54–L62, L74–L77
- Device checks included a wallet with at least one card, Safari on an iPhone running iOS 10 or later for Apple Pay, and desktop or mobile Chrome with a signed-in Google account for Google Pay. The guide required HTTPS with a valid TLS 1.2 certificate and advised checking for insecure page resources and firewall or Basic Auth interference with domain verification. L64–L72, L79–L83
- If wallets appeared at checkout but were absent on product pages, possible causes included disabled guest checkout, an invalid or missing TLS 1.2 certificate on product pages, or a theme override of the **Add to Cart** template. Less common wallet checks covered Apple Pay publishable key prefixes `pk_live_` and `pk_test_`, OneStepCheckout form refresh behavior for guest billing addresses, and Stripe.js initialization errors. L85–L97
- The initial `Pending Payment` status meant the customer’s bank authorization was pending. For redirect-based payment methods, Stripe notified the store by webhook when authorization occurred. Failure to advance to `Processing` could indicate missing or incorrect webhooks. L99–L101
- Operators were to check the Dashboard for an endpoint matching the store URL. If absent, they could try `bin/magento stripe:webhooks:configure` from the Magento root. For an existing endpoint, the guide recommended inspecting its error rate and error messages. L103–L109
- After repairing the webhook issue, operators were to identify failed `charge.succeeded` deliveries in the Dashboard and resend the affected events individually, by event ID range, or by date range. The date command accepted an optional end date and defaulted to the Magento time zone unless another was specified. L111–L123
- For HTTP 500 errors, the guide identified `var/log/system.log` and `var/log/exception.log` and described filtering, monitoring, or downloading logs for inspection. L125–L146

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-troubleshooting-2026-11-07|use-stripe-apps/adobe-commerce/payments/troubleshooting · 2026-11-07]]
