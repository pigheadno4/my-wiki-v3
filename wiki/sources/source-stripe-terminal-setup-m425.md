---
title: "Stripe Terminal: Set Up Verifone M425"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/m425"
raw_files:
  - "stripe-terminal-payments-setup-reader-m425-2026-11-07.md"
  - "stripe-terminal-setup-m425-2025.md"
tags: [stripe, terminal, in-person, card-reader, verifone, m425, hardware, setup, ethernet, preview]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/m425

The November 7, 2026 setup guide described the Verifone M425 as an Android countertop smart reader in public preview in the US and Canada. Joining the preview required contacting Sales to order the reader. The guide covered power, registration, network connections and hardware support (L9–19, L21–55, L91–109).

- The guide listed JavaScript, iOS, Android and React Native SDK compatibility and recommended the server-driven integration using the Stripe API. The introduction described SDK connections over the internet or LAN. The detailed instructions paired the SDK with LAN and server-driven communication with the internet. The reader software communicated directly with Stripe. LAN connections required the reader and POS application to share a local network (L11–19, L45–47).
- The M425 required 100–240 V AC through the rear USB-C port, supplied dongle and power adapter. Stripe recommended Verifone adapters and cables because alternatives could cause failures and invalidate the warranty. Holding the rear-left power button for about two seconds turned the reader on and five seconds turned it off (L23–25).
- Swiping right from the left edge and opening **Settings** with admin PIN `07139` allowed WiFi configuration and pairing-code generation for device registration (L32).
- Attempting to join another WiFi network disconnected the existing wireless connection. Wired 10/100 Ethernet required the Orange Dongle. The guide specified no network priority (L49–55).
- **Appearance** allowed theme changes. A language change could require a restart (L76–89).
- The specifications listed Android 13, a 3.5-inch IPS touchscreen, WiFi and dongle-based Ethernet. The audio jack was supported. The front camera and microphone were present but unsupported. The security entry listed end-to-end encryption and P2PE capability and linked to the [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-30522) (L95–109).

> [!warning] Contradiction
> The earlier summary attributed the light default theme to the M425, but the guide explicitly named the P630 (L62). The M425 default remained undetermined. The earlier source and concept also ruled out private previews elsewhere and described the M425 as battery-free. The November guide established US and Canadian public preview and AC power requirements without establishing either exclusion (L9, L23, L95–109).

## Stripe Terminal: Set Up Verifone M425

Setup guide for the Verifone M425 — mains-powered Android sPOS, tablet form factor, US/CA public preview only.

## Key Takeaways

### Availability

Public preview US/CA **only**. No private preview in any other country. Contact Sales to order.

### Integration support

All 5 integrations (JS, iOS, Android, React Native, server-driven). Server-driven recommended.

### Power

- USB-C cable into back of reader, connected via dongle + power adapter
- 100-240V AC power
- **Power button is on the back left side** of the reader
- Power on: hold 2 seconds; power off: hold 5 seconds
- No battery — mains-powered only; Verifone adapter recommended

### Settings access

Swipe right from left edge → **Settings** → admin PIN `07139`.

### Ethernet

Via **Orange Dongle** (same accessory name as P630); 10/100.

### Network priority

No explicit priority stated in source — does not specify whether WiFi or Ethernet takes precedence.

### Default UI theme

Light. Configurable via Appearance settings.

### Source error noted

The "Change the UI appearance" section header in the Stripe source doc says "By default, the UI of the **P630** reader uses a light theme" — this is a copy-paste error in Stripe's docs; should read M425. Content is otherwise accurate for M425.

### Language

Configurable in settings; may require device restart.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-m425-2026-11-07|terminal/payments/setup-reader/m425 · 2026-11-07]]

- [[stripe-terminal-setup-m425-2025]] — verbatim Verifone M425 setup guide
