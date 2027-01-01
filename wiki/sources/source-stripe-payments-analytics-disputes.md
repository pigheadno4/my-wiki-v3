---
title: "Stripe — Disputes analytics"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/analytics/disputes"
raw_files:
  - "stripe-payments-analytics-disputes-2026-11-07.md"
tags: [stripe, payments-analytics]
---

## Overview

The November 7, 2026 guide describes how to monitor dispute counts, monetary volume, rates and evidence outcomes in the Dashboard under **Payments** > **Analytics** > **Disputes**. Use the main **Disputes** page to respond. Reporting differs between cards and supported local payment methods. Both monthly reports retain selected filters but always group 12 months of data by dispute creation month.

## Key takeaways and detail locators

- **Disputes analytics** and **Select payment method mode** — Card mode includes subsequent disputes on the same charge and early fraud warnings (EFWs). It excludes inquiries, hidden disputes handled automatically by Stripe, Rapid Dispute Resolution (RDR) and prevented disputes. Local payment methods mode covers supported methods and omits EFWs, the fraud rate and the Smart disputes tab.
- **Key metrics** — Dispute count measures the number of disputes, while dispute volume measures their total monetary amount. Dispute rate is the percentage of accepted payments in the selected mode that led to disputes. Fraud rate is the percentage of accepted card payments identified as fraudulent.
- **Specify currency** and **Specify Connect** — Without a currency filter, payments appear in the default settlement currency. Applying a currency filter selects payments made in that currency. Metrics include connected-account charge activity by default, and the Connected accounts filter can exclude it. Platforms must enable platform controls to see standard connected-account data.
- **Specify rate calculation** — Metrics default to the date the customer created the dispute. This view helps track the financial impact of debits. Using the original payment date helps assess fraud strategies at the time of payment, but recent rates can appear low because customers may wait weeks to file disputes.
- **Specify early fraud warnings** and **How disputes affect you** — Card calculations include EFWs by default, with an option to exclude them. A confirmed fraud case replaces the warning with a dispute. Some warnings never lead to disputes, but warnings considered under Visa’s VAMP monitoring program can result in fines. Card network monitoring programs can impose additional monthly fines and fees until dispute or fraud levels fall.
- **Disputes breakdown report**, **Disputes reasons** and **Download data** — Compare counts, shares, volume and rates across mode-specific categories. The reason view highlights five categories, with **All reasons** available for the full list. Chart CSV downloads reflect selected filters or the defaults.
- **Monthly submission performance** and **Monthly disputes outcomes** — Both reports ignore date and metric configuration selections, retain filters and aggregate 12 months of data by dispute creation month. The submission report includes Smart Disputes challenges in both win and submission rates. Its card-only Smart disputes tab compares funds recovered from wins through manual and automated submissions.
- **Smart disputes** — Eligibility factors include dispute reason code, payment method, evidence availability and relevance, and cost. Stripe notifies the merchant by email and in the Dashboard when a dispute qualifies. If the merchant takes no action, Smart Disputes automatically submits the pre-filled evidence packet just before expiry. The merchant can instead counter manually or accept the dispute before the deadline.
- **Win rate** — The denominator includes challenges as soon as evidence is submitted and excludes unchallenged disputes. Stripe attributes wins to the dispute creation date. Pending decisions can depress recent rates because the issuer or payment method managing scheme may take 60–75 days to decide, depending on the card network.
- **Evidence submission rate** — Divide disputes with submitted evidence by all disputes created in the same month. Evidence submitted in a later month still counts toward the dispute creation month. The guide illustrates a 7–21 day challenge window in its example.
- **Monthly disputes outcomes** — The report groups disputes by their latest evidence submission status. `Needs response` covers open disputes neither challenged nor accepted. `Under review` means evidence was submitted and a decision is pending. `Won` means the issuer or managing scheme overturned the dispute in the merchant’s favor. `Lost` can mean the decision favored the cardholder or the merchant missed the challenge window. `Protected` refers to Stripe’s deprecated Chargeback Protection.
- **Monthly disputes outcomes** — The guide describes the report as based on payment count rather than payment volume. It also defines a **Dispute volume** tab showing the total monetary value of disputes by latest status.

## Related

- [[stripe]]
- [[stripe-payments-analytics]]

## Raw Sources

- [[raw/stripe-payments-analytics-disputes-2026-11-07|payments/analytics/disputes · 2026-11-07]]
