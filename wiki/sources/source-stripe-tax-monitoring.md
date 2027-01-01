---
title: "Stripe — Tax registration threshold monitoring"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/monitoring"
raw_files:
  - "stripe-tax-monitoring-2026-12-29.md"
  - "stripe-tax-monitoring-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Monitor your obligations

Stripe Tax compares live-mode sales net of refunds against local registration thresholds to help businesses identify where they might need to register. Review potential obligations in the Dashboard and confirm each jurisdiction’s requirements before registering.

- Monitoring covers supported locations outside your home US state or country. It assumes destination taxation and your preset tax code. Eligible outside sales include invoices marked paid outside Stripe, invoice-linked Payment Records, Stripe Tax API transactions unless excluded, and imports. PaymentRecords reported for connected accounts don’t count toward platform thresholds. (L17–30, L56–72)
- Approaching emails cover monetary thresholds at 90% or more before exceedance, require no Stripe Tax opt-in and are limited to one per location. They stop after an exceeded email. Exceeded emails require opt-in and normally cover one location without an active registration recorded in Stripe at a time, prioritizing revenue share. Connected accounts can receive several locations together. If already registered with the authority, add your registration in the Dashboard. Emails aren’t real-time or guaranteed and don’t register the business or enable collection. (L163–198, L216–229)

> [!warning] Contradiction
> The guide allows up to seven days for transaction inclusion but also describes additions every 24 hours without explaining the difference (L21, L76). The Ireland example says country alone suffices yet marks the transaction “✓ Not attributed” (L116).

November 7, 2026 described exceeded-only alerts, a previous-year revenue requirement of 10,000 USD and delivery within one or two days subject to weekly batching (L169–176, L197–209). December 29, 2026 distinguishes approaching and exceeded emails, describes less than 10,000 USD over the past 12 months as a possible reason for no email and specifies at least seven days between emails of the same type (L165–174, L216–229). December consolidates previously inconsistent outside-sales descriptions, specifies invoice linkage for Payment Records, names v2 Account alongside v1 Customer for address attribution and adds Stripe MCP review (November L11, L47, L71–74, L126–144, L165, December L23–30, L58, L82–84, L118–140, L161). Both retain live-mode monitoring and merchant responsibility for confirming registration requirements (November L15–17, L50–51, December L17–19, L61–62).

Evidence — [[raw/stripe-tax-monitoring-2026-12-29|Monitor your obligations, December 29]] · L17–30 sales coverage, L40–72 Connect and exclusions, L74–116 attribution, L118–161 Dashboard review and downloads, L163–236 email eligibility and actions

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Stripe Tax monitored live-mode sales for potential tax registration obligations, attributed transactions to jurisdictions, handled Connect liability and alerted account owners. Merchants remained responsible for confirming whether registration was required in each jurisdiction.

## Key takeaways and detail locators

- Stripe compared sales net of refunds against local thresholds using the preset tax code, customer location and jurisdiction-specific periods. The documented windows covered the previous or current calendar year, the previous calendar year alone, the last four full quarters and the last 12 months. (L15–17, L154–161)
- The guide described monitoring primarily for Stripe-processed payments. Its opening identified off-Stripe invoices and Stripe Tax API transactions as the only outside payments included, while the exceptions section described coverage as Stripe-processed sales or imported transactions. It separately said all Stripe Tax API transactions were monitored by default and could be excluded in Tax settings. The guide did not reconcile these descriptions. (L11, L47, L163–165)
- Monitoring covered supported locations in live mode and excluded the merchant’s home US state or country. It assumed destination taxation and the preset tax code for all sales, treated tangible products and services alike, and could not distinguish wholesale from retail or marketplace from other sales. It excluded performance-location sales and monitoring for retail delivery fee, amusement tax and parking tax thresholds. Some US jurisdictions counted nontaxable sales, potentially requiring registration and a zero or information return. (L45–61)
- Refunds and invoice credit notes reduced sales and could reverse an exceeded status, typically within 24–48 hours. For partial refunds or credits, cumulative rounding left at least 0.01 USD in tax liability on the remaining amount. Earlier Dashboard notifications remained visible. (L21–27)
- Connected-account transactions counted toward connected accounts’ thresholds by default. If a platform chose liability in Connect settings, destination charges counted toward its thresholds with or without `on_behalf_of`, while separate charges and transfers counted only with `on_behalf_of`. Platform application fees and PaymentRecords reported on behalf of connected accounts were excluded from platform thresholds. The guide also described circumstances where a liable platform’s location could be undetermined. (L29–43, L52, L58–59)
- Monitoring attributed locations even when no tax was calculated. This process was separate from address validation for tax calculation. In priority order, it used a previously validated Stripe Tax address, Customer address, AVS postal code, card issuer country, country-specific payment method and finally customer IP address. Unresolved revenue was grouped globally or, where identifiable, under US unattributed revenue. (L63–79)
- US attribution required state information, which could be derived from a 5- or 9-digit postal code. Canadian country-only information counted toward the national threshold but no provincial threshold. A valid Canadian postal code could supply the missing subdivision. (L86–116)

> [!warning] Contradiction
> The guide allowed up to seven days for new transactions to enter monitoring (L19) but also described daily attribution and addition on a 24-hour cycle (L65). It did not explain how these timings fit together. The Ireland example said country alone was sufficient for all other supported countries but marked the result “✓ Not attributed” (L118–124).

- **Needs attention** covered exceeded thresholds, incomplete setup with an active registration and unsubmitted applications. **Collecting tax** required an active registration and complete setup. **Not collecting tax** could reflect an expired registration or no registration with a threshold below the limit or undetermined. **Issue** and **Registration in progress** distinguished an application problem from a submitted application being processed. (L126–144)
- The details view offered transaction downloads for the current threshold window only. The guide warned against using them for reporting and said historical threshold reports were unsupported. (L146–152)
- The introduction described alerts at 10,000 USD in yearly revenue. The detailed eligibility list specifically required 10,000 USD in the previous year, an exceeded threshold according to Stripe, Stripe Tax opt-in, enabled notifications, no active live-mode registration in that location and no threshold notification in the preceding seven days. (L167–169, L197–205)
- Account owners received email and Dashboard alerts. Email listed unregistered locations generating over 5% of revenue and counted unregistered locations generating less than 5% where a threshold had recently been exceeded. Exactly 5% was unspecified. Owners could select locations or regions or opt out entirely. (L169–185, L226–231)
- The guide described notification within one or two days of crossing a threshold. If Stripe had already sent an alert within seven days, it batched new status changes for delivery one week after the previous alert. (L207–224)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-monitoring-2026-12-29|December 29, 2026 · Monitor your obligations]]

- [[raw/stripe-tax-monitoring-2026-11-07|tax/monitoring · 2026-11-07]]
