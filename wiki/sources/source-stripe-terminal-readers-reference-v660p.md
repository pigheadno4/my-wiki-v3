---
title: "Stripe — Troubleshoot the Verifone V660p"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/readers/reference/v660p"
raw_files:
  - "stripe-terminal-readers-reference-v660p-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 Terminal reference covered payment sounds, on-device diagnostics, connectivity failures and software maintenance for the Android-based Verifone V660p countertop and handheld reader (L5–L15, L21–L28, L36–L80).

## Key takeaways and detail locators

- The guide listed public preview in Austria, Belgium, Canada, the Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden and Switzerland. It listed private preview in Australia, France, Ireland, Singapore and the United Kingdom. Stripe directed readers to Sales to order a device or join a preview (L9–L13).

> [!warning] Contradiction
> This reference and the November V660p setup guide listed US general availability (both L11). The November Verifone comparison (L11) and custom POS design guide (L903) listed US public preview. US availability remained unresolved.

- The guide listed JavaScript, iOS, Android and React Native SDK compatibility, with SDK connections over the internet, LAN or handoff. It also listed server-driven integration and recommended it for POS systems running on separate devices without offline card payment collection (L17–L19).
- For tap, chip and swipe payments, one long beep indicated success and two short beeps indicated failure (L21–L28).
- Stripe recommended running diagnostics first. Swipe in from the left edge, open **Settings**, enter the admin passcode (default **0-7-1-3-9**) and select **Diagnostics**. The menu showed DNS resolution, Stripe connectivity, Terminal events connectivity and, when connected over WiFi, frequency and signal strength (L36–L52).
- The guide warned that a failed Stripe connectivity test prevented payment processing and software updates. For connection problems, check WiFi settings and run diagnostics. For stalled updates, verify that Stripe connectivity shows `Passed`. If it fails, follow the network troubleshooting steps (L50–L54, L62–L70).
- If the reader would not charge, Stripe advised checking that it was using the included power supply (L58–L60).
- Stripe managed automatic software updates for improvements and security. The guide advised keeping the reader powered and connected for automatic updates and rebooting it to check manually. It documented a daily midnight restart for PCI compliance (L72–L76).
- **Diagnostics** showed version information for the reader application, firmware, configuration and key identifier (L78–L80).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-readers-reference-v660p-2026-11-07|terminal/readers/reference/v660p · 2026-11-07]]
