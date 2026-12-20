---
title: "Stripe Financial Connections Pre-Collected Consent"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/pre-collected-consent"
raw_files:
  - "stripe-financial-connections-pre-collected-consent-2026-11-07.md"
tags: [stripe, financial-connections, consent, preview]
---

## November 2026 Financial Connections pre-collected consent

This provider guide describes an invitation-only private preview that lets approved businesses display Stripe-issued Financial Connections consent in their own UI before launch. Access to the Consent APIs and use in live mode or sandboxes require Stripe approval and the applicable agreement.

Create the Consent on your server and send it and the client secret to the client. Display the complete, exact Stripe-issued text. Record `collectedAt` when the customer affirmatively accepts it, then launch Financial Connections with the Consent and acceptance time as evidence. Stripe evaluates `preCollectedConsent` on its server. When the evidence is missing or rejected, the flow continues and shows the Stripe-hosted consent pane.

If the session requires Stripe to collect an online Canadian ACSS/PAD mandate, Stripe rejects pre-collected consent and displays its consent pane with the PAD authorization. Businesses approved to collect ACSS mandates offline are exempt from that restriction. Stripe still evaluates their evidence.

## Related Pages

- [[stripe]]
- [[stripe-ach-direct-debit#Financial Connections Pre-Collected Consent (Stripe.js 9.17.0)]]
- [[stripe-react-native-sdk#0.80.0 Pre-Collected Consent and Inline Checkout]]
- [[source-stripe-financial-connections-fundamentals#November 2026 Financial Connections integration fundamentals]]

## Raw Sources

- [[raw/stripe-financial-connections-pre-collected-consent-2026-11-07|November 2026 capture]]
