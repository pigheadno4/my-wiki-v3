---
title: "Stripe — Reader T600 accessories"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/stripe-reader-t600/accessories"
raw_files:
  - "stripe-terminal-payments-stripe-reader-t600-accessories-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 guide covered Stripe Reader T600 accessories for development, Ethernet and USB peripheral connections, power and vertical mounting. Its availability banner listed 37 markets (L8).

## Key takeaways and detail locators

- The T600 relied on USB Power Delivery and had no battery for supplemental power. Some laptops could not supply enough power. The included devkit T-bridge let developers connect an AC adapter to **PD Input** and a development computer to **PC/Mac** for reader communication. A powered USB hub could serve the same development purpose (L11–16).
- The Reader Hub provided 10/100M Ethernet and two USB-A ports that activated when the T600 was connected. It connected peripherals directly to the reader, typically for Apps on Devices development, without connecting them to the POS. Stripe warned that alternative hubs could cause unreliable reader communication (L20–22).
- The two USB-A ports supported **one accessory in total**. High-power accessories such as printers required their own power source. The hub might lack the charging protocol a device needed (L26).
- The hub supplied power through a built-in six-foot USB-C cable. Stripe recommended the T600’s supplied adapter for full power. The reader included a region-specific AC-to-USB-C adapter and a USB-C cable. The guide illustrated US, UK, EU and AU adapters and directed readers to the Dashboard for replacements or extras (L24, L36–62).
- For vertical mounting, removing the four screws securing the countertop base exposed a 75 × 75 mm VESA mounting pattern. The guide described any stand matching that pattern as compatible (L64–66).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-payments-stripe-reader-t600-accessories-2026-11-07|terminal/payments/stripe-reader-t600/accessories · 2026-11-07]]
