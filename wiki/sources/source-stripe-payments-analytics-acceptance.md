---
title: "Stripe — Acceptance analytics"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/analytics/acceptance"
raw_files:
  - "stripe-payments-analytics-acceptance-2026-12-29.md"
  - "stripe-payments-analytics-acceptance-2026-11-07.md"
tags: [stripe, payments-analytics]
---

## December 29, 2026 · Acceptance analytics

Use Stripe’s Acceptance Dashboard to compare payment success with network authorization and investigate failures across cards and local payment methods. Authorization does not establish capture.

- Payment success includes valid attempts submitted through Stripe, including failed 3DS authentication and blocks. Network authorization measures attempts reaching the card network and cannot be selected with a non-Stripe processor filter.
- Raw rates count retries individually. Deduplicated rates use the final outcome of grouped attempts and can temporarily fall for the past month while retries remain outstanding.
- Connect platforms need Platform controls to include Standard account data. Exploring chart query templates requires an active Stripe Sigma subscription.

> [!warning] Contradiction
> The authorization rate definition excludes blocks on the grounds that they precede issuer authorization. The failure report describes initial authorization without charging the card, and the blocked payments report identifies post-authorization Radar rules. The guide leaves their treatment in the network authorization calculation unresolved (lines 69, 209 and 242–243).

November 7, 2026 used the name Sigma and linked card testing and CVC verification under `disputes/prevention` (lines 151, 159, 187, 217 and 272). December 29, 2026 uses Stripe Sigma and routes those references through `risk/fraud` (lines 151, 159, 187, 194 and 245). The shorter Radar description retains the same setup guidance (November 7 line 223 and December 29 line 200). Neither capture indicates a change to rate calculations, processor restrictions or retry grouping (both captures, lines 54–79 and 99–119).

Evidence — [[raw/stripe-payments-analytics-acceptance-2026-12-29|Acceptance analytics, December 29]] · December 29, 2026 — Payment success rate and Authorization rate, lines 54–79. Raw rate and Deduplicated rate, lines 103–119. Failed payments report and Blocked payments report, lines 196–245.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Dashboard guide explains how to measure acceptance for cards and local payment methods. Payment success covers valid attempts submitted through Stripe, including failed 3DS authentication and blocks. Network authorization measures attempts reaching the card network. Authorization does not establish capture. The guide explains how retries affect both rates and how to investigate failures, declines and blocks.

## Key takeaways and detail locators

- **Payment success rate** — Divide charges authorized by the card network by unique payment attempts submitted through Stripe. Exclude invalid API calls. Include failed 3DS authentication, blocked payments, issuer declines and authorized payments.
- **Authorization rate** — Divide payments authorized by the issuer by unique attempts submitted to the card network for authorization. The stated denominator excludes invalid API calls, failed 3DS authentication and blocked payments. This rate is unavailable when the processor filter is set to a non-Stripe processor.

> [!WARNING]
> **Authorization rate** describes blocks as occurring before the authorization request reaches the issuer. **Before the payment is sent to the payment provider** also describes Stripe obtaining initial authorization without charging the card. **Blocked payments report** explicitly identifies post-authorization Radar blocks. The guide does not reconcile how those blocks enter the network authorization calculation.

- **Available data** — Card issuer authorization reserves funds. The authorized payment figures do not depend on whether the merchant ultimately captures the transaction.
- **Raw rate** and **Deduplicated rate** — Raw rates count retries individually. Deduplication uses the final outcome for attempts on the same Invoice. For a customer-configured Account or Customer, Stripe groups attempts for the same customer and amount close together in time. Otherwise it uses the same card number and amount close together in time. The guide gives no exact time window. Outstanding retries can temporarily lower either deduplicated rate for the past month. For Stripe Billing dunning, Stripe highlights the affected period using the business’s Billing settings.
- **Configure your data set**, **Specify the account type** and **Specify the currency** — Filters apply across the page. Stripe describes daily processing from 12:00 pm to 11:59 pm UTC and displays times in UTC. Organizations can select an account and change the display currency from its USD default. The currency filter selects payments made in that currency. Without that filter, the guide says payments appear in the default settlement currency.
- **Specify Connect** and **Specify the processor** — Platforms can include or exclude aggregated direct charges across connected accounts. Standard account data requires Platform controls. Depending on configuration, the processor filter can include multiple processors.
- **Transaction detail page** and **Key metrics report** — Expand a report to inspect underlying transactions or download all payments matching the filters. Access to chart query templates through Explore requires an active Sigma subscription. The key metrics report shows the selected rate, authorized payment count and authorized volume. Its default comparison uses the immediately preceding period of equal length.
- **Payments breakdown report**, **Local payment method (LPM) payments** and **Card payments** — Compare rates, counts, shares and volume. Local payment method pivots include method, buyer country and currency. Card country identifies the issuer’s country. The interaction type normally reflects what Stripe sent to the network, which can differ from the API input after optimization. For blocked attempts or attempts that never reach the network, it reflects the original intended value. Retry status identifies retried transactions separately from final-outcome deduplication.
- **Failed payments report**, **Issuer declines** and **Payment method provider declined** — Distinguish incomplete or failed authentication from issuer and local provider declines. Issuers often give generic responses, while local provider reasons and codes vary by method. For insufficient funds, the guide advises obtaining customer approval before retrying later. For a lost or stolen card, retries won’t succeed. Do not disclose the specific reason to the customer. Direct them to their issuer.
- **Blocked payments report** — The report separates configured Radar rules, post-authorization rules requiring issuer responses, default high-risk blocks, Adaptive Acceptance blocks for IC+ pricing users and other Stripe rules. Adaptive Acceptance can block certain attempts to help avoid network costs and penalties.
- **Acceptance analytics** — Estimated optimization effects are not guaranteed outcomes. Stripe says the calculation methodology can change without prior notice.

## Related

- [[stripe]]
- [[stripe-payments-analytics]]

## Raw Sources

- [[raw/stripe-payments-analytics-acceptance-2026-12-29|December 29, 2026 · Acceptance analytics]]

- [[raw/stripe-payments-analytics-acceptance-2026-11-07|payments/analytics/acceptance · 2026-11-07]]
