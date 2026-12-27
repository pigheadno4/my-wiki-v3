---
title: "Stripe Terminal: Set Up BBPOS WisePOS E"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/bbpos-wisepos-e"
raw_files:
  - "stripe-terminal-payments-setup-reader-bbpos-wisepos-e-2026-11-07.md"
  - "stripe-terminal-setup-wisepos-e-2025.md"
tags: [stripe, terminal, in-person, card-reader, wisepos-e, hardware, setup, wifi, ethernet]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/bbpos-wisepos-e

The November 7, 2026 setup guide covered the BBPOS WisePOS E countertop reader, including power, settings, network connections, integration options and device specifications. It gave differing battery estimates for countertop deployment and active use.

- The availability banner listed 24 markets, including SG and PL. It gave PL no preview label and omitted HK, MX and JP. The banner alone established neither a change in Poland’s preview status nor deployment eligibility outside the list (L8).
- The guide listed JavaScript, iOS, Android and React Native SDKs and recommended the server-driven integration using the Stripe API. The reader communicated directly with Stripe. The POS application communicated with the reader over the same local network for LAN-based SDK use or over the internet for server-driven use (L10–20, L63–65).
- Stripe advised keeping readers dry. After liquid ingress, it recommended stopping use and allowing the reader to dry thoroughly before reuse or charging. Replacement was required if the dried device failed to operate or charge properly (L22).
- Some readers shipped from January 2026 onward had a pre-installed battery, as indicated by the box leaflet. The guide covered battery installation, charging and power controls and instructed users to leave idle readers plugged in and powered on for automatic updates (L26–35).

> [!warning] Contradiction
> The April 24 and November 7, 2026 setup instructions estimated about eight hours on a full charge in countertop deployment without specifying active use. The earlier summary labeled this as active use. The November specifications instead estimated 12 hours of active use, 250 hours on standby and 2.75 hours to charge. Battery life depended on settings and deployed features. The guide did not reconcile the estimates (April, Turn the reader on and off, and November L33, L144–152).

- Attempting to join another Wi-Fi network disconnected the existing wireless connection. Ethernet required the separately sold 10/100 dock with at least 5V-2A (10W) power. The reader used DHCP and attempted communication with Stripe when the network cable was connected (L69–91).
- A dock with Ethernet connected took priority over Wi-Fi. Undocking restored the configured Wi-Fi connection. A dock without an Ethernet cable used Wi-Fi, and Wi-Fi management remained available while docked (L94–98).
- Settings access and registration codes are covered at L37–48, the default one-hour screen timeout off power at L50–52, the default dark theme and appearance controls at L100–121, and language selection at L132–134. Downloading mechanical design files required prior review and acceptance of the Terminal Design File License Agreement (L136–140).
- The specifications listed Android 9, a 5-inch touchscreen, Wi-Fi and optional-dock Ethernet. The security row listed end-to-end encryption, P2PE readiness and mail order telephone order (MO/TO) P2PE, with a [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-90102). These specifications did not establish payment-mode eligibility or P2PE activation (L142–163).

## Stripe Terminal: Set Up BBPOS WisePOS E

Setup guide for the BBPOS WisePOS E — Android-based smart countertop reader.

## Key Takeaways

### Country availability

24 countries: all 23 GA Terminal countries + PL (preview). **No JP** (unlike S700 which includes JP preview).

### Integration support

All 5 integrations supported (JavaScript, iOS, Android, React Native, server-driven). Server-driven recommended.

### Battery

- ~8 hours active use (vs S700's ~15 hours)
- User-removable/installable battery; units shipped Jan 2026 or later may have pre-installed battery
- Leave plugged in when idle for automatic software updates

### Settings access

Swipe right from left edge → tap **Settings** → admin passcode `07139` (same as S700/S710).

### Default UI theme

**Dark** (vs S700/S710 which defaults to light). Configurable via Appearance settings.

### Network architecture

Same smart reader architecture as S700/S710: firmware talks directly to Stripe; POS app connects via LAN (Terminal SDK) or internet (server-driven).

### Network priority

Ethernet → WiFi (no cellular — WisePOS E does not have cellular connectivity).

### Ethernet dock

Optional dock (sold separately; 10/100 Ethernet port, rubber feet):
- Minimum power: 5V-2A (10W)
- Ships with wall plug to USB-C cable AND USB-A to USB-C cable (for own USB-A adapter)
- DHCP; switches to Ethernet automatically when docked; reverts to WiFi when undocked

### Screen timeout

Default 1 hour off charger (same as S700/S710). Configurable via Appearance settings.

### Custom accessories

Mechanical design files (.STP) available under Terminal Design File License.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-bbpos-wisepos-e-2026-11-07|terminal/payments/setup-reader/bbpos-wisepos-e · 2026-11-07]]

- [[stripe-terminal-setup-wisepos-e-2025]] — verbatim BBPOS WisePOS E setup guide
