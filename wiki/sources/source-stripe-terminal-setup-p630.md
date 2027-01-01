---
title: "Stripe Terminal: Set Up Verifone P630"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/p630"
raw_files:
  - "stripe-terminal-payments-setup-reader-p630-2026-11-07.md"
  - "stripe-terminal-setup-p630-2025.md"
tags: [stripe, terminal, in-person, card-reader, verifone, p630, hardware, setup, ethernet, preview]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/p630

The November 7, 2026 setup guide described the Verifone P630 Android countertop reader, US general availability, regional previews, ordering requirements, POS connections and hardware limitations.

- The guide listed general availability in the US and public preview in Austria, Belgium, Canada, Czech Republic, Denmark, Finland, Italy, Luxembourg, the Netherlands, New Zealand, Norway, Poland, Portugal, Spain, Sweden and Switzerland. Private preview covered France, Ireland, the United Kingdom, Singapore and Australia. Ordering a reader or joining a preview required contacting [Sales](https://stripe.com/contact/sales). (L11–13)
- The guide listed JavaScript, iOS, Android and React Native SDKs and recommended the [server-driven integration](https://docs.stripe.com/terminal/payments/setup-integration.md?terminal-sdk-platform=server-driven), which used the Stripe API. The introduction described SDK connectivity over the internet or LAN. The network instructions described a LAN connection for the SDK, requiring the POS and reader to share a local network, and an internet connection for server-driven POS communication. (L15–23, L47–49)
- The reader communicated directly with Stripe over WiFi or Ethernet. Wired 10/100 Ethernet required the Orange Dongle. Attempting to join another WiFi network disconnected the existing wireless connection. The guide specified a preference for WiFi when possible, without establishing the earlier summary’s automatic switching sequence or a comparison with other readers. (L47–64, L114)
- The power instructions specified the rear connector, supplied dongle and power adapter, and stated a requirement of `110-240W`. Stripe recommended Verifone adapters and cables and warned that alternatives could cause failures or invalidate the warranty. The settings screen’s battery status wording and the specification table leave the earlier no-battery claim unresolved. (L27, L34, L105–117)
- The specifications listed Android 13, a 3.5-inch touchscreen and a downward barcode scanner that was present but unsupported. The security row listed end-to-end encryption and P2PE capability and linked to the [PCI device listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-80103). (L109–117)

> [!warning] Contradiction
> The earlier source and Terminal hardware table listed US public preview and a narrower preview footprint. The November guide listed US general availability and the expanded previews above (L11–13). The April 24 guide’s “Connect the reader to the internet” section mentioned cellular data despite the earlier hardware discrepancy. November’s connection instructions and interface table agreed on WiFi and Ethernet (L47, L114). Cellular support remained unconfirmed.

## Stripe Terminal: Set Up Verifone P630

Setup guide for the Verifone P630 — mains-powered Android sPOS, 3.5" screen, in preview.

## Key Takeaways

### Availability

Public preview US/CA; private preview GB/IE/SG. Contact Sales to order.

### Integration support

All 5 integrations (JS, iOS, Android, React Native, server-driven). Server-driven recommended.

### Power

- Power cable connects to back of reader (remove back cover to access connection point)
- Requires 110-240W; Verifone adapter recommended (third-party may invalidate warranty)
- No battery

### Settings access

Swipe right from left edge → **Settings** → admin PIN `07139`.

### Network connectivity

Source states: "WiFi or cellular data" — however, the hardware spec table shows cellular = "–". The cellular reference may indicate an undocumented dongle-based option or a documentation error.

> [!info] Evolving — "Cellular data" mentioned in P630 setup source but cellular listed as "–" in hardware spec table. Treat cellular as uncertain/unconfirmed for P630.

### Ethernet

Via **Orange Dongle** accessory (named accessory, 10/100).

### Network priority

**WiFi first** — unlike all other Verifone/smart readers which prioritize Ethernet. P630 only switches to Ethernet when Ethernet is connected; switches back to WiFi if disconnected.

### Default UI theme

Light. Configurable via Appearance settings.

### Custom mounting

P630 can be mounted to a wall or flat surface (with or without a mounting plate). No other Verifone reader has this feature documented.

### Language

Configurable in settings; may require device restart.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-p630-2026-11-07|terminal/payments/setup-reader/p630 · 2026-11-07]]

- [[stripe-terminal-setup-p630-2025]] — verbatim Verifone P630 setup guide
