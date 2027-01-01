---
title: "Stripe — Set up Stripe Tax"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/set-up"
raw_files:
  - "stripe-tax-set-up-2026-12-29.md"
  - "stripe-tax-set-up-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Set up Stripe Tax

Configure Stripe Tax to calculate and collect tax automatically through the Dashboard or API. The December 29, 2026 guide also describes optional Stripe MCP assistance and CLI checks, with write review and sandbox testing before live payments.

- Confirm the head office or physical shipping origin. The product preset applies when `Product.tax_code` is unset. Use the preset shipping tax code if you sell physical goods and want to tax shipping fees. The price default applies when `Price.tax_behavior` is unset. Automatic pricing excludes tax for USD and CAD and includes it for all other currencies. Register with the local authority before collecting and record the registration in Stripe (L33–67).
- Activation leaves existing invoices, subscriptions and payment links unchanged. Enable each separately. Filing is optional after registration and collection begin. Stopping collection requires disabling automatic calculation, removing active registrations and updating existing objects and applicable API flows (L73–105, L107–130).

> [!warning] Contradiction
> The earlier Stripe Tax concept listed PaymentIntents among objects enabled through `automatic_tax`. Both setup captures direct custom `PaymentIntent` flows to calculate and record tax through the Tax API instead (November 7, 2026 L81–85, December 29, 2026 L87–91).

November 7, 2026 described Dashboard and API setup and explained tax codes in terms of rates (L9–11, L33–39). December 29, 2026 adds optional Stripe MCP and CLI workflows, write review and sandbox testing, and clarifies that taxability can differ by jurisdiction (L9–17, L39–45). Product and shipping code conditions, price defaults, registration and activation instructions remain unchanged (November 7 L37–99, December 29 L43–105). Only the invoice creation link fragment changed in the API table (November 7 L89, December 29 L95).

Evidence — [[raw/stripe-tax-set-up-2026-12-29|Set up Stripe Tax, December 29]] · December 29, 2026 L9–23 for setup and agent safeguards, L33–67 for defaults and registration, L69–105 for activation, L107–130 for filing and disabling collection.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 setup guide described how merchants configured Stripe Tax, recorded registrations, enabled automatic tax through the Dashboard or API, arranged filing and stopped tax collection.

## Key takeaways and detail locators

- Setup required a Stripe account and Tax activation. The prerequisites listed a secret or restricted API key for API integrations. The guide directed programmatic setup to the Tax Settings API and platforms and marketplaces to the separate Connect guide (L9–21).
- The head office defaulted to the Stripe business address. The guide defined it as the business location or, for physical goods, the shipping origin. Merchants could confirm it in the Dashboard or retrieve and update it through the API (L27–31).
- The preset product tax code applied when a Product lacked `tax_code`. Merchants had to select an appropriate code for every product or service and check existing products against the preset. The guide specified a separate shipping preset for merchants selling physical goods who wanted to tax shipping fees (L33–41).
- The default applied when a Price lacked `tax_behavior`. Exclusive pricing added tax to the price, while inclusive pricing kept the total unchanged. Automatic pricing treated USD and CAD as exclusive and all other currencies as inclusive (L43–53).
- Merchants had to register with the local tax authority before collecting tax. Recording the registration in Stripe identified the region for collection. Without a registration in the customer’s location, calculations returned zero tax. The Dashboard allowed future effective dates (L57–61).
- Dashboard activation through **Get started** automatically enabled tax for new Dashboard transactions involving invoices, subscriptions and payment links. API integrations set `automatic_tax.enabled=true` when creating each invoice, subscription, payment link or Checkout Session. Checkout covered both one-time purchases and subscriptions. The guide directed merchants to make these requests on the server with a restricted key granting write access to the relevant resource (L67–92).
- Existing invoices, subscriptions and payment links remained unchanged under either activation route. Each required a Dashboard edit or an API update with `automatic_tax.enabled=true` (L77, L95–99).

> [!warning] Contradiction
> The concept lists PaymentIntents among objects enabled through `automatic_tax`. The setup guide directed custom PaymentIntent flows to calculate and record tax through the Tax API instead (L81–83, L93).

- After adding registrations and starting collection, merchants could configure automated returns and remittance in registered regions. The guide reported combined coverage by Stripe and its partners in more than 90 countries and all US states. It listed Stripe filing in the US, for simplified GST/HST registrations in Canada and for non-Union OSS registrations through Ireland. It directed other filings outside the US to Taxually (L101–112).
- To stop collection, the guide instructed merchants to turn off automatic calculation in Dashboard settings, remove active registrations from Locations and disable automatic tax on each existing subscription, payment link and invoice. The per-object API alternative was `automatic_tax.enabled=false`. API-created Checkout Sessions required discontinuing `automatic_tax.enabled=true`, while custom Tax API flows required removing tax calculation calls (L114–124).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-set-up-2026-12-29|December 29, 2026 · Set up Stripe Tax]]

- [[raw/stripe-tax-set-up-2026-11-07|tax/set-up · 2026-11-07]]
