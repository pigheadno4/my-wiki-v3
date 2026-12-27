---
title: "Stripe Terminal: Set Up Stripe Reader S700/S710"
type: source
date_ingested: 2026-04-23
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/stripe-reader-s700-s710"
raw_files:
  - "stripe-terminal-payments-setup-reader-stripe-reader-s700-s710-2026-11-07.md"
  - "stripe-terminal-setup-reader-s700-s710-2025.md"
tags: [stripe, terminal, in-person, card-reader, s700, s710, hardware, setup, wifi, ethernet, cellular]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/stripe-reader-s700-s710

The November 7, 2026 setup guide covered the Android-based S700 and S710 readers for countertop and handheld use, including integration options, power, network setup and automatic connection priorities.

- The April 2026 summary attributed 25 markets to the S700 and 16 to the S710. The November capture contained two consecutive lists of 25 and 39 markets. The second included HK and MX. Neither list identified its model, preview status or cellular eligibility (L8).

> [!warning] Contradiction
> The Terminal concept assigns the November list of 39 markets to the S710. The captured setup guide did not label either list by model, so it cannot establish that assignment or resolve the difference with the separate smart-reader overview (L8).

- Stripe recommended the server-driven integration using the Stripe API. It also listed JavaScript, iOS, Android and React Native SDKs. S710 minimum versions were iOS `v4.7.3`, Android `v3.8.0` and React Native `v0.0.1-beta.28` (L16–24).
- The reader communicated directly with Stripe. The guide listed internet, LAN and handoff for SDK connections. LAN communication required the reader and POS application to share a local network. The server-driven path used the internet (L14, L67).
- Stripe recommended 12W for the reader and warned that alternative adapters or cables might cause inadequate charging or invalidate the warranty. Automatic updates required leaving the reader plugged in and powered on. Power controls, settings access and screen timeout appear at L26–54.
- Attempting to join another Wi-Fi network disconnected the existing wireless connection, even before the new connection was established (L71).
- Ethernet required the separately sold 10/100 hub. The guide specified 27W for the hub, reader and attached peripherals. Connect the hub to the router and power before attaching the reader with the right-angle USB-C connector. Verify charging and the Ethernet status icon. The reader obtained an IP address through DHCP and attempted to contact Stripe when the network cable was plugged in (L75–91).
- Both models preferred Ethernet when docked with an Ethernet cable connected. A reader previously using Wi-Fi returned to it when undocked and used Wi-Fi when docked without Ethernet. On cellular-enabled S710 devices, Android managed priority in the order Ethernet, Wi-Fi, then cellular (L103–111).
- The guide linked to [Network transitions on cellular readers](https://docs.stripe.com/terminal/features/operate-offline/network-transitions.md) for payment and SDK effects. It did not establish payment continuity, offline behavior or SDK reconnection during a transition (L111).

## Stripe Terminal: Set Up Stripe Reader S700/S710

Setup guide for the Stripe Reader S700/S710 — Android-based smart readers for countertop and handheld use.

## Key Takeaways

### Country availability difference

- **S700**: 25 countries — all 23 GA Terminal countries + CZ, PL, JP (preview)
- **S710**: 16 countries — US, CA, GB, IE, SG, AU, NZ, FR, BE, AT, ES, SE, NO, PT, FI, MY

### Recommended integration

Server-driven integration (Stripe API directly, no Terminal SDK) is recommended for S700/S710. All 5 integration types are supported.

### S710 minimum SDK versions

| SDK | Minimum version |
| --- | --- |
| iOS | v4.7.3 |
| Android | v3.8.0 |
| React Native | v0.0.1-beta.28 |

### Network architecture

The S700/S710 is a **smart reader**: its firmware communicates directly with Stripe. Your POS app communicates with the reader via:
- **LAN** — using a Terminal SDK (reader must be on same local network as POS)
- **Internet** — using the server-driven integration

### Network priority (S710)

Ethernet → WiFi → Cellular (managed at Android level, no manual switching needed). Plugging in an Ethernet cable while on WiFi automatically switches to Ethernet; removing from dock reverts to WiFi.

### Ethernet hub setup

Ethernet requires an optional hub (sold separately in Dashboard):
- Provides 10/100 wired Ethernet + 2× USB-A ports (for barcode scanner, printer)
- Hub requires 27W power (use included S700/S710 adapter)
- Compatible with S700/S710 Dock for countertop deployments
- Reader obtains IP via DHCP

### Settings access

- Swipe right from left edge → tap **Settings** → admin passcode `07139`
- From settings: WiFi configuration, pairing code for device registration, language, theme, screen timeout

### Power

- Requires 12W minimum; Stripe adapters recommended (third-party may invalidate warranty)
- Battery: ~15 hours active use; leave plugged in when idle to receive automatic software updates
- Screen timeout: default 1 hour off charger (configurable in Appearance settings)

### Custom accessories

Mechanical design files (.STP) available under Terminal Design File License for custom mounts and accessories.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-stripe-reader-s700-s710-2026-11-07|terminal/payments/setup-reader/stripe-reader-s700-s710 · 2026-11-07]]

- [[stripe-terminal-setup-reader-s700-s710-2025]] — verbatim S700/S710 setup guide
