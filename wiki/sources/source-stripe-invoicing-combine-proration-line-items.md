---
title: "Stripe — Combine proration line items"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-subscriptions-prorations]
canonical_url: "https://docs.stripe.com/invoicing/combine-proration-line-items"
raw_files:
  - "stripe-invoicing-combine-proration-line-items-2026-12-29.md"
---

## December 29, 2026 · Combine proration line items

Stripe’s December 29, 2026 private preview guide describes how to display a proration credit and debit as one invoice line for each change to a flexible-mode subscription item. The line describes the change and shows the sum of the two amounts without changing billing or underlying API resources.

- Request preview access by email. The feature may change during development. The account-wide Dashboard setting is off by default and requires no API integration changes.
- Only changes made after enablement qualify. Earlier pending prorations remain separate. Switching the setting on or off leaves existing invoices unchanged.
- Dashboard users and customers on the Hosted Invoice Page can expand the combined line. Invoice PDFs and emails show only the combined line. The API retains separate credit and debit lines with their own amounts, taxes and discounts.
- To test in a sandbox, enable the setting, create a flexible-mode subscription, change an item’s quantity or price mid-period and inspect the resulting invoice.

Evidence — [[raw/stripe-invoicing-combine-proration-line-items-2026-12-29|Combine proration line items, December 29]] · December 29, 2026, lines 9–19 for preview access and eligibility, 29–48 for grouping and the seat-change example, 50–66 for API resources and display channels, 68–78 for Dashboard setup and timing, 80–88 for sandbox testing and limitations.

## Related

[[stripe]] · [[stripe-subscriptions-prorations]]

## Raw Sources

- [[raw/stripe-invoicing-combine-proration-line-items-2026-12-29|December 29, 2026 · Combine proration line items]]

