---
title: "Stripe — Testing and troubleshooting the Stripe Tax Extension for WooCommerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/woocommerce/troubleshooting"
raw_files:
  - "stripe-use-stripe-apps-woocommerce-troubleshooting-2026-11-07.md"
tags: [stripe, woocommerce]
---

## Overview

The November 7, 2026 guide covered sandbox testing, reconnection to a live Stripe account and troubleshooting tax calculations and transaction reporting in the Stripe Tax Extension for WooCommerce.

## Key takeaways and detail locators

- Sandbox tax calculations incurred no fees. Sandbox mode sent the store’s tax calculations and transactions to the Stripe sandbox. **To prevent real payments**, the merchant had to enable test mode separately in WooPayments or the Stripe payment extension before testing checkout (L13–L15).
- For sandbox testing, the guide directed merchants to install the WooCommerce Tax Stripe App in the sandbox, select **Sandbox** in WooCommerce’s Stripe Tax settings and enter the app’s restricted API key in **Secret key (test mode)**. They were to test the connection, save changes and confirm a registration, then use a customer address in the registered jurisdiction to recalculate a manual order or check tax at checkout (L19–L41).
- To resume live tax activity, merchants were to install the app in the live account if needed, select **Live** and enter that account’s restricted API key in **Secret key (live mode)**. They were to test the connection, save changes, confirm a registration and separately restore the payment provider to live mode if they had enabled test mode (L45–L54).
- Tax required an active registration in the customer’s jurisdiction and a product taxable there. For missing tax, the guide advised checking the connected account or sandbox, **Enable tax rates and calculations** and **Enable Stripe Tax**. If tax was still missing, merchants could inspect API responses in Workbench for the reason behind a zero rate and review errors in **WooCommerce > Status > Logs** (L60–L71, L85–L87).
- Multiple taxes on one line item could legitimately have identical names and amounts. Merchants could select **As a single total** under **Display tax totals** to show customers one amount (L73–L77).
- For missing transactions, the guide advised checking that the Dashboard showed the same live account or sandbox as the extension. A completed transaction could take a few minutes to appear on the Tax Transactions page after the extension recorded it (L79–L83).
- The extension did not support ship-from addresses (L89–L91).

## Related

- [[stripe]]
- [[stripe-woocommerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-woocommerce-troubleshooting-2026-11-07|use-stripe-apps/woocommerce/troubleshooting · 2026-11-07]]
