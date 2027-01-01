---
title: "Stripe — Stripe Tax for Campfire"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-tax]
canonical_url: "https://docs.stripe.com/use-stripe-apps/campfire"
raw_files:
  - "stripe-use-stripe-apps-campfire-2026-12-29.md"
---

## December 29, 2026 · Stripe Tax for Campfire

The December 29, 2026 private-preview guide describes how Stripe Tax calculates tax on each line when you create or update a Campfire invoice. Sending the invoice or receiving even a partial payment records a tax transaction, and later payments on that invoice do not count as additional sales.

- Request preview access before connecting. You need access, a Stripe role that permits writing tax transactions and managing Dashboard API keys, Stripe Tax configured with your business address and registrations, and the Campfire IT Admin or Super Admin role.
- Select Campfire under Tax connectors in Stripe, authorize the workspace in Campfire, verify the Stripe account and select **Create connection**. Multiple workspaces can share a Stripe account, but each workspace can have only one active Stripe Tax connection. Connecting does not import existing invoices.
- Use whole quantities on every line. A fractional quantity blocks calculation for the entire invoice or credit memo. Stripe Tax uses the invoice shipping address, falls back to billing if shipping is missing or unreadable, and cannot calculate invoice tax if neither is usable.
- Enter a `txcd_` ID in **Stripe Product Tax Code**. Campfire copies product codes and customer exemption settings to the invoice, where you can override them. Missing or unsupported codes on taxable lines silently fall back to the preset tax code. Products marked non-taxable in Campfire incur no tax. Prices are tax-exclusive. Review each line’s tax before sending.
- Applying a credit memo reduces the taxable amount only for matching products in the invoice’s tax transaction. Excess credit cannot transfer between products, and Stripe Tax ignores credit memos in a different currency from the invoice.

Evidence — [[raw/stripe-use-stripe-apps-campfire-2026-12-29|Stripe Tax for Campfire, December 29]] · December 29, 2026 capture, L7–15 and L25–29 for transaction timing, preview requests, monitoring and reporting, L31–46 for permissions, connection and invoice review, L48–56 for product codes and exemptions, L58–72 for calculation, credit allocation and address formatting, and L74–79 for connection, import, quantity and currency limits.

## Related

[[stripe]] · [[stripe-tax]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-campfire-2026-12-29|December 29, 2026 · Stripe Tax for Campfire]]

