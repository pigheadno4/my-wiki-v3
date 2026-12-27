---
title: "Stripe — Troubleshoot the Verifone M425"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/readers/reference/m425"
raw_files:
  - "stripe-terminal-readers-reference-m425-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 Terminal troubleshooting guide covered the Verifone M425 Android smart reader, its integration options, connectivity diagnostics and software maintenance. It listed public preview in the US and Canada and required contacting Sales to order the reader and join the preview (L9–L15, L32–L76).

## Key takeaways and detail locators

- The M425 supported countertop and handheld use. The guide listed JavaScript, iOS, Android and React Native SDKs and server-driven integrations. It described SDK connections over the internet, LAN or handoff mode (L11–L13).
- Stripe recommended a [server-driven integration](https://docs.stripe.com/terminal/payments/setup-integration.md?terminal-sdk-platform=server-driven) for a POS on a separate device without offline card collection. The offline collection link did not establish M425 offline eligibility (L15).
- Start with built-in diagnostics. Swipe inward from the left edge, open **Settings**, enter the admin passcode (default `0-7-1-3-9`) and select **Diagnostics**. The menu checked DNS resolution, Stripe connectivity and Terminal events connectivity. It also showed frequency and signal strength when connected over WiFi (L32–L48).
- A failed Stripe connectivity test prevented payment processing and software updates. Follow the [network troubleshooting steps](https://docs.stripe.com/terminal/network-requirements.md#troubleshooting). For connection problems, check WiFi settings. For stalled updates, verify that Stripe connectivity reads `Passed` and consult the router manual to reconfigure networking if using a router (L50–L66).
- If the reader would not turn on, check that it was using the included power supply (L54–L56).
- Stripe managed automatic software and security updates. The guide advised leaving the reader powered and connected for automatic updates and rebooting it to check manually. It documented a daily midnight restart for PCI compliance (L68–L72).
- **Diagnostics** displayed version information for the reader application, firmware, configuration and key identifier (L74–L76).

> [!warning] Contradiction
> The guide concerned the M425 (L5–L7), but its payment sound table explicitly named the UX700 (L17–L24). The table did not establish M425 beep patterns.

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-readers-reference-m425-2026-11-07|terminal/readers/reference/m425 · 2026-11-07]]
