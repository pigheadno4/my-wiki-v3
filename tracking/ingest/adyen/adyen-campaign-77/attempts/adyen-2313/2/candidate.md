---
title: "Adyen · Standalone as a fallback"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/standalone/standalone-fallback"
raw_files:
  - "adyen/docs/point-of-sale/standalone/standalone-fallback/2026-12-27.md"
tags: [adyen, standalone-terminals, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to enable standalone fallback on integrated payment terminals so store staff can start payments directly on a terminal when a connection failure prevents the POS app from initiating a transaction (lines 17–21).

## Key takeaways

Fallback requires a Terminal API integration and a payment terminal with a built-in printer (lines 23–30). For cloud communications, fallback helps when internet access fails. For local communications, it helps when the local network fails. If only internet access fails and the local network still works, the POS app can reach the terminals and enabled offline payments make standalone fallback unnecessary (lines 42–48).

If the primary connection fails, the terminal tries cellular fallback. Cellular failover requires a terminal supporting 3G or 4G with an activated Adyen SIM, or a cellular router with 3G or 4G antennas. If cellular connectivity is unstable or unsupported, offline handling depends on enabling offline payments and using a supported payment method (lines 36–40).

Online issuer authorization is unavailable while offline. If the shopper’s PIN matches the PIN on the card’s EMV chip, the terminal asks the card to approve the payment. Alternatively, the terminal approves and stores the payment, then forwards it for authorization when connectivity returns (line 38).

Because the POS app and terminal are already integrated with Adyen, skip the standalone integration checklist. Follow the standalone setup instructions and configure offline payments for supported transactions when the terminal cannot reach Adyen. Once the terminal applies the configuration, staff can select Payment on screen or press Confirm on a terminal with a keypad (lines 52–57).

Adjust reconciliation to match standalone payments against sales and returns because the POS system does not receive them through its usual Terminal API flow. Configuring a unique merchant reference can help identify them (line 58).

> [!info] Scope and limitations
> Standalone fallback lets staff initiate payments directly on an enabled integrated terminal. The guide does not establish automatic payment initiation, universal offline acceptance or guaranteed subsequent issuer authorization. A matching offline PIN prompts a request for card approval and does not itself confirm approval (December 27, lines 19, 38–40 and 57).

## Related

- [[adyen]] · [[adyen-standalone-terminals]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/standalone/standalone-fallback/2026-12-27|December 27, 2026 snapshot]]
