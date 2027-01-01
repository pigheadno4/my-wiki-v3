---
title: "Stripe — Open banking support"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/open-banking"
raw_files:
  - "stripe-open-banking-2026-12-29.md"
  - "stripe-open-banking-2026-11-07.md"
tags: [stripe, payment-methods]
---

## December 29, 2026 · Open banking support

Choose Stripe’s open banking documentation by account product and region. Under PSD2, authorized third-party providers need the user’s consent to access payment accounts.

- Account Information Service Providers (AISPs) can view accounts, balances and transactions. Payment Initiation Service Providers (PISPs) can check for sufficient funds before payment completion and initiate payments from the user’s account.
- Stripe describes EU and UK support for Payments and Issuing Accounts and links to regional v1 documentation. For `FinancialAccounts`-based products, it links to EU v2 documentation and a UK sandbox. The sandbox link does not establish UK production availability.

On November 7, 2026 (L25, L31, L39, L45), both product groups linked to the same pair of regional metrics PDFs. On December 29, 2026 (L25, L31, L39, L45), Stripe replaced both PDF links and reworded the description. The reports still cover the previous quarter and are updated quarterly. Access permissions and regional API documentation routes stayed the same (both captures L7–23, L29, L37, L43).

Evidence — [[raw/stripe-open-banking-2026-12-29|Open banking support, December 29]] · L7–15 for consent and provider permissions, L17–31 for Payments and Issuing Accounts, L33–45 for `FinancialAccounts`, L47 for API inquiries.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-open-banking-2026-12-29|December 29, 2026 · Open banking support]]

- [[raw/stripe-open-banking-2026-11-07|open-banking · 2026-11-07]]
