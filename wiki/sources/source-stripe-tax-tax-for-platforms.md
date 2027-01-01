---
title: "Stripe — Tax for software platforms"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/tax-for-platforms"
raw_files:
  - "stripe-tax-tax-for-platforms-2026-12-29.md"
  - "stripe-tax-tax-for-platforms-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Tax for software platforms

Software platforms must verify each liable connected account’s tax settings, line-item tax codes and registrations before enabling automatic tax. An `active` settings status confirms only the head office address.

- Each line item needs a product `tax_code` or inline `price_data.product_data.tax_code`, with `defaults.tax_code` as the fallback. Missing both causes automatic-tax errors in Checkout Sessions and subscriptions. Without an active registration in the transaction jurisdiction, tax is `0.00` (L107–112, L795–799).
- For automatic tax on Checkout, Payment Links, subscriptions and invoices, the liable connected account supplies missing product and shipping codes. When the price or applicable currency option has `unspecified` tax behavior, Stripe uses the connected account’s default for direct charges and the platform’s default for platform-created destination charges and separate charges and transfers. Explicit `inclusive` or `exclusive` values take precedence (L132–142).

> [!warning] Contradiction
> The Dashboard description calls `active` settings ready for Stripe Tax (L118–122), but the verification instructions explicitly require separate code and registration checks (L107–112).

November 7, 2026 described the head office address and preset code as required and included at least one registration in setup (L95–107). December 29, 2026 distinguishes address readiness from product-code coverage and jurisdiction-specific registration, explains missing-code errors and adds the charge-specific defaults table (L75, L107–112, L132–142, L793–799). Both captures require product classification and active registration where tax is collected (November L123–125, L748–758, December L128–130, L765–775).

Evidence — [[raw/stripe-tax-tax-for-platforms-2026-12-29|Tax for software platforms, December 29]] · L75, L107–122, L126–142, L773–799

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide covered Stripe Tax integration for software platforms whose connected accounts were responsible for collecting, filing and reporting taxes. It described account readiness, charge-specific calculation and collection, troubleshooting, reporting and incremental country rollout.

> [!warning] Contradiction
> The November 7, 2026 platform guide directed platforms to check the connected account’s active registration for a zero amount with `not_collecting` (L756–776). The [[source-stripe-tax-zero-tax|zero-tax guide]] also identified an explicit Nontaxable product code (`txcd_00000000`) as a cause and advised checking it first (L55–60). The reason alone cannot establish that a registration is missing.

## Key takeaways and detail locators

- Platforms had to verify the connected account’s head office location, preset tax code, at least one registration and `active` tax settings before enabling automatic tax. The Dashboard exposed separate settings, threshold and registration statuses. A registration had to be active in the relevant jurisdiction for collection there (L95–119, L748–758).
- Accounts with Dashboard access could configure their settings there. Connect onboarding could collect the head office location and preset code only before onboarding was complete. Platforms could use the Tax Settings and Tax Registrations APIs with the connected account’s `Stripe-Account` header or provide embedded components through an AccountSession and ConnectJS. The component demos differed from live use. The guide said production use required no user authentication for custom accounts without Stripe Dashboard access (L15–99).
- Product classification was required. An account preset could suffice for a single product category, while optional catalog mapping allowed individual product codes (L121–125).
- Payment Links, Checkout Sessions, Subscriptions and Invoices showed `automatic_tax[enabled]=true`. Direct charges used the connected account header. Destination charges and separate charges with transfers assigned `automatic_tax[liability]` to the connected account. Destination charges also specified the transfer destination. The exact fields varied across one-time Payment Links (L133–208), subscription Payment Links (L210–283), one-time Checkout (L287–368), subscription Checkout (L370–449), Subscriptions (L453–530) and Invoices (L532–602).
- For destination and separate charges, one-time Payment Links and Checkout treated invoice issuer configuration as optional when automatically sending invoices. Subscription flows specified the connected account as invoice issuer. The Subscriptions and Invoices sections warned that in jurisdictions such as the EU where invoice PDFs serve as tax instruments, the issuer must always match the tax-liable entity (L158–181, L235–257, L314–339, L397–421, L479–502, L556–577).
- The Subscriptions API instructions explicitly included `on_behalf_of` for separate charges and transfers. Destination subscriptions treated it as optional when the connected account was the settlement merchant. Subscription Payment Links and Checkout used the optional `subscription_data[on_behalf_of]` under that condition for both charge types (L233–257, L395–421, L477–515).
- Custom PaymentIntent flows calculated tax under the connected account using `Stripe-Account`, then used the calculation’s `amount_total` as the payment amount and its ID in `metadata[tax_calculation]`. Direct charges also used the header on the PaymentIntent. For destination and separate charges, the platform owned the PaymentIntent while the connected account remained liable. Separate charges called for `on_behalf_of` when the connected account was the settlement merchant (L604–728).
- Off-Stripe payments also used connected-account Tax Calculation requests. Both custom workflows required creating tax transactions to record collected tax and accounting for refunds. The guide described the connected account receiving credit for collected tax by default across integrations (L730–750).
- The platform guide attributed a zero amount with `not_collecting` to a missing active registration for the transaction jurisdiction. The guide called for confirming registration activation before retrying. Other zero amounts could reflect exemptions, reverse charges or zero-rated products. Pending settings required checking `status_details.pending.missing_fields` (L756–776).
- Accounts with Dashboard access could use Tax Reporting. For accounts without access, the platform could request `connected_account_tax.transactions.itemized.2` through the Report API. The 2022 examples covered all accounts or one account using `parameters[connected_account]` instead of the account header. The embedded export section supplied only a documentation link (L778–819).
- The optional rollout examples checked active settings and a platform-defined country list, or tested whether active registration countries overlapped the supported list. Embedded components exposed `displayCountries` for registrations and `displayHeadOfficeCountries` for head office choices. The example list did not establish live country eligibility (L821–881).

> [!warning] Contradiction
> The concept’s general PaymentIntent `automatic_tax` instruction does not describe this guide’s custom Tax Calculation and transaction-recording workflow. The rollout comment mentioned Payment Intents, but the example created a Checkout Session (L604–632, L697–730, L852–857). Transfer instructions referred to a Payment Intent while the examples supplied `CHARGE_ID` as `source_transaction` (L198–207, L273–282, L358–367, L439–448, L520–529, L592–601, L714–723). The rollout diagram checked `head_office.address.country`, while the Ruby example checked `account.country` (L832–850). The guide did not establish that these country fields were interchangeable.

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-tax-for-platforms-2026-12-29|December 29, 2026 · Tax for software platforms]]

- [[raw/stripe-tax-tax-for-platforms-2026-11-07|tax/tax-for-platforms · 2026-11-07]]
