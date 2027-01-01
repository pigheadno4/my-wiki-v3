---
title: "Stripe — App for Aptos One (Payment Sidecar)"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/aptos/aptos-one/overview"
raw_files:
  - "stripe-use-stripe-apps-aptos-aptos-one-overview-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 overview described how retailers using Aptos One on Android or iOS could accept in-person payments through Stripe Terminal with the Payment Sidecar app. The app used the Stripe React Native SDK, and all transactions through the integration linked directly to the retailer’s Stripe account (L9–L11).

## Key takeaways and detail locators

- Retailers needed Aptos One Store Selling App (SSA) version 3.94.5 or later and a Stripe account with Terminal enabled (L15–L16).
- The guide called for an internet-connected Terminal device and specified that retailers register their reader in the Stripe Dashboard before installing and configuring the app. A simulated reader was an option for testing without physical hardware (L17–L18).
- The overview listed sales, linked and unlinked refunds, voids, wallet payments, buy now, pay later and QR code payments (L24–L27, L31–L33).
- It also listed declines, payment acceptance during internet connectivity issues, timeouts and reversals. It did not specify the connectivity conditions under which payments could be accepted or the outcomes of failed transactions (L28–L30).
- The overview described support for all Stripe Terminal readers and named Stripe Reader S700 and S710 and Verifone readers as examples (L35–L40).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-aptos-aptos-one-overview-2026-11-07|use-stripe-apps/aptos/aptos-one/overview · 2026-11-07]]
