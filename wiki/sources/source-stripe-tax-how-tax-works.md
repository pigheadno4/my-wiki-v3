---
title: "Stripe — How Stripe Tax works"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/how-tax-works"
raw_files:
  - "stripe-tax-how-tax-works-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described the indirect tax compliance cycle, the business’s registration and filing responsibilities, and how Stripe Tax calculated and collected tax. It distinguished fee triggers for no-code and low-code integrations, custom Tax API flows and Connect accounts.

## Key takeaways and detail locators

- Businesses had to identify where they owed sales tax, VAT or GST. Stripe monitored Stripe transactions to help identify obligations. Registration with the relevant authority could be required before the first transaction or after reaching a local threshold. Businesses then added their registrations in Dashboard Locations. The guide directed US remote sellers to Stripe for registration and other cases, including US physical presence, to Taxually. (L33–45)
- Tax calculation used the business address, registrations, product tax codes, customer location and customer status. Both Dashboard-based collection and custom Tax API payment flows required customer location information. The guide described customer tax IDs as inputs to B2B and possible reverse-charge treatment and said Stripe Tax did not validate their existence or validity. Customers could also be marked exempt. (L29–31, L47–53)
- Automatic application after setup covered newly created transactions. Existing subscriptions required migration to enable automatic tax. (L55–57)
- Businesses collecting tax had to file and remit in every registered location. The guide described filing through Stripe in the US, for simplified Canadian GST/HST registrations and for EU non-Union OSS registrations in Ireland. Taxually, Marosa and Hands-off Sales Tax supported filing in other supported locations. (L59–70)
- Pricing covered live transactions where the business was registered to collect tax. A calculation fee could apply even if payment went uncollected, a charge was disputed or calculated tax was zero. Configuration, threshold monitoring based on past Stripe payments, abandoned Checkout Sessions, never-finalized draft invoices, credit notes and zero-amount trial invoices carried no fee. (L72–91)

> [!warning] Contradiction
> L81 said a zero-amount Tax API transaction might incur a fee and excluded no-code and low-code transactions. L83 said zero-amount transactions incurred no fee without qualifying the integration. The Tax API treatment remained unresolved.

- For no-code and low-code integrations, configured registrations alone did not trigger fees on Checkout Sessions, subscriptions or invoices without `automatic_tax` enabled. With automatic tax enabled and an active registration covering the customer’s jurisdiction at the relevant time, payment-mode Checkout and Payment Link Sessions incurred fees on completion. Direct subscriptions and subscription-mode Checkout incurred renewal fees when the renewal invoice was finalized. (L95–102, L105)
- Under the same automatic-tax and registration conditions, one-off invoices incurred fees at finalization, even if unpaid or later marked paid out of band. Refunds, credit notes, voids and chargebacks left the original fee in place without an additional fee. (L103–104)
- With an active registration covering the customer’s jurisdiction, successful Tax API calculations and successful Tax Transaction creation each triggered a fee after request completion, including for non-Stripe payments. A successful recalculation after updated inputs also incurred a fee. Validation failures and partial or full reversals incurred no additional fee. (L107–118)
- For Connect Standard accounts, the party liable for tax paid any applicable integration fee. For Custom and Express accounts, the platform paid any applicable fee regardless of which party was liable. Dashboard fee categories appeared under Balances > All activity. (L120–132)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-how-tax-works-2026-11-07|tax/how-tax-works · 2026-11-07]]
