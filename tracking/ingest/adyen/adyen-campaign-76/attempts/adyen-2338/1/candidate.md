---
title: "P630 user manual | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/p630-user-manual"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/p630-user-manual/2026-12-27.md"
  - "adyen/docs/point-of-sale/user-manuals/p630-user-manual/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminal, p630, hardware]
---

## Overview

The December 27, 2026 P630 manual covers physical inspection, power, networking, store assignment and on-terminal operation. It lists a power supply with a region-specific cable and package-dependent Ethernet accessories (lines 26–50).

## Key takeaways

Check the unopened box and security tape, match the terminal and box serial numbers and inspect for tampering. With Customer Area access, also check the order serial number and carrier delivery confirmation. Contact Adyen Support immediately if any check fails. Keep the P630 at least 30.5 cm from security tag deactivators to avoid freezes (lines 52–71).

Power on, select a language, connect to the internet and confirm or correct the store. If the store screen is missing, retry after the next platform synchronization, averaging three hours. Initial startup or a long shutdown may trigger 10–20 minutes of maintenance (lines 36–50, 75).

Menu icons are disabled. Press 9 then Confirm for Settings, 8 then Confirm for Transactions or 5 then Confirm for Device info. Opening Apps with the Admin & Settings passcode executes scheduled installations or removals. Transactions requires its own passcode for History and Totals. Resetting Totals starts a new reporting period and leaves the previous report accessible (lines 160–197, 209–228). Kiosk mode is enabled by default (lines 230–234).

> [!warning] Contradiction
> Conflict in the December 27, 2026 airplane-mode guidance remains unresolved. The wiki finds that the introduction still mentions cellular connections, but the on/off steps name only Wi-Fi and Bluetooth (lines 236–260). September 15, 2026 named cellular in both places (lines 238–262). The October 14 wiki summary overstated the scope by saying airplane mode disables network connections and restores previous connections without qualification. September’s steps named Wi-Fi, Bluetooth and cellular, with no explicit Ethernet result (lines 255, 262). December’s steps establish switching off Wi-Fi and Bluetooth and restoring their previous connections (lines 253, 260). Neither capture establishes a hardware change. Both require Support enablement before the operator can use the protected Network option.
>
> September 15 listed a USB cable and region-specific plug (line 29). December 27 lists a power supply with a region-specific power cable (line 29) and explicitly directs Wi-Fi users to connect that supply (line 131). Both already required power at startup and described Ethernet power through the PoE dongle (lines 40, 119–127 in both). December names Admin & Settings for later Wi-Fi changes (lines 143–154), clarifying September’s generic passcode instruction (lines 141–152) in line with September’s Network permissions (lines 177–183).
>
> September 15 listed standalone New transaction options, AID priority selection and a separate Refunds passcode for New transaction > Refund (lines 184–191). December 27 lists only History and Totals under the Transactions passcode (lines 186–189). The omission establishes neither feature removal nor changed permissions or standalone eligibility. Both reports include refund and cancellation amounts (September line 213, December line 211). Reporting those amounts does not authorize either action.

## Related

- [[adyen]] · [[adyen-android-terminals]] · [[adyen-payment-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This dated Adyen manual covers initial setup and operation of the **P630 physical payment terminal**. It describes shipment/tamper inspection, placement, power, Ethernet or Wi-Fi connectivity, on-terminal store confirmation, protected menus, local totals, default kiosk mode, optional airplane mode, and support routes. The page was fetched 2026-09-15 and records a 2025-12-15 last-modified timestamp. It does not establish present regional supply, terminal software version, merchant configuration, network health, or a completed payment. [[adyen]] [[adyen-payment-terminals]] [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- Before using a received P630, verify the shipping seal and serial number on the box against the terminal. If Customer Area access is available, compare the box serial number with the order there and use its track-and-trace link to verify that the carrier confirms delivery. Inspect the device for tampering; if any check fails, contact Adyen Support immediately. Keep the terminal at least **30.5 cm (12 inches)** from electronic security tag deactivators; the manual warns they can freeze the terminal. See **Inspect the terminal** and **Position the terminal**, pinned raw lines 52–71.
- Initial setup is inspection and positioning, then power, language, internet connection, and **Confirm store** selection or correction. If the store screen does not appear, the manual says to wait for the next platform synchronization (on average three hours) and try again. A first start or long power-off may trigger a 10–20 minute maintenance call for configuration/software. These are instructions and approximate timing, not evidence that a specific terminal is boarded or payment-ready. See pinned raw lines 32–50 and 73–80.
- The manual offers Ethernet through an Ethernet dongle, PoE dongle or gigabit switch, depending on the supplied setup, or Wi-Fi. PoE supplies power through the Ethernet cable; Wi-Fi changes later require the Network menu and a passcode. The terminal must connect to the internet to communicate with Adyen and the merchant back end. See **Connect to your network**, pinned raw lines 111–152.
- **P630 menu icons are disabled:** Settings opens with keypad 9 then Confirm; Transactions opens with keypad 8 then Confirm. Protected options require the corresponding Admin & Settings, Transactions, or Refunds passcode; the table includes terminal configuration, software, apps, transaction history/totals and standalone transaction options. The manual gives a separate keypad 5 then Confirm route to Device info. Viewing/resetting local Totals uses the Transactions passcode, and resetting starts a new reporting period; these local totals do not establish settlement or reconciliation. See pinned raw lines 154–226.
- Kiosk mode is described as enabled by default on P630. Airplane mode needs Adyen Support enablement before its Network-menu option appears; turning it on disables network connections and turning it off restores previous connections. For a freeze or NFC issue, the troubleshooting section again points to deactivator proximity. See pinned raw lines 232–280.

### Detail locators · 2026-09-15

- **Supplied components; Get started** (pinned raw lines 26–50) — included terminal/cable/region-specific plug, optional ordered accessories, setup and store-confirmation sequence.
- **Inspect the terminal; Position the terminal** (pinned raw lines 52–71) — security checks, Support escalation, and interference clearance.
- **Turn on/off; Connect to your network** (pinned raw lines 73–152) — maintenance timing, power/reboot paths, Ethernet/PoE variants and Wi-Fi setup.
- **Payment terminal menus; Device info; View and reset totals** (pinned raw lines 154–230) — exact keypad routes, role/passcode matrix, device fields and local reporting-period reset.
- **Kiosk mode; Airplane mode; Troubleshooting** (pinned raw lines 232–280) — model default, Support prerequisite, connection effects and escalation information.

### Related · 2026-09-15

- [[adyen-payment-terminals]] — primary model-specific physical-terminal route.
- [[adyen-android-terminals]] — Android terminal feature and app context; this manual's hardware/menu claims remain P630-specific.
- [[adyen-terminal-management]] — fleet assignment and configuration context.
- [[adyen-standalone-terminals]] — separate standalone transaction guidance for menu options listed here.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/p630-user-manual/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/user-manuals/p630-user-manual/2026-09-15|P630 user manual, fetched 2026-09-15]]
