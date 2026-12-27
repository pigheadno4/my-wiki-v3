---
title: "Stripe — App for Oracle Simphony"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/simphony/overview"
raw_files:
  - "stripe-use-stripe-apps-oracle-simphony-overview-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 overview described how restaurants using Oracle Simphony as their point-of-sale system could accept in-person payments through Stripe Terminal. Transactions linked directly to the restaurant’s Stripe account. The overview also covered the separate Pay at Table app (L7–L9, L30–L40).

## Key takeaways and detail locators

- Restaurants needed a Stripe account and a supported internet-connected reader. The main app supported Stripe Reader S700 and S710 and Verifone readers. A simulated reader was an option for testing only. Restaurants had to set up Terminal, then install and configure the main app (L11–L15).
- Listed features included sales, refunds, voids and reversals, customer information collection, incremental authorizations, payments in customers’ local currencies and tableside payments. The overview also listed payment acceptance during internet connectivity issues without specifying operating conditions (L17–L28).
- Restaurants installed Stripe Payments for Simphony Pay at Table separately as a Terminal App on Device. The overview listed S700 and S710 readers for this app. Servers could sign in, select their open checks and hand the reader to guests to pay, tip and receive a receipt (L30–L32).
- Pay at Table used Oracle’s STS Gen2 API to authenticate staff with their Simphony employee IDs, retrieve servers’ open checks and line items, and receive notifications of check and configuration changes (L34–L38).
- Once a guest initiated payment, the main Simphony app handled card payments by dip, tap or swipe, collected tips, captured signatures and emailed receipts (L40).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-simphony-overview-2026-11-07|use-stripe-apps/oracle/simphony/overview · 2026-11-07]]
