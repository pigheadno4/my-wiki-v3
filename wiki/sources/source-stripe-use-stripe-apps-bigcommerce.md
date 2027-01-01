---
title: "Stripe — Tax for BigCommerce"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/bigcommerce"
raw_files:
  - "stripe-use-stripe-apps-bigcommerce-2026-12-29.md"
  - "stripe-use-stripe-apps-bigcommerce-2026-11-07.md"
tags: [stripe, app-integrations]
---

## December 29, 2026 · Stripe Tax for BigCommerce

Merchants can configure Stripe Tax for BigCommerce to calculate and collect sales tax, VAT and GST while keeping their payment processor and payment settings. With order submission off, Stripe Tax can still calculate tax, but BigCommerce doesn’t submit completed orders to Stripe Tax for recording.

- Enable order submission if BigCommerce handles reporting, including for `BigCommerce Orders V2 API` orders. Leave it off if an ERP already reports the same orders to Stripe Tax. Enabling submission neither assigns Stripe as the tax provider nor automatically submits earlier orders. Orders without a tax provider aren’t submitted (L58–L70).
- Zero-tax orders can be recorded. Keep **API transactions** enabled for monitoring to include recorded live orders regardless of processor or tax amount. Local rules determine which sales count toward thresholds. Switching modes changes the store’s single Stripe connection. Monitoring and threshold notifications require live mode (L72–L74, L159–L170).

On November 7, 2026, the guide directed merchants to enable order submission and described sandbox testing (L52–L54, L129–L148). On December 29, 2026, it distinguished calculation from recording, advised leaving submission off when an ERP already reports the same orders to Stripe Tax, and clarified the store connection and live-only monitoring rules (L58–L74, L157–L170). Both captures restricted targeting to supported countries where the merchant wants to collect tax and is registered (November L46–L50, December L52–L56).

Evidence — [[raw/stripe-use-stripe-apps-bigcommerce-2026-12-29|Stripe Tax for BigCommerce, December 29]] · Set the provider options (L58–L74), How Stripe Tax uses shipping addresses (L151–L155), Test with Sandbox Mode (L157–L170) and Limitations (L172–L178).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how merchants could use the Stripe Tax app for BigCommerce to calculate and collect sales tax, VAT, and GST automatically. It covered installation, store configuration, tax reporting, refunds, sandbox testing and operating limits. Usage-based pricing followed the pay-as-you-go Stripe Tax API rate or the selected subscription plan (L5–L11).

## Key takeaways and detail locators

- Only admins could install the app from the BigCommerce marketplace. The guide directed users to prepare their Stripe account for Stripe Apps and click **Connect Stripe** within 10 minutes of installation. Linking the store to a different Stripe account required reinstalling the app (L15–L19, L153).
- The app could not run alongside another tax provider on the same store. A third-party tax provider configured on the Stripe account caused an error and had to be removed (L152).
- In Stripe, merchants set the head office address, preset tax code and default tax treatment of prices, then added registrations. They could skip enabling tax in their own integration or using the Stripe Tax API. In BigCommerce, **Test Connection** verified installation, and the order data submission option enabled reporting and returns features (L21–L38, L52–L54).
- Merchants had to maintain both addresses separately. Calculations used the BigCommerce shipping origin, while tax monitoring and registration availability used the Stripe head office address. The addresses did not sync automatically (L40–L44).
- Provider targeting was limited to supported countries where the merchant wanted to collect tax and was registered. Stripe Tax neither calculated nor reported tax for unsupported jurisdictions. Merchants had to handle those jurisdictions separately and could not substitute BigCommerce fallback tax (L46–L50).
- BigCommerce’s **Prices entered with tax** setting took precedence over Stripe’s default and did not sync automatically. Product-specific tax codes overrode the default code. The guide recommended leaving the BigCommerce default taxable code blank because manually entered values did not sync with Stripe. Optional shipping, handling, gift, fee and customer exemption settings are documented at L56–L95.
- Full and partial refunds through BigCommerce automatically reduced tax liability according to the refund. Stripe Tax fees were not refunded. Voids invalidated the entire tax quote, while credits replaced it with updated calculations. BigCommerce tax operations automatically flowed through to Stripe Tax calculations (L97–L116).
- Stripe generally recommended disabling BigCommerce fallback tax. Fallback calculations could produce inconsistent amounts and require manual corrections or refunds. Orders taxed by fallback during Stripe Tax outages were absent from Stripe Tax reports. Disabling fallback prevented checkout from completing during technical failures (L118–L127).
- For testing, merchants enabled **Sandbox Mode**, connected their Stripe sandbox account and ran simulated transactions. These tests did not process real transactions or apply tax to actual orders. Merchants had to click **Switch to live** to use their live account (L129–L148).
- Each shipping address required a separate order. Support was limited for currencies with three or more decimal places. To avoid missed calculations, the guide directed merchants to disable Puerto Rico and the United States Minor Outlying Islands as separate shipping destinations and have customers select the United States with the territory as the state or province (L154–L156).
- For missing checkout tax, the guide covered connection checks, targeted markets, addresses, registrations, exemptions and calculation logs. Some product tax codes could cause calculations to use the seller’s location instead of the shipping address (L158–L178).

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-bigcommerce-2026-12-29|December 29, 2026 · Stripe Tax for BigCommerce]]

- [[raw/stripe-use-stripe-apps-bigcommerce-2026-11-07|use-stripe-apps/bigcommerce · 2026-11-07]]
