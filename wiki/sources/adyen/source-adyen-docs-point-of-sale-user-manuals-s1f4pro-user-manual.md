---
title: "Adyen Docs: S1F4Pro user manual"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/s1f4pro-user-manual"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/s1f4pro-user-manual/2026-12-27.md"
  - "adyen/docs/point-of-sale/user-manuals/s1f4pro-user-manual/2026-09-15.md"
tags: [adyen, point-of-sale, android-terminals, s1f4pro, device-manual]
---

## Overview

The December 27, 2026 S1F4Pro Android terminal manual covers setup, store assignment, connectivity and device care. Using the separately ordered Bluetooth base station requires the terminal to run software v1.135.2 or later. Charging base ordering was forthcoming. The scanner button is nonfunctional. Camera scanning depends on implementation in the organization’s on-terminal Android app (lines 23–32).

## Key takeaways

Inspect packaging, match the device serial number to the box and check for tampering. With Customer Area access, also verify the order serial number and carrier delivery. Contact Adyen Support immediately if any check fails (lines 55–70).

Insert paper, power on and charge for at least four hours while continuing setup. Choose a language, connect and confirm or correct the store. If the store screen is absent, retry after synchronization, averaging three hours (lines 34–53). Pre-2022 boarding without a SIM subscription may leave the eSIM inactive (lines 107–111).

Under Diagnostics, check PSP connection. A red Receiving data result with No Error still indicates successful connectivity. For POS integrations only, also check Terminal API and Endpoints (lines 113–131).

Store at 40–70% charge and inspect batteries every six months. Dispose of faulty batteries under local rules. Exclude them from terminal returns because of leakage and thermal discharge risks (lines 147–167).

> [!info] Documentation changes
> The 2026-09-15 manual listed supplied components and described camera scanning (lines 23–32). The 2026-12-27 manual adds separately ordered bases, requires the S1F4Pro terminal to run software v1.135.2 or later when using the Bluetooth base station and describes charging base ordering as forthcoming (lines 23–32, 315–317). September mentioned network tests under Diagnostics (line 176). December adds PSP connection results, including the Receiving data red cross with No Error exception, and separate Terminal API and four-URL Endpoints checks for POS integrations only (lines 113–131, 196). These additions establish neither when support began nor successful payment processing.
>
> The October 14, 2026 wiki summary incorrectly grouped the terminal-to-box serial check with checks conditional on Customer Area access and presented carrier confirmation without that condition. Both captures require matching the terminal to the box regardless of access. Only the order comparison and carrier tracking depend on Customer Area access (2026-09-15 lines 59–70 and 2026-12-27 lines 59–70). The earlier wiki also overstated the scope of the remote-session procedure. Both captures describe the operator selecting Start session and entering a passcode on the terminal at the company’s support staff’s request. Adyen Support may also offer remote assistance, but neither passage specifies its procedure (2026-09-15 lines 285–293 and 2026-12-27 lines 305–313).
>
> Both manuals say that opening Settings > Apps with the Admin & Settings passcode triggers a scheduled app installation or removal (2026-09-15 lines 177–190 and 2026-12-27 lines 197–210). The wiki identifies a discrepancy with its general menu guidance, which lists Apps only for S1U2 and S1E2L on software 1.103 or later. Confirm S1F4Pro menu availability before relying on it. The unchanged Transactions and Refunds passcode instructions govern terminal menu access and establish no shopper authentication or exemption rule (2026-09-15 lines 191–199 and 2026-12-27 lines 211–219).

## Related

- [[adyen]] · [[adyen-android-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's S1F4Pro payment-terminal manual, captured 2026-09-15 and marked last modified 2024-12-16, covers the physical Android device's first-use inspection, paper roll, network connection, store confirmation, menus, power care, and support. It is a device-operation guide, not proof of current regional availability, merchant enablement, boarding, or payment execution. [[adyen]] · [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- Supplied items include the S1F4Pro terminal, a USB charging cable with region-specific power plug, eSIM, and receipt paper. Its barcode-scanner button is nonfunctional; camera scanning requires an implementation in the organization's on-terminal Android app. Do not assume the physical button scans.
- Before use, check the intact shipping tape, reconcile box, order and device serial numbers where Customer Area order access is available, confirm carrier delivery, and inspect the device for tampering. If any check fails, contact Adyen Support immediately. The guide then has the operator insert paper, power on, charge for at least four hours, choose language, connect to the network, and confirm or correct the shown store. If the store screen is absent, it says to wait for the next Adyen synchronization (on average three hours) and try again.
- Wi-Fi setup is through the Welcome screen; later changes use passcode-protected **Settings > Network**. The manual describes automatic cellular 3G/4G failover with a preinstalled eSIM, but notes that a terminal boarded before 2022 might lack SIM activation if no subscription existed at boarding; contact Support when uncertain. Its first power-on or return after a long shutdown may take 10–20 minutes for a maintenance call.
- For long storage, the manual advises cool/dry conditions, avoiding heat, keeping battery charge between 40% and 70%, checking for leakage/swelling every six months, and recharging as needed. Use Adyen's supplied USB-C cable and avoid damaging its connector. If returning a terminal with a faulty battery, dispose of the battery under local rules and do not put it in the return package because of leakage and thermal-discharge risk.
- **Settings** and **Transactions** menu functions have different passcode boundaries; **Payment** starts a normal transaction only when the device is used as a standalone terminal. The terminal's Totals report covers sales, refunds, tips, and cancellations since its last reset; resetting starts a new reporting period. The manual also points to kiosk mode and airline airplane mode: Support must enable airplane mode before its Network toggle is available, and turning it on disables Wi-Fi, Bluetooth, and cellular connections.

### Detail locators · 2026-09-15

- **Identity and first use:** raw `Supplied components` (lines 23–32), `Get started` (34–53), `Inspect the terminal` (55–70), and `Insert the receipt paper roll` (72–76). These contain the camera-scanning condition, serial/tamper procedure, store-screen timing, and paper insertion steps.
- **Connectivity:** `Connect to your network` (78–111) gives Welcome-screen Wi-Fi setup, later passcode-protected changes, and the eSIM exception. `Turn on/off` (113–125) gives power controls and possible maintenance delay.
- **Physical care:** `Maintain battery performance` (127–149) has charge/storage inspection and faulty-battery return guidance; `Use the USB-C charging cable` (151–164) gives model-specific cable and socket handling.
- **Menus and reports:** `Payment terminal menus` (166–201) has a menu/passcode table. `Device info` (203–217) lists model, serial, versions, merchant/store, and address. `View, print, and reset totals` (219–240) explains report period and reset; the daily auto-reset option refers to Support.
- **Modes and help:** `Standalone solution` (242–245), `Kiosk mode` (247–251), `Airplane mode` (253–277), and `Troubleshooting` (279–293). Remote troubleshooting requires selecting **Start session** and entering a passcode, allowing support staff to view and interact with the terminal screen.

### Related · 2026-09-15

- [[adyen-android-terminals]] — Android payment-terminal and installed-app scope
- [[adyen-terminal-management]] — fleet assignment and configuration context
- [[adyen-terminal-api]] — payment-message architecture, distinct from device operation

### Related raw API references · 2026-09-15

Linked Customer Area, cellular, battery, standalone, kiosk, menu-access, and troubleshooting guides were not read for this entry; treat them as navigation only.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/s1f4pro-user-manual/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/user-manuals/s1f4pro-user-manual/2026-09-15|Adyen S1F4Pro user manual, fetched 2026-09-15]]
