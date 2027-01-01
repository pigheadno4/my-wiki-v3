---
title: "Stripe — Stripe Tax for Rillet"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-tax]
canonical_url: "https://docs.stripe.com/use-stripe-apps/rillet"
raw_files:
  - "stripe-use-stripe-apps-rillet-2026-12-29.md"
---

## December 29, 2026 · Stripe Tax for Rillet

The December 29, 2026 private preview guide explains how to connect a Rillet organization to Stripe Tax. Stripe Tax calculates and adds tax to each line item when you create or update a Rillet invoice and records a tax transaction only after full payment in Rillet.

- Obtain preview access, Dashboard permissions to write tax transactions and create API keys, and Rillet Organization settings access to create an API key and webhook. Configure your origin address and tax registrations and give each invoiced customer a shipping or billing address.
- Test in matching Stripe and Rillet sandboxes first. Configure sandbox tax settings separately. Use a writable Rillet API key and the setup-specific Dashboard webhook URL. The Dashboard checks only that a key was entered. Restarting setup generates a new URL.
- Assign supported, active Stripe tax codes through a Rillet product custom field. Missing, unknown, unsupported or deactivated codes silently fall back to your default. Stripe Tax accepts EU VAT registration numbers and treats generic VAT numbers as country-specific VAT numbers only for customers in the UK, Switzerland and Norway. It calculates without rejected IDs.
- Stripe Tax uses the invoice shipping address, then billing, and skips invoices with neither. It adds tax to exclusive prices using invoice-date rates and registrations, except that invoices dated more than 31 days ago or before Stripe Tax activation use current rates and configuration.
- Refresh and confirm tax appears before sending or paying. Invoices with more than 100 line items are unsupported, and there is no backfill for invoices predating connection. Check the Dashboard Connectors page for processing errors.

Evidence — [[raw/stripe-use-stripe-apps-rillet-2026-12-29|Stripe Tax for Rillet, December 29]] · L5–29 cover private preview access and purpose. L31–64 cover prerequisites, environment matching, key permissions and webhook setup. L66–83 cover product codes and customer tax IDs. L85–99 cover calculation, payment and the refresh warning. L101–111 cover sandbox testing. L113–120 cover error states and resolution. L122–129 cover invoice limits and backfill.

## Related

[[stripe]] · [[stripe-tax]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-rillet-2026-12-29|December 29, 2026 · Stripe Tax for Rillet]]

