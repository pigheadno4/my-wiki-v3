---
title: "Stripe — Tax customizations"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/tax-customizations"
raw_files:
  - "stripe-tax-tax-customizations-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 Dashboard guide described how businesses could override taxability or rates for a product tax code in a supported jurisdiction. It covered rule maintenance, precedence, reporting exclusions and restrictions for Connect platforms.

## Key takeaways and detail locators

- The guide described enabling customizations in Tax settings and recommended testing the first rule in a sandbox. Customized calculations and transactions incurred no additional charge over ordinary tax calculations or transactions (L19–33).
- Rules specified a product tax code, jurisdiction, tax type and tax behavior. They took effect immediately unless scheduled. Locations could cover a country or state, or a US city, county or district. A US state rule covering all its jurisdictions could not use a custom rate. US address-level results could vary, and codes taxed at the business location required a rule for that location (L34–49).
- The guide illustrated possible overrides with personal-use SaaS in Louisiana (`txcd_10103000`), regional newspapers in Poland (`txcd_35020100`) and food for non-immediate consumption in New York (`txcd_40040000`). These were examples of business choices in the captured guide (L11–15).

> [!warning] Contradiction
> The concept’s general claim that no manual rate management was needed did not cover customizations. Businesses had to maintain overridden taxability and custom rates. Rules using Stripe’s standard rate still received standard-rate updates. Stripe resumed managing updates after removal (L17, L42–43, L60).

- Scheduled rules allowed start and end changes. Active rules allowed only end-date and end-time changes. Changing the tax code, location or rate required archiving and replacing the rule. Archiving was irreversible and restored Stripe’s default behavior (L62–83).
- The more specific matching rule prevailed. In the guide’s example, Boulder’s standard-rate rule took precedence over Colorado’s statewide non-taxable rule. Overlapping rules for the same tax code and the same specific jurisdiction were prohibited (L89–110).
- Rules could not override registration status, tax jurisdiction, cross-border zero-rating or reverse-charge rules, customer exemptions, unsupported countries or excluded territories, tiers, thresholds or taxable basis. Ticket sales were excluded. The Texas SaaS and New York clothing examples illustrated limits on taxable basis and price-based treatment (L112–124).
- Stripe excluded transactions containing customizations from US-specific location reports and summarized reports. Customizations did not transfer to TaxJar, which disregarded them when recalculating tax for filing (L85–87, L126).
- Qualifying Connect users included marketplaces responsible for collecting and remitting taxes for connected accounts, and connected accounts with Dashboard access and tax collection liability. Software platforms had partial support through each individual connected account’s Dashboard. They could not create one platform rule for all connected accounts (L128–143).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-tax-customizations-2026-11-07|tax/tax-customizations · 2026-11-07]]
