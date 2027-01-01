---
title: "Stripe — Revenue Recognition settings"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/revenue-settings"
raw_files:
  - "stripe-revenue-recognition-revenue-settings-2026-12-29.md"
  - "stripe-revenue-recognition-revenue-settings-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## December 29, 2026 · Revenue Recognition settings

Stripe Revenue Recognition leaves manual journal entries untranslated even when functional currency translation is enabled. These entries override existing journal entries.

- Functional currency translation applies to transactions on or after the chosen start date. Stripe does not translate during amortization. To avoid corrections after the start date, open closed accounting periods occurring after that date before making the change (L48–58).
- Long-term deferred revenue classification is enabled by default. The exclusions include usage-based billing credits allocated through credit grants, indefinite fulfillment obligations and transactions with service periods of 12 accounting periods or less (L88–100).

> [!warning] Contradiction
> The December 29 settings guide lists annual subscription line items as covered but excludes transactions lasting 12 accounting periods or less. It does not resolve the overlap for annual items spanning exactly 12 accounting periods (L90–100).
>
> The November 7 wiki chapter reports that the setup guide described recognition by the second as the default for simple Stripe Billing subscriptions. The December 29 settings guide still gives daily recognition as the general default (L19–28). It does not clarify whether those subscriptions have a different default.

On November 7, 2026, the functional currency section described transaction translation without addressing manual entries (L48–54), and the long-term classification exclusions listed usage-based billing credits generally (L92–96). On December 29, 2026, Stripe explicitly says manual entries override existing entries and remain untranslated (L48–58). The credit exclusion now specifies credits allocated through credit grants (L96–100). The revised wording does not establish how other usage-based credits are classified or when product behavior changed.

Evidence — [[raw/stripe-revenue-recognition-revenue-settings-2026-12-29|Revenue Recognition settings, December 29]] · Functional currency, L48–58, especially Manual journal entries, L52–54. Long-term deferred revenue, Settings and applicability, L88–100.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Dashboard guide described how Revenue Recognition settings affected recognition timing, journal entries, currency translation, liability classification and historical corrections. It stated that charts and reports reflected completed settings changes within 24 hours.

## Key takeaways and detail locators

- Accounting periods could close manually after monthly checks and adjustments or automatically. Reopening past periods allowed historical adjustments without current-period corrections. Businesses could also leave periods closed and make adjustments in the current period. (L13–17)
- Daily amortization was the default and excluded the last day. Alternatives included recognition by second, even monthly recognition excluding the last month, and monthly recognition with the first and last months prorated by second. Changing granularity affected all Revenue Recognition journal entries. (L19–30)
- With catch-up enabled, when service began before the booked date, revenue attributable to earlier periods was recognized entirely in the booking month. The booked date was invoice finalization or, for a standalone charge, its creation date or imported booked date. Toggling catch-up affected applicable journal entries. (L32–38)
- Recoveries from unpaid invoices, refund failures and resolved disputes were gains by default. Under the alternative schedule treatment, recovery before service ended reversed recorded bad debt, recognized prior-period revenue immediately in the current month and resumed recognition of remaining deferred revenue. For recovery after service ended, the guide said Stripe “reserves any recorded bad debt” and immediately recognizes all prior-period revenue in the current month. The change affected all recoveries in those categories. (L40–46)
- Multiple settlement currencies separated reports and charts by currency. Functional currency translation applied to transactions on or after the chosen start date, with no translation during amortization. The guide described third-party mid-market rates. In its invoice example, Stripe used the billing rate for revenue and the payment rate for the original settlement amount, booking the difference as a foreign exchange loss. (L48–54)
- Long-term deferred revenue classification was enabled by default. At invoice finalization, amounts expected within 12 accounting periods went to Deferred Revenue and later amounts went to Long-Term Deferred Revenue. Each period, amounts entering the 12-period window moved to Deferred Revenue, from which revenue was recognized as service was delivered. Disabling classification put all deferred amounts in Deferred Revenue. (L56–82)
- The applicability list included invoices and contract performance obligations extending beyond 12 accounting periods and annual or multi-year subscription line items. It also explicitly excluded transactions with service periods of 12 accounting periods or less, usage-based billing credits and indefinite fulfillment obligations. The guide did not explain how to reconcile the annual subscription wording with the 12-period exclusion. (L84–96)
- Discounts reduced reported revenue by default. Separate contra-revenue reporting showed gross revenue and discounts distinctly and applied to historical and current records by default. Refunds ordinarily offset revenue in the refund period. Separate refund reporting recognized revenue through that period, booked the refund to a separate contra-revenue account and cleared later deferred revenue. Changing refund reporting affected all periods. Both settings produced current-period corrections for affected closed periods. (L98–110)
- To avoid current-period corrections, the guide advised opening all accounting periods before changing amortization, catch-up, recovery, discount or refund treatment, and before disabling long-term classification or adjusting its historical periods. For functional currency translation, it directed readers to open closed periods occurring after the chosen start date. (L30, L38, L46, L54, L60, L104, L110)
- The Dashboard’s **View activity** option exposed settings logs showing who made a change and when. (L112–116)

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The settings guide and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-revenue-settings-2026-12-29|December 29, 2026 · Revenue Recognition settings]]

- [[raw/stripe-revenue-recognition-revenue-settings-2026-11-07|revenue-recognition/revenue-settings · 2026-11-07]]
