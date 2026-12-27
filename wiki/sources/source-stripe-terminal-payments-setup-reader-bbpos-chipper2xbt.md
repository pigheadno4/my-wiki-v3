---
title: "Stripe — Terminal BBPOS Chipper 2X BT setup"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/bbpos-chipper2xbt"
raw_files:
  - "stripe-terminal-payments-setup-reader-bbpos-chipper2xbt-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 setup guide marked the BBPOS Chipper 2X BT as no longer supported and unavailable for purchase. It documented historical mobile SDK setup, power controls, status lights and recovery after software updates. The notice did not establish whether deployed readers continued to work.

## Key takeaways and detail locators

- The guide recommended that new Terminal users consult the [supported reader offerings](https://docs.stripe.com/terminal/payments/setup-reader.md). (L9–11)
- Before connecting the handheld reader, users were to set up an iOS, Android or React Native Terminal SDK integration and register a location. The guide documented Bluetooth Low Energy or Android-only USB connectivity. (L14–16)
- Pressing and releasing the power button turned the reader on. It shut down after five minutes without a connection. Holding the button until the light went out turned it off manually. (L22, L26, L37)
- After more than 30 seconds of inactivity, the connected reader entered standby and flashed blue every five seconds. It retained its iOS or Android connection and woke automatically when activity resumed. (L24)

> [!warning] Contradiction
> The power instructions said the reader shut down after 10 hours of inactivity (L26), while the status light table said it remained in standby indefinitely (L40). The guide did not reconcile these statements.

- Blue flashes every second indicated readiness to connect. Multicolored flashes indicated discovery through Bluetooth Proximity or Android-only USB. Steady blue indicated a connection. Alternating red and magenta indicated charging, while flashing red indicated a low battery. (L36–42)
- Rapid blue and orange flashes indicated that a software update had finished installing. The guide advised turning the reader off and on if it became unresponsive after completion. (L43)
- The guide specified the included cable or a micro USB cable for charging and estimated one full charge per day with typical use. (L28, L45–47)

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-bbpos-chipper2xbt-2026-11-07|terminal/payments/setup-reader/bbpos-chipper2xbt · 2026-11-07]]
