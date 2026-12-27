---
title: "Stripe — Tax for marketplaces"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/tax-for-marketplaces"
raw_files:
  - "stripe-tax-tax-for-marketplaces-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide covered Connect marketplaces responsible for collecting, filing and reporting indirect taxes. It explained how the platform configured tax collection, retained tax from connected-account proceeds and accessed reports for filing and remittance.

## Key takeaways and detail locators

- Marketplace facilitator or deemed seller status depended on the jurisdiction and business model. The guide directed operators to determine their responsibilities first and treated US 1099 reporting separately (L9–27).
- Calculations used the platform’s head office, preset tax code and registrations. Connected-account tax status columns appeared empty in this model. Product classification was required, though a platform preset could suffice for a single category. The guide described automatic collection after integration in jurisdictions with active registrations (L35–56, L542).
- For Payment Links, Checkout Sessions, Billing subscriptions and Invoicing, the guide excluded direct charges when the platform was liable. Destination charges and separate charges and transfers used `automatic_tax[liability][type]=self`. Destination charges identified the connected account in transfer data. Separate transfers used the charge ID as `source_transaction` and the connected account ID as `destination` (L64–184, L188–316, L318–439).
- For one-time Payment Links and Checkout payments, the platform issuer setting `invoice_creation[invoice_data][issuer][type]=self` was optional when automatically sending invoices. Subscriptions through either interface called for `subscription_data[invoice_settings][issuer][type]=self`. Payment Links used top-level `transfer_data[destination]` for destination charges. Checkout nested it under `payment_intent_data` for payments and `subscription_data` for subscriptions (L72–99, L134–160, L196–225, L262–290).
- Billing subscriptions specified `invoice_settings[issuer][type]=self` and standalone invoices specified `issuer[type]=self`. The guide said the issuer must always match the liable entity where invoice PDFs serve as tax instruments, citing the EU. Billing subscriptions with separate charges and transfers explicitly called for `on_behalf_of` set to the connected account ID. Billing destination charges, Invoicing, Payment Links and Checkout described the corresponding field as optional when the connected account was the settlement merchant (L79–99, L141–160, L203–225, L269–290, L328–366, L391–416).
- For custom PaymentIntents, the guide discouraged direct charges because the connected account controlled refunds and needed to understand withholding to refund both parties correctly. Destination and separate-charge flows used the Tax Calculation’s `amount_total` as the payment amount and stored its ID in `metadata[tax_calculation]`. Both flows and off-Stripe payments required the platform to record tax transactions and account for refunds (L441–540).

> [!warning] Contradiction
> The concept’s general instruction to enable `automatic_tax` on a PaymentIntent does not describe this marketplace integration. The guide used a separate Tax Calculation, PaymentIntent metadata and explicit transaction recording and refund accounting (L451–525).

- The platform had to retain collected tax for remittance. For Checkout and Payment Links destination charges, it could reverse the Session’s total tax using the transfer ID from the Charge and automate the reversal on `checkout.session.completed`. Separate transfers excluded tax and required a complete Session (L544–589).
- For invoice destination charges, the platform could exclude tax from `transfer_data[amount]` or include it in `application_fee_amount` before finalization. Reversing the tax amount or making a separate transfer net of tax required a paid invoice (L599–657).
- For subscription destination charges, the platform could preview the invoice tax before creation and set `transfer_data[amount_percent]` to exclude tax or `application_fee_percent` to retain it. Later cycles could use `invoice.created` to update flat amounts before finalization. Reversals and separate transfers used the latest invoice’s tax. Invoice and subscription reversal automation used `invoice.payment_succeeded` (L638–640, L667–742).
- For PaymentIntent destination charges, the platform could exclude the applicable exclusive or inclusive tax from the transfer amount, include it in the application fee at creation, or reverse it after success using `payment_intent.succeeded`. Separate transfers excluded the applicable tax. Across these integrations, the guide described transfer reversals as best suited to transactions without currency exchange (L572, L640, L725, L752–810).
- The platform could access Dashboard Tax Reporting or download itemized transactions for which it was liable through the Report API using `tax.transactions.itemized.2`. The 2022 interval was an example (L814–832).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-tax-for-marketplaces-2026-11-07|tax/tax-for-marketplaces · 2026-11-07]]
