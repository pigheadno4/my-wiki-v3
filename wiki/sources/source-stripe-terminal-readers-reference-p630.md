---
title: "Stripe — Troubleshoot the Verifone P630"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/readers/reference/p630"
raw_files:
  - "stripe-terminal-readers-reference-p630-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 reference covered payment sounds, connectivity diagnostics, software updates and version checks for the Verifone P630 Android countertop reader (L5–L7, L15, L21–L28, L36–L56, L72–L80).

## Key takeaways and detail locators

- The guide listed general availability in the US and public preview in Austria, Belgium, Canada, the Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden and Switzerland. It listed private preview in France, Ireland, the United Kingdom, Singapore and Australia. Ordering a P630 or joining a preview required contacting [Sales](https://stripe.com/contact/sales) (L11–L13).

> [!warning] Contradiction
> The earlier Terminal hardware table listed the US in public preview and fewer preview markets. The November P630 reference listed US general availability and broader public and private previews (L11).

- The guide described internet or LAN connections through the Terminal SDK and listed JavaScript, iOS, Android, React Native and server-driven integrations. Stripe recommended the server-driven option for a POS running on a separate device without offline card payment collection (L17–L19).
- For tap, chip and swipe payments, one long beep indicated success and two short beeps indicated failure (L21–L28).
- Stripe recommended running diagnostics first. Swipe from the left edge, open **Settings**, enter the admin passcode (default **0-7-1-3-9**) and select **Diagnostics**. The menu showed DNS resolution, Stripe connectivity, Terminal events connectivity and, when connected over WiFi, frequency and signal strength (L36–L52).
- A failed Stripe connectivity test meant the reader could neither process payments nor receive software updates. The guide directed users to [network troubleshooting](https://docs.stripe.com/terminal/network-requirements.md#troubleshooting) (L50–L54). For connection problems, it advised checking WiFi settings and running diagnostics. A missed update alone indicated only a possible connectivity problem. Check for `Passed` on the Stripe connectivity test (L62–L68).
- For charging problems, the guide advised using the included charger. This instruction did not establish whether the P630 had a battery (L58–L60).
- Stripe managed automatic software updates for improvements and security. The reader restarted daily at midnight for PCI compliance. The guide advised leaving it powered and connected for automatic updates and rebooting it to check manually (L72–L76).
- **Diagnostics** showed version information for the reader application, firmware, configuration and key identifier (L78–L80).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-readers-reference-p630-2026-11-07|terminal/readers/reference/p630 · 2026-11-07]]
