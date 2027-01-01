---
title: "Stripe Terminal: Smart Readers Overview"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/smart-readers"
raw_files:
  - "stripe-terminal-smart-readers-2026-12-29.md"
  - "stripe-terminal-smart-readers-2026-11-07.md"
  - "stripe-terminal-smart-readers-2025.md"
tags: [stripe, stripe-terminal, smart-readers, s700, s710, wisepos-e, verifone]
---

## December 29, 2026 · Stripe Terminal smart readers

Stripe’s December 29 overview lists the Terminal S710 in 39 markets, up from 24 in November. The expanded list includes Germany and Japan, both absent from the November overview.

- Choose a reader by market and integration. Smart readers support JavaScript, iOS, Android and React Native SDKs over the internet. Stripe also lists BBPOS WisePOS, T600, S700/S710 and Verifone readers for server-driven integration.
- Leave idle readers powered for automatic updates at midnight in the assigned location’s time zone. An unplugged reader may update when powered on again. Reboot to check manually.
- The overview describes a daily midnight PCI restart and morning POS app disconnection. The earlier wiki chapter separately identifies midnight as the default under the configurable reboot-window guide.

The 2026-11-07 overview listed 24 S710 markets (line 17). The 2026-12-29 overview retains all 24 and adds AT, CH, CZ, DE, DK, ES, FI, IT, JP, LU, NL, NO, PL, PT and SE, bringing the total to 39 (line 17). Both captures retain the same integration guidance, other reader market lists and update and restart instructions (lines 9–16, 18–22 and 24–28). The December listing establishes neither rollout timing nor account eligibility.

Evidence — [[raw/stripe-terminal-smart-readers-2026-12-29|Stripe Terminal smart readers, December 29]] · 2026-12-29 lines 9–11 for purchasing and integration, lines 13–22 for reader markets, especially S710 at line 17, and Reader software updates at lines 24–28.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The [[stripe]] Terminal smart-reader overviews describe the Dashboard shop for available readers and accessories, JavaScript, iOS, Android and React Native SDK compatibility, and communication with SDKs and the Stripe API over the internet. Both name BBPOS WisePOS E, Stripe Reader S700/S710 and Verifone readers for server-driven integration. The 2026-11-07 overview also names Stripe Reader T600.

The separate [[raw/stripe-terminal-readers-stripe-reader-t600-2026-11-07|2026-11-07 T600 product guide]], lines 11–15, describes an Android-based countertop and pole-mount reader. It documents internet, LAN and handoff connections with the SDK. Stripe recommends server-driven integration when the POS is on a separate device and offline card payment collection is unnecessary.

## Reader Availability

The overview table lists markets for each reader. It gives neither rollout timing nor GA, preview or account-eligibility classifications.

| Reader | Markets listed in the 2026-11-07 overview |
| --- | --- |
| Stripe Reader T600 (37) | AT, AU, BE, BG, CA, CH, CY, CZ, DK, EE, ES, FI, FR, GB, HK, HR, HU, IE, IT, JP, LI, LT, LU, LV, MT, MY, NL, NO, NZ, PL, PT, RO, SE, SG, SI, SK, US |
| Stripe Reader S700 (25) | US, CA, GB, IE, SG, AU, NZ, FR, DE, NL, BE, AT, ES, DK, SE, NO, CH, IT, LU, PT, FI, MY, CZ, PL, JP |
| Stripe Reader S710 (24) | AU, BE, BG, CA, HR, CY, EE, FR, HK, HU, IE, LV, LI, LT, MX, MY, MT, NZ, RO, SG, SK, SI, GB, US |
| BBPOS WisePOS E (24) | US, CA, GB, IE, SG, AU, NZ, FR, DE, NL, BE, AT, ES, DK, SE, NO, CH, IT, LU, PT, FI, MY, CZ, PL |
| Verifone V660p and P630 | US, CA, GB, IE, SG |
| Verifone UX700 | US, CA, GB, IE |
| Verifone M425 | US, CA |

The 2026-05-01 overview listed ten S710 markets: US, CA, GB, IE, SG, AU, NZ, FR, BE, MY. The November overview adds BG, HR, CY, EE, HK, HU, LV, LI, LT, MX, MT, RO, SK and SI. The S700, WisePOS E and Verifone rows retain their May lists.

> **Dated S710 market lists differ.** The separate [[raw/stripe-terminal-setup-reader-s700-s710-2025|2026-04-23 S700/S710 setup capture]] has 16 markets in its second availability badge (line 7). The [[raw/stripe-terminal-payments-setup-reader-stripe-reader-s700-s710-2026-11-07|2026-11-07 S700/S710 setup capture]] has 39 entries in its second badge (line 8), including AT, ES, SE, NO, PT and FI, which the same-day 24-market overview row omits. The captures leave the relationship between the lists, rollout and account-level availability unresolved.

## Software Updates and Restarts

- **Software updates.** Stripe sends automatic updates while a reader is idle and connected to power, at midnight in the assigned location’s time zone. An unplugged reader can begin updating when next powered on. Rebooting the reader manually checks for an update.
- **Daily restart.** The overviews describe a midnight PCI restart and morning disconnection from the POS app. The separate May [[source-stripe-terminal-reboot-time|reboot-window guide]] identifies midnight as the default and documents a configurable window in the registered location’s local time, with readers restarting at staggered times in that window.

## Related

- [[stripe-terminal]] — Terminal hardware and integration overview
- [[source-stripe-terminal-setup-reader-s700-s710]] — separate device and setup instructions
- [[source-stripe-terminal-reboot-time]] — default and configurable reboot windows

## Raw Sources

- [[raw/stripe-terminal-smart-readers-2026-12-29|December 29, 2026 · Stripe Terminal smart readers]]

- [[raw/stripe-terminal-smart-readers-2026-11-07|Stripe Terminal smart readers overview captured 2026-11-07]]
- [[raw/stripe-terminal-smart-readers-2025|Stripe Terminal smart readers overview captured 2026-05-01]]
