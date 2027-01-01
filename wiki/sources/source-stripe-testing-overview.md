---
title: "Stripe — Test your integration"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/testing/overview"
raw_files:
  - "stripe-testing-overview-2026-12-29.md"
  - "stripe-testing-overview-2026-11-07.md"
tags: [stripe, testing]
---

## December 29, 2026 · Test your integration

Before launch, test how your Stripe integration handles payments, errors and edge cases without moving money or processing payments through card networks. Use separate general sandboxes for local development and continuous integration to keep automated tests from affecting settings or data.

- Stripe documents up to five sandboxes. Existing integrations with continued access can use the legacy test mode sandbox if they depend on it or a required feature lacks general sandbox support (L13–L17).
- Use test cards with test API keys, method-specific values for non-card payments and test events from the Dashboard or Stripe CLI to check webhook endpoints (L21–L27).

On November 7, 2026, Stripe recommended general sandboxes for new integrations and directed readers to test mode for existing integrations that depended on it or when a required feature lacked general sandbox support (L15). On December 29, 2026, Stripe specified separate general sandboxes for local development and CI and limited its legacy test mode guidance to existing integrations that still have access under either condition (L15–L17). The five-sandbox limit, payment simulations and webhook checks were unchanged (November 7 L13, L19–L25, December 29 L13, L21–L27).

Evidence — [[raw/stripe-testing-overview-2026-12-29|Test your integration, December 29]] · Test environments (L13–L17), Test cards and simulated payments (L21–L23), Webhooks and events (L27)

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 overview described how to test a Stripe integration before launch. It covered isolated environments, simulated payments, errors, edge cases and webhook handling without moving money or processing simulated payments through card networks (L7–L9, L23–L25).

## Key takeaways and detail locators

- Stripe documented a limit of five sandboxes. Sandbox objects did not affect the live integration, and teams could invite external users without exposing live data. The Dashboard account picker and Stripe CLI provided access (L13).
- Stripe recommended general sandboxes for new integrations and separate sandboxes for local development and continuous integration to prevent automated tests from affecting settings or data. It recommended the test mode sandbox for existing integrations that depended on it or when a required feature lacked general sandbox support (L15).
- Test card numbers used with test API keys simulated successful payments, declines, disputes, refunds and 3D Secure authentication. Non-card methods such as ACH Direct Debit, SEPA and bank redirects had their own test values (L19–L21).
- Developers could send test events from the Dashboard or Stripe CLI to check how webhook endpoints handled notifications (L25).
- The overview linked to a [separate Apple Pay and Google Pay testing guide](https://docs.stripe.com/testing/wallets.md) for wallet verification (L33).

## Related

- [[stripe]]
- [[stripe-testing]]

## Raw Sources

- [[raw/stripe-testing-overview-2026-12-29|December 29, 2026 · Test your integration]]

- [[raw/stripe-testing-overview-2026-11-07|testing/overview · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-testing-wallets-2026-11-07|testing/wallets · 2026-11-07]] — Apple and Google wallet rendering tests for Payment Element, Express Checkout Element, Checkout Sessions and Payment Request Button
  - Payment Element `?ui=payment-element` (uncollected)
  - Express Checkout Element `?ui=express-checkout-element` (uncollected)
  - Checkout Sessions `?ui=embedded-page` (uncollected)
  - Payment Request Button `?ui=payment-request-button-element` (uncollected)
