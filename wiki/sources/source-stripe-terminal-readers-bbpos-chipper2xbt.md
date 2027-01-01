---
title: "Stripe — BBPOS Chipper 2X BT reader diagnostics and software releases"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/readers/bbpos-chipper2xbt"
raw_files:
  - "stripe-terminal-readers-bbpos-chipper2xbt-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 device reference documented the legacy BBPOS Chipper 2X BT mobile reader, its status lights, NFC diagnostics and three hardware revisions. Stripe marked the reader as no longer supported and unavailable for purchase. The guide did not establish whether deployed readers could still accept payments or receive assistance (L9–L16, L18–L58, L60–L168).

## Key takeaways and detail locators

- The guide listed iOS, Android and React Native SDK compatibility, with Bluetooth Low Energy connectivity and USB restricted to Android (L14–L16).
- The power-button LED flashed blue every second while awaiting connection. The reader turned off after five minutes without connecting. Steady blue indicated a connection. Rapid blue and orange flashes indicated a completed software update. Stripe advised restarting an unresponsive reader after the update (L24–L35).
- The NFC lights above the marking indicated POS connection, readiness to tap and card reading. Consecutive lights indicated reading. Lights with one beep indicated a successful card read, no lights with one beep indicated transaction completion, and no lights with two beeps prompted another tap. The captured tables lack the icons needed to reconstruct every light pattern (L37–L58).
- The guide linked to `deviceSoftwareVersion` on iOS and `softwareVersion` on Android. It described the software version as a combination of firmware, configuration and key identifier (L60–L65).
- **CHB20** listed `1.00.03.50-SZZZ_Generic_v47-300001` as its latest version. Its firmware history included Bluetooth and USB improvements. Its configuration history covered card detection, audible feedback, American Express contactless changes and contactless collection during `collectSetupIntentPaymentMethod` from `SZZZ_Generic_v46` (L69–L102).
- **CHB20Y** listed `1.03.00.07-SZZZ_Generic_Y_v3-300001`. Its firmware history included USB improvements. `SZZZ_Generic_Y_v2` enabled contactless collection during `collectSetupIntentPaymentMethod` (L111–L132).
- **CHB20Z** listed `1.02.00.07-SZZZ_Generic_Z_v3-300001`. `SZZZ_Generic_Z_v2` enabled contactless collection during `collectSetupIntentPaymentMethod` (L141–L161).
- All three histories dated their listed latest firmware and production configuration updates to July 24, 2023. They described `300001` as an alias for the initial key identifier `30000` that newer Terminal SDK versions might display (L81, L95, L108–L109, L121, L130, L138–L139, L151, L159, L167–L168).
- The October 20, 2021 CAPK updates historically required installation before December 31, 2021 to continue accepting payments. The specified firmware was `1.00.03.34.921a53dc` for CHB20, `1.03.00.02.5cc80c4b` for CHB20Y and `1.02.00.02.5cc80c4b` for CHB20Z (L85, L123, L152).

> [!warning] Contradiction
> The device reference described indefinite standby with blue flashes every five seconds (L32). The separate November setup guide described both shutdown after ten hours of inactivity (setup L26) and indefinite standby (setup L40). The actual inactivity limit remains unresolved. The device reference also specified six serial-number characters for revision identification but printed the five-character heading `CHB20` (L67–L69). It described underscore separators between software components, while the displayed versions used hyphens between components (L65, L73, L115, L145).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-readers-bbpos-chipper2xbt-2026-11-07|terminal/readers/bbpos-chipper2xbt · 2026-11-07]]
