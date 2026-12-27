---
title: "Stripe — Installing and configuring the Stripe Tax Extension for WooCommerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/woocommerce/configuration"
raw_files:
  - "stripe-use-stripe-apps-woocommerce-configuration-2026-11-07.md"
tags: [stripe, woocommerce]
---

## Overview

The November 7, 2026 guide described how WooCommerce merchants could install the Stripe Tax Extension, connect their Stripe account and configure automatic sales tax, VAT and GST calculation and collection. It also covered registrations, checkout testing, reporting and refunds.

## Key takeaways and detail locators

- Merchants installed the Stripe Tax Extension on their WooCommerce store through a free order and supplied the store URL. Separately, they installed the WooCommerce Tax Stripe App on their Stripe account. The app could be installed and tested in a sandbox before deployment. In WooCommerce’s Stripe Tax tab, merchants chose Live or Sandbox mode, entered the app’s restricted key in the **Secret key** field and used **Test connection** to verify the key. (L15–L30)
- Previously configured Dashboard tax settings populated automatically. Merchants set their business address in the Stripe Dashboard and chose a default product tax code, a code for taxable fees and tax-inclusive or tax-exclusive pricing in WooCommerce. Optional product-specific codes replaced the default for those products. Merchants could also configure individual customers’ tax status. (L9–L11, L32–L41, L57–L81)
- Tax did not apply until merchants added registrations for jurisdictions where they needed to collect it. Only supported countries and registration types were eligible, and some jurisdictions required additional information. **End immediately** deleted individual or selected registrations from the configuration. (L43–L55)
- Collection required enabling and saving both **Enable tax rates and calculations** on the WooCommerce General tab and **Enable Stripe Tax** on the Stripe Tax tab. The first enabled checkout tax calculations and rate configuration. The second enabled automatic calculation and collection across transactions. (L83–L89)
- The guide recommended testing checkout with addresses in registered jurisdictions and with the store address. Although checkout calculations used the entered address, certain product tax codes, including most services, used the head office address as the tax origin. Some scenarios yielded zero tax. (L91–L93)
- Once collection began, the extension sent transactions to Stripe Tax for Dashboard reports and exports. Optional tax customizations could override product tax behavior. (L95–L101)
- Initiating a WooCommerce refund reduced tax liability and automatically updated tools such as tax obligations monitoring. Stripe Tax fees were not refunded. (L103–L107)

## Related

- [[stripe]]
- [[stripe-woocommerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-woocommerce-configuration-2026-11-07|use-stripe-apps/woocommerce/configuration · 2026-11-07]]
