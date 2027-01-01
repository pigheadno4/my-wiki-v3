---
title: "Stripe — Verifone UX700 troubleshooting and reader software"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/readers/reference/ux700"
raw_files:
  - "stripe-terminal-readers-reference-ux700-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 reference covered the Verifone UX700 Android countertop reader, its payment sounds, connectivity diagnostics, software updates and daily restart for PCI compliance (L15–L28, L36–L56, L66–L80).

## Key takeaways and detail locators

- The guide listed US general availability and public preview in Austria, Belgium, Canada, the Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden and Switzerland. It listed private preview in France, Ireland, the United Kingdom and Australia. Joining either preview required contacting [Sales](https://stripe.com/contact/sales) (L9–L13).

> [!warning] Contradiction
> The earlier Terminal hardware table listed the US in public preview and limited private preview to the United Kingdom and Ireland. The November reference listed US general availability and broader public and private previews. Its omission of Singapore did not establish exclusion (L9–L13).

- The guide described SDK connections over the internet or LAN and listed JavaScript, iOS, Android, React Native and server-driven integrations. Stripe recommended server-driven integration for POS systems running on separate devices without offline card payment collection (L17–L19).
- For tap, chip and swipe payments, one long beep indicated success and two short beeps indicated failure (L21–L28).
- Stripe recommended running diagnostics first. Swipe from the left edge, open **Settings**, enter the admin passcode and select **Diagnostics**. The menu checked DNS resolution, Stripe connectivity and Terminal events connectivity. On WiFi it also showed frequency and signal strength (L36–L52).
- A failed Stripe connectivity test prevented payment processing and software updates. A missed update alone indicated only a possible connection problem. The guide advised checking for `Passed` and following [network troubleshooting](https://docs.stripe.com/terminal/network-requirements.md#troubleshooting) if the test failed (L50–L54, L66–L70).
- For power problems, the guide advised using the included power supply. For connection problems, it advised checking WiFi settings and running Stripe connectivity diagnostics (L58–L64).
- Stripe managed automatic software updates for improvements and security. The guide advised leaving the reader powered and connected for automatic updates and rebooting it to check manually. It documented a daily midnight restart for PCI compliance (L72–L76).
- **Diagnostics** showed version information for the reader application, firmware, configuration and key identifier (L78–L80).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-readers-reference-ux700-2026-11-07|terminal/readers/reference/ux700 · 2026-11-07]]
