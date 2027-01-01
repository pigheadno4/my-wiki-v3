---
title: "Adyen for Platforms automatic split configuration"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/automatic-split-configuration"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/platforms/automatic-split-configuration/2026-12-27.md"
  - "adyen/docs/platforms/automatic-split-configuration/2026-09-15.md"
tags: [adyen, platforms, automatic-splits, split-configuration, balance-accounts]
---

## Overview

For automatic splitting of transactions processed through users’ stores, the platform creates a profile with at least one rule in Customer Area or through the Management API and links it to the user’s store. Matching rules allocate funds and fees between the platform’s liable balance account and the user’s balance account (2026-12-27, lines 19–33, 55–60).

## Key takeaways

All conditions must match. Priority runs from currency through payment method or variant, card usage type, card region, funding source and shopper interaction. Specificity wins within each priority. Adyen recommends an all-ANY rule because unmatched transactions otherwise default to the liable account (2026-12-27, lines 37–51, 71–96).

Commission and transaction-fee instructions are required. In-person DCC markup allocation remains a pilot. Automatic splits use currency-specific half-to-even rounding. Variable commission includes tips and surcharges by default. The platform can ask Support to exclude the tip, surcharge or both from variable Commission and Additional commission calculations (lines 55–69, 187–224, 226–239).

Adyen uses the matching profile at capture only if neither authorization nor capture included split instructions. Intervening profile updates then apply, and a changed capture amount triggers recalculation (lines 258–264).

Pilot refund and chargeback rules allow full allocation to either account or the captured split ratio. The ratio is unsupported for refunds and chargebacks of partial captures. Applicable request instructions take precedence over booking-date profile selection (lines 266–294).

> [!warning] Contradiction
> Conflict between the general capture wording and the explicit December condition limits when profile updates apply. On 2026-09-15, lines 258–262 described capture-time profile checks, intervening updates, recalculation for changed amounts and capture-request overrides. The 2026-10-18 summary reflected that guidance but its statement that Adyen uses an intervening profile update is too broad for December. On 2026-12-27, lines 260–264 retain the general wording while expressly limiting profile use to captures where neither authorization nor capture included split instructions. Checking the profile does not establish that Adyen uses it. Recalculation for a changed capture amount remains documented.
>
> On 2026-09-15, lines 62–65 and 75 listed refund and chargeback amounts and costs and described refund-request overrides. On 2026-12-27, lines 62–65, 75 and 266–276 retain that guidance and add pilot restrictions, full-account or captured-ratio allocation, the partial-capture exception and chargeback overrides. December lines 278–294 add booking-date selection, original-event dates for reversals, refund instructions for second chargebacks and fallback to the currently linked profile. These additions establish no rollout date.
>
> On 2026-09-15, line 51 labeled card usage type a pilot. On 2026-12-27, line 51 omits the warning without establishing general availability. Both dates retain the payment-method variant option at line 42 and the in-person DCC markup pilot at line 69. The variant wording remains operational guidance. Both dates also retain the same hierarchy discrepancies. Scenario 3 attributes rule 5 to Mastercard specificity although rules 1 and 5 differ by funding source. Scenario 7 selects commercial-card rule 8 over currency-specific rule 7 despite currency ranking first (2026-09-15 and 2026-12-27, lines 87–96, 104–111, 138–146, 179–185).

## Related

- [[adyen]] · [[adyen-automatic-split-configuration]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms page explains automatic transaction splitting for a platform that processes its users' transactions through stores. A split-configuration profile contains rules with matching conditions and split logic; linking the profile to a user's store lets Adyen apply that logic to transactions processed through the store. The page describes configuration and expected booking behavior, not an executed payment, merchant-of-record assignment, settlement, or payout. [[adyen]] [[adyen-platforms]] [[adyen-automatic-split-configuration]]

### Key takeaways · 2026-09-15

- Create a profile with at least one rule in Customer Area or through the Management API, then link it to the user's store. A matching rule specifies amounts for the platform's liable balance account and the user's balance account. Currency, payment method, funding source, and shopper interaction are required condition dimensions in this page; card region is optional, while card usage type is described here as a pilot not available to all platforms.
- All of a rule's conditions must match. If multiple rules match, Adyen selects by priority: currency, payment method or variant, card usage type, card region, funding source, then shopper interaction. Within a priority, the more specific rule prevails. The examples illustrate this selection; one scenario's explanatory wording calls the selected funding-source rule a payment-method comparison, so use the stated hierarchy rather than that wording as the rule.
- Split logic can assign platform commission, transaction fees, and optional additional commission; it also includes refund and chargeback amounts/costs, post-conversion remainder, surcharge and tip. The in-person DCC markup allocation is explicitly pilot-only. Transaction fees can be booked to the liable or user balance account, together or separately. The page does not provide the detailed fee-type schema or prove any particular downstream booking.
- A catch-all rule with all conditions set to ANY is recommended. If no specific rule matches without one, the transaction is booked to the platform's liable balance account by default. More broadly, absent profile or per-request split instructions, the page says transaction amounts and fees default to that liable account. Split instructions in an individual payment, capture, or refund request override the automatic split for that request.
- Automatic split amounts use the transaction currency's maximum decimal precision and half-to-even rounding. Fixed commission is in minor units; variable commission is in basis points. By default, variable commission uses the total payment amount including tip and surcharge; Support can configure a choice to exclude either or both. That choice affects variable Commission and Additional commission in the profiles.
- At capture, Adyen checks the profile again, recalculates splits if the captured amount differs from authorization, and uses a profile updated between authorization and capture. Capture-request split instructions override it. Configuration text and examples do not establish actual capture, balance transfer, or financial outcome.

### Detail locators · 2026-09-15

- Raw lines 15–33: store/profile setup, liable-account default and profile-rule concept.
- Raw lines 35–75: condition and split-logic tables, card-usage and DCC pilots, catch-all fallback and request override.
- Raw lines 77–96: matching-rule granularity and priority order; lines 98–185 contain illustrative scenarios, with a wording inconsistency at lines 138–146.
- Raw lines 187–224: currency precision and half-to-even rounding, including tie examples.
- Raw lines 226–256: commission basis, Support-configured tip/surcharge inclusion and illustrative calculation.
- Raw lines 258–262: capture amount recalculation, profile reevaluation and capture-request override.

### Related · 2026-09-15

- [[source-adyen-docs-platforms-automatic-split-configuration-create-split-configuration]] — separate profile-creation and store-linking guide, with enablement, roles and API examples.
- [[adyen-platforms]] — platform/user and balance-account context.

## Raw Sources

- [[raw/adyen/docs/platforms/automatic-split-configuration/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/automatic-split-configuration/2026-09-15|Automatic split configuration, fetched 2026-09-15]]
