---
title: "Stripe — Multiple currencies with Stripe and NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/multiple-currencies"
raw_files:
  - "stripe-use-stripe-apps-netsuite-multiple-currencies-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite could automatically reconcile payments requiring currency conversion. It covered a single Stripe account with conversion to the settlement bank’s currency and multiple Stripe accounts attached to subsidiaries with separate settlement accounts for each supported currency (L7–L15).

## Key takeaways and detail locators

- The business had to create each payment currency in its NetSuite account before the payment could sync. The currency also had to be available to the individual NetSuite customer. A missing customer currency caused a sync failure (L19–L21, L44).
- An implementation partner could enable **Update customer currencies** in the Stripe app. The connector could add all available NetSuite currencies to customers it created or to existing customers it used. The guide recommended the first option for businesses using Billing or Invoicing with connector-created customers and multicurrency payments. Incorrect configuration could disrupt downstream syncing (L19–L36).
- NetSuite payments and refunds matched the Stripe payment currency. When settlement involved conversion, the deposit showed the converted amount (L40–L42, L75).
- The connector generally used Stripe’s exchange rate for payments and refunds, including both the `Credit Memo` and `Customer Refund` created for refunds and disputes. Invoices created through invoice automation used NetSuite’s rate because Stripe supplied none for those invoices (L48–L54).
- NetSuite required exchange rates relative to the subsidiary currency. The guide said NetSuite did not use Stripe’s rate under that limitation and suggested aligning the subsidiary currency with the integrated Stripe account’s settlement currency. It did not specify a fallback rate for mismatches (L56–L62).
- A synced payout created a NetSuite deposit. Where multiple bank accounts shared a currency, the business could select a default under **Settings** > **Account mapping** > **Bank deposit accounts** (L66–L68).

> [!warning] Contradiction
> The guide said the connector selected the deposit bank account by payout currency. Its example described 75 EUR deposited as 100 USD but associated the NetSuite deposit with a EUR bank account. The guide did not explain the discrepancy (L66–L75).

- Stripe converted multicurrency charges to the account’s base currency by default. Businesses could add bank accounts in supported currencies for additional settlement currencies. For a previously unused currency, the guide directed businesses to add a bank account in that currency and configure automated deposits under **Bank deposit accounts** (L79–L83).
- Stripe bundled conversion and processing fees by default. An implementation partner could enable **Payout fee details** to separate conversion fees onto a deposit line that could post to a distinct account. The feature changed the account’s `Balance Transaction` API response for `fee_details`. The guide advised checking the impact on other integrations before enabling it (L87–L91).

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-multiple-currencies-2026-11-07|use-stripe-apps/netsuite/multiple-currencies · 2026-11-07]]
