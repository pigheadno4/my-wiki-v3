---
title: "Stripe — Open banking support"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/open-banking"
raw_files:
  - "stripe-open-banking-2026-11-07.md"
tags: [stripe, payment-methods]
---

## Overview

The November 7, 2026 overview describes Stripe’s support for PSD2 open banking, which allows authorized third-party providers to access payment accounts with the user’s consent. It distinguishes account information access from funds checks and payment initiation. Stripe states EU and UK availability for Payments and Issuing Accounts and provides separate regional documentation for FinancialAccounts-based products.

## Key takeaways and detail locators

- **Access model** (Open banking support, L7–11). Under the second EU Payment Services Directive (PSD2), payment account providers must create interfaces that allow authorized third-party providers to access user accounts with the user’s consent.
- **Provider permissions** (Open banking support, L13–15). Account Information Service Providers (AISPs) can view accounts, balances and transactions. Payment Initiation Service Providers (PISPs) can check for sufficient funds before payment completion and initiate payments from a user’s payment account.
- **Payments and Issuing Accounts** (Open banking for Payments and Issuing Accounts, L17–31). Stripe states that open banking is available in the EU and UK and links to the [EU v1 API documentation](https://developer.api-v1-eu.stripeopenbanking.com/) and [UK v1 API documentation](https://developer.api-v1-uk.stripeopenbanking.com/).
- **FinancialAccounts-based products** (Open banking on FinancialAccounts, L33–43). Stripe links to the [EU v2 API documentation](https://developer.api-v2-eu.stripeopenbanking.com/) and [UK sandbox documentation](https://developer.sandbox.stripeopenbanking.com/). The UK sandbox link does not establish production availability.
- **Performance reporting and inquiries** (Open banking for Payments and Issuing Accounts and Open banking on FinancialAccounts, EU and UK subsections). Stripe says it updates the regional API availability and performance metrics quarterly for the preceding quarter. Both product groups link to the same [EU metrics](https://docs.stripecdn.com/99b225e895a0ccc1a697164ff9f9a2ed607ecbe2199abb6c377777559db7b7cf.pdf) and [UK metrics](https://docs.stripecdn.com/4d9bef281dafe6a828824cea8ee342f5eced895792ee14cf9eeab732c20a4db9.pdf). The closing contact for Open Banking API inquiries is [open-banking@stripe.com](mailto:open-banking@stripe.com).

## Related

- [[stripe]]
- [[stripe-payment-methods]]

## Raw Sources

- [[raw/stripe-open-banking-2026-11-07|open-banking · 2026-11-07]]
