---
title: "Adyen AMS1 payment terminal user manual"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/ams1-user-manual"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/ams1-user-manual/2026-12-27.md"
  - "adyen/docs/point-of-sale/user-manuals/ams1-user-manual/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminal, ams1, hardware, security]
---

## Overview

The 2026-12-27 AMS1 manual covers physical terminal setup, connectivity, maintenance and on-device controls. Its Transactions menu documents History and Totals under the Transactions passcode (lines 182–185).

## Key takeaways

Inspect the unopened shipment, tape, serial numbers and device for tampering. With Customer Area access, also verify the order serial number and carrier delivery. Contact Adyen Support immediately if any check fails (lines 48–63).

Connect power, switch on and charge for at least four hours while selecting language, connecting to the network and confirming or correcting the store. If the store screen is missing, retry after the next platform synchronization, averaging three hours (lines 29–46).

Cellular failover is possible when internet connectivity fails. The eSIM may be inactive on terminals boarded before 2022 without a subscription then (lines 94–98).

Store at 40–70% charge in cool, dry conditions away from heat and sunlight. Check for leakage or swelling every six months. Dispose of faulty batteries locally under applicable rules and exclude them from returns because of leakage and thermal discharge risks. Use Adyen’s supplied cable and regional plug (lines 114–151).

Opening Apps executes scheduled installations or removals. See lines 163–181 for Settings permissions, 205–224 for reporting periods, 226–256 for kiosk and airline airplane modes, and 258–272 for troubleshooting.

> [!info] Documentation changes
> On 2026-09-15, lines 182–189 listed History, Totals and New transaction under the Transactions passcode. The standalone New transaction entry included Refund, MOTO payment, MOTO refund and Manual key entry, and mentioned AID priority selection. The Refunds passcode was specified only for New transaction > Refund. The 2026-12-27 table lists only History and Totals under the Transactions passcode (lines 182–185). It no longer documents those initiation options or the separate Refunds passcode. This omission does not establish that AMS1 functionality or permissions changed. Both captures retain refunds and cancellations as report categories and describe reset as starting a new reporting period (2026-09-15 lines 209–224, 2026-12-27 lines 205–220).
>
> The earlier wiki summary of the 2026-09-15 guide overstated remote assistance by attributing the Start session and passcode instructions to both company staff and Adyen Support. Both guides explicitly describe that procedure for the company’s support staff after self-service fails. They say Adyen Support may also assist remotely without specifying the same procedure for that team (2026-09-15 lines 266–276, 2026-12-27 lines 262–272).

## Related

- [[adyen]] · [[adyen-payment-terminals]] · [[adyen-android-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's AMS1 user manual covers physical inspection, first power and store assignment, Wi-Fi/cellular connectivity, battery and USB-C care, on-device menus, reporting, operating modes and support. AMS1 is an Adyen **payment terminal**, not a merchant phone using the Mobile SDK or an attached card reader. The 2026-09-15 capture is model-specific operating guidance, not proof of current regional availability, certification, terminal boarding or payment success. [[adyen]] [[adyen-payment-terminals]] [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- The supplied kit lists an AMS1, USB cable with a region-specific charging plug, and eSIM. First setup powers the terminal from a supply, charges it for at least four hours, selects language and network, then confirms or edits the shown store. If the store screen is absent, the guide says to wait for the next Adyen-platform synchronization (on average three hours) and retry. A first start or start after prolonged power-off may make a maintenance call for configuration/software that takes 10–20 minutes. These are documented setup conditions, not evidence that this device is boarded. See `### Supplied components`, `## Get started`, and `## Turn on/off`.
- Before use, verify the box's tamper tape, reconcile box, Customer Area order (if accessible) and device serial numbers, and inspect for screws/wires/labels/holes/attachments indicating tampering. Contact Adyen Support immediately if any check fails. See `## Inspect the terminal`.
- The terminal uses Wi-Fi for platform and backend communication; changing Wi-Fi later uses the protected **Settings > Network** menu. The manual describes 3G/4G cellular failover and a preinstalled activated eSIM for boarding, but notes SIM activation may be absent on terminals boarded before 2022 without a subscription at that time; ask Support if uncertain. See `## Connect to your network`.
- Long storage can degrade or permanently damage the battery. The manual gives cool/dry storage, 40–70% charge bounds and six-month leakage/swelling checks. For a faulty battery, follow local disposal rules and **do not include it in a returned terminal package** because of leakage/thermal-discharge risk. It directs use of the supplied USB-C cable and region-specific plug, careful straight insertion/removal, and checks for foreign objects. See `### Maintain battery performance` and `## Use the USB-C charging cable`.
- The Settings and Transactions menus have action-specific passcodes: ordinary device info, diagnostics and display are unprotected; Apps, Configuration, Network, software-version controls and Power require Admin & Settings; history, totals and new transaction require Transactions, while a new refund requires Refunds. Device info exposes model, serial, network address, software/configuration, merchant account and boarded store. The Totals reset starts a new reporting period; the manual describes report totals since the last reset, without claiming payment data deletion. See `## Payment terminal menus`, `## Device info`, and `## View and reset totals`.
- Kiosk mode hides navigation and settings/transaction buttons for unattended use, with enablement in a separate Android-terminal guide. Airline airplane mode requires Support enablement, then a Network-menu passcode; turning it on disables Wi-Fi, Bluetooth and cellular, and turning it off restores previous connections. For remote troubleshooting, company staff or Adyen Support ask the operator to start a session and enter a passcode, allowing them to see and interact with the screen. See `## Kiosk mode`, `## Airplane mode`, and `## Troubleshooting`.

### Detail locators · 2026-09-15

- `## Get started` and `## Inspect the terminal`: first charge, store-screen synchronization caveat, serial and tamper checks.
- `## Connect to your network` and `## Turn on/off`: Wi-Fi setup, protected changes, 3G/4G eSIM caveat, maintenance-call timing.
- `### Maintain battery performance` and `## Use the USB-C charging cable`: storage thresholds, faulty-battery return hazard, approved cable and socket precautions.
- `## Payment terminal menus`–`## View and reset totals`: exact passcode/action matrix, device-info fields and reporting-period reset.
- `## Kiosk mode`–`## Troubleshooting`: unattended/airplane-mode boundaries and passcode-mediated remote assistance.

### Related · 2026-09-15

- [[adyen-payment-terminals]] — physical-terminal model manuals.
- [[adyen-android-terminals]] — Android-terminal on-device controls and app context.
- [[adyen-terminal-management]] — administrative fleet assignment and maintenance.
- [[adyen-security-incident-response]] — broader tamper and incident handling.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/ams1-user-manual/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/user-manuals/ams1-user-manual/2026-09-15|Adyen AMS1 user manual, fetched 2026-09-15]]
