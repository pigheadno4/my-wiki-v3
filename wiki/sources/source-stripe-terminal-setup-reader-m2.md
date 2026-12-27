---
title: "Stripe Terminal: Set Up Stripe Reader M2"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/stripe-m2"
raw_files:
  - "stripe-terminal-payments-setup-reader-stripe-m2-2026-11-07.md"
  - "stripe-terminal-setup-reader-m2-2025.md"
tags: [stripe, terminal, in-person, card-reader, m2, hardware, setup, bluetooth, mobile]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/stripe-m2

The November 7, 2026 setup guide listed Stripe Reader M2 for all 50 US states and Puerto Rico. It required a custom Terminal SDK integration and excluded standalone mode and the Stripe Terminal app.

- The guide listed iOS, Android and React Native SDK compatibility. The reader connected over Bluetooth Low Energy or, with the Android SDK only, USB. The USB-C port also supported charging. (L10–14, L72–73)
- Stripe recommended keeping the reader dry because it was not liquid-proof. After liquid entered the device, Stripe advised stopping use and letting it dry thoroughly before reuse or charging. Replacement was required if it still failed to operate or charge properly after drying. (L16)
- At startup, the reader waited five minutes for a Bluetooth connection before shutting down. Once connected, the first status light flashed every five seconds. Standby preserved the iOS or Android connection, and activity woke the reader automatically. The connected reader shut down after 10 hours of inactivity. Manual shutdown required holding the power button for four seconds and releasing it. Reset required holding it for 14 seconds and releasing it. (L24–30)

> [!warning] Contradiction
> The setup guide described four LED flashes on Bluetooth connection (L26). The separate [M2 reference](https://docs.stripe.com/terminal/readers/stripe-m2.md) linked at L81 described three flashes for Bluetooth or USB. The Bluetooth count remains unresolved. The setup guide did not specify four flashes for USB.

- The specifications listed a rechargeable 3.7 V, 520 mAh lithium-polymer battery, a two-hour charge time and estimated endurance of 42 hours on standby or 28 hours in active use. Endurance varied with settings and deployed features. The 10-hour connected inactivity timeout was a separate power control. Stripe described one full charge per day as sufficient for typical use. (L28, L32, L60–68)
- The guide specified the included cable or a USB 2.0 cable for charging. Pressing and releasing the power button while the reader was on displayed battery status. The captured table left the LED patterns blank, so it could not substantiate the earlier summary’s LED counts for individual charge levels. (L36–48)
- The screenless reader’s security specifications listed end-to-end encryption and P2PE readiness and linked to the [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-30457). (L66, L75)
- The optional dock supported countertop checkout and the mount supported roaming checkout. Downloading the mechanical design files required prior review and acceptance of the Terminal Design File License Agreement. (L50–56)

## Stripe Terminal: Set Up Stripe Reader M2

Setup guide for the Stripe Reader M2 — compact Bluetooth/USB mobile reader, US only.

## Key Takeaways

### Availability

All 50 US states and Puerto Rico.

### SDK compatibility

iOS, Android, React Native only. **No server-driven, no JavaScript SDK.**

### Power behavior

- Press and release power button to turn on; beeps twice; waits 5 minutes for Bluetooth connection before shutting off
- Automatic off after **10 hours of inactivity** when connected
- Manual off: hold power button 4 seconds
- Reset: hold power button **14 seconds**
- No need to turn off to conserve power

### Battery

- Charge once per day with typical usage
- USB 2.0 cable (included); standard cable compatible
- LED indicator: 4 LEDs = full, 3 = 75%, 2 = 50%, 1 = 25%, flashing = charging

### Accessories

- **Dock** (optional) — countertop checkout
- **Mount** (optional) — roaming checkout
- Custom mechanical design files (.STP) available under Terminal Design File License

### No on-device UI

Unlike smart readers (S700/S710, WisePOS E), the M2 has no settings menu, no admin passcode, and no screen. All configuration is through the SDK and mobile app.

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-stripe-m2-2026-11-07|terminal/payments/setup-reader/stripe-m2 · 2026-11-07]]

- [[stripe-terminal-setup-reader-m2-2025]] — verbatim Stripe Reader M2 setup guide
