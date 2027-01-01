---
title: "Stripe — Reader T600 setup"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/setup-reader/stripe-reader-t600"
raw_files:
  - "stripe-terminal-payments-setup-reader-stripe-reader-t600-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 setup guide covered the Android-based Stripe Reader T600 for countertop and pole-mount use, including integration compatibility, power controls, Apps on Devices configuration and network switching.

## Key takeaways and detail locators

- The guide listed 37 markets (line 8) — AT, AU, BE, BG, CA, CH, CY, CZ, DK, EE, ES, FI, FR, GB, HK, HR, HU, IE, IT, JP, LI, LT, LU, LV, MT, MY, NL, NO, NZ, PL, PT, RO, SE, SG, SI, SK, US. The listing did not establish general availability or account eligibility in any market, including HK.
- Compatible integrations included server-driven, JavaScript SDK, iOS SDK v5.1.0 or later, Android SDK v4.7.0 or later and React Native SDK v0.0.1-beta.29 or later (lines 15–21).
- The reader booted automatically on USB-C power. Stripe recommended the included 20W adapter and required at least 20W from an alternative source. The rear button toggled the screen, a one-second press restarted the reader, and disconnecting USB power turned it off (lines 23–31).
- For Apps on Devices, the guide specified `android:screenOrientation="nosensor"` in `AndroidManifest.xml` for landscape mode and directed devkit users to the T-bridge guidance (lines 33–37).
- Swiping right from the left edge and entering `07139` under **Settings** opened **Admin options** for network configuration, registration pairing codes, language and display controls. The display could wake on interaction or entry into the payment flow (lines 39–56, 106–132).
- The guide listed internet, LAN and handoff connections. Reader software communicated directly with Stripe. For LAN connections through a Terminal SDK, the POS application and reader had to share a local network. Server-driven POS communication used the internet (lines 11 and 67–69).
- Attempting to join another Wi-Fi network disconnected the existing wireless connection. Wired 10/100 Ethernet required a separately sold Reader Hub with two USB-A peripheral ports. The guide described hub wiring, Ethernet verification and DHCP addressing (lines 71–96).
- Ethernet took priority when the hub had an Ethernet cable connected. Disconnecting the hub returned the reader to configured Wi-Fi. A hub without an Ethernet cable left the reader on Wi-Fi. Wi-Fi management remained accessible regardless of the active connection (lines 100–104).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-payments-setup-reader-stripe-reader-t600-2026-11-07|terminal/payments/setup-reader/stripe-reader-t600 · 2026-11-07]]
