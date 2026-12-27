---
title: "Stripe Terminal: Set Up BBPOS WisePad 3"
type: source
date_ingested: 2026-04-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/bbpos-wisepad3"
raw_files:
  - "stripe-terminal-payments-setup-reader-bbpos-wisepad3-2026-11-07.md"
  - "stripe-terminal-setup-wisepad3-2025.md"
tags: [stripe, terminal, in-person, card-reader, wisepad3, hardware, setup, bluetooth, mobile, pin-pad]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/setup-reader/bbpos-wisepad3

The November 7, 2026 setup guide covered the BBPOS WisePad 3 handheld reader, its display and PIN pad, mobile SDK connections, power management, charging and safe handling. Its availability banner listed 37 markets.

- The November banner listed CA, GB, IE, SG, AU, NZ, FR, DE, NL, BE, AT, ES, DK, SE, NO, CH, IT, LU, PT, FI, HK, MY, CZ, PL, JP, BG, HR, CY, EE, HU, LV, LI, LT, MT, RO, SK and SI. It did not classify preview status or establish Mexico eligibility (L8).
- The guide listed iOS, Android and React Native SDK compatibility. It specified Bluetooth 4.2 BLE or USB, with USB communication limited to the Android SDK (L10–12, L53).
- Stripe recommended keeping the reader dry. After liquid ingress, it recommended stopping use and letting the reader dry thoroughly before using or charging it again. Replacement was required if operation or charging remained faulty after drying (L14).
- The reader beeped and powered off after more than five minutes of both inactivity and disconnection from the app. Manual power controls are described at L18–20.
- Typical use called for daily charging, with approximately 600 contact or 800 contactless transactions per charge. The table estimated two hours to charge, 20 hours on standby and 15 hours of active use. Battery life varied with settings and deployed features (L22, L40–48).
- The guide specified the included cable or a USB-A to USB-C cable. The table listed a USB-C port and an accessory dock for charging, without establishing first-party dock availability (L26, L52).
- Registration to a Location triggered installation of the regional language pack if missing. On-device language selection is described at L30. Downloading the mechanical design files required prior review and acceptance of the Terminal Design File License Agreement (L34–36).
- The security row specified end-to-end encryption and P2PE readiness and linked to the [PCI listing](https://listings.pcisecuritystandards.org/popups/pts_device.php?appnum=4-30378) (L55).

> [!warning] Contradiction
> The earlier source summary reported 25 countries and labeled Poland and Japan as previews. The April 24, 2026 setup banner listed 24 markets, comprising the November list without HK, BG, HR, CY, EE, HU, LV, LI, LT, MT, RO, SK and SI. Neither setup banner assigned preview labels. The November listing also included markets described as Tap to Pay only in the Terminal concept’s Global Availability section. These dated lists do not establish a change in preview status or current reader eligibility.

## Stripe Terminal: Set Up BBPOS WisePad 3

Setup guide for the BBPOS WisePad 3 — Bluetooth/USB handheld reader with PIN pad, non-US markets.

## Key Takeaways

### Country availability

25 countries: all GA Terminal countries **except US** + PL and JP (preview). The WisePad 3 is the non-US counterpart to the M2.

### SDK compatibility

iOS, Android, React Native only. **No server-driven, no JavaScript SDK.**

### Distinguishing feature

Physical display + PIN pad — designed for markets where PIN-authenticated transactions are common (non-US).

### Power behavior

- Hold power button to turn on; splash screen displays
- Display dims after a few seconds of inactivity
- Auto-off: **5 minutes of inactivity while disconnected** (beeps then powers off)
- Manual off: hold power button until "Power off?" prompt, then press green Enter

### Battery

- Charge once per day with typical usage
- **~600 contact transactions or ~800 contactless transactions per charge**
- USB-A to USB-C cable

### Language configuration

- On-device language selection via Power/Settings button → arrow keys → green Enter
- After registering to a Location, reader auto-installs region language pack if not already present

### Accessories

Custom mechanical design files (.STP) available under Terminal Design File License. No first-party dock or mount listed (unlike M2).

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-bbpos-wisepad3-2026-11-07|terminal/payments/setup-reader/bbpos-wisepad3 · 2026-11-07]]

- [[stripe-terminal-setup-wisepad3-2025]] — verbatim BBPOS WisePad 3 setup guide
