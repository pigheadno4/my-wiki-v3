---
title: "Stripe — Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-subscriptions]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/invoice-settings-parameters-checkout-sessions-payment-links-subscriptions"
raw_files:
  - "stripe-changelog-endive-2026-10-28-invoice-settings-parameters-checkout-sessions-payment-links-subscriptions-2026-12-29.md"
---

## December 29, 2026 · Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions

Stripe’s `2026-10-28.endive` release lets developers configure invoices for the resulting subscription when creating a Checkout Session or creating or updating a Payment Link. Set `account_tax_ids`, `custom_fields`, `description` and `footer` under `subscription_data.invoice_settings`, corresponding to the existing Subscriptions API settings.

- The REST API change also lists the fields on the Payment Link object. The documented Checkout Session operation is creation only.
- Check the current API version in Workbench. Upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` on requests without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.
- The language-specific SDK instructions describe a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-invoice-settings-parameters-checkout-sessions-payment-links-subscriptions-2026-12-29|Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions, December 29]] · What’s new, lines 7–9. Impact, lines 11–13. Changes, REST API and SDK tables, lines 15–63. Upgrade, lines 65–153.

## Related

[[stripe]] · [[stripe-subscriptions]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-invoice-settings-parameters-checkout-sessions-payment-links-subscriptions-2026-12-29|December 29, 2026 · Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions]]

