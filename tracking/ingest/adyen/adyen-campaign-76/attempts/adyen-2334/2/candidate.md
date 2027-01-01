---
title: "Adyen M450 payment terminal user manual"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/m450-user-manual"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/m450-user-manual/2026-12-27.md"
  - "adyen/docs/point-of-sale/user-manuals/m450-user-manual/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminal, m450, hardware, security]
---

## Overview

Adyen’s 2026-12-27 M450 payment terminal manual covers inspection, store assignment, connectivity, power, menus and troubleshooting. Setup readiness and successful connection tests do not establish payment success or account eligibility (lines 40–57, 118–136).

## Key takeaways

Check the sealed shipment, match terminal and box serial numbers and inspect for tampering. With Customer Area access, also verify the order serial number and carrier delivery. Contact Adyen Support immediately if any check fails. Keep the terminal at least 30.5 cm from electronic security tag deactivators and check proximity if it freezes or NFC fails (lines 59–78, 209–211).

For first use, connect power and hold the power button until the display lights. Charge for at least four hours while continuing setup. Select a language, connect Ethernet or Wi-Fi and confirm or correct the store. If the store screen is absent, retry after the next synchronization, averaging three hours (lines 44–57, 80–116).

Diagnostics needs no passcode. The manual lists Apps under Admin & Settings and describes scheduled installations or removals when opened. The wiki reports potentially conflicting general menu guidance, leaving M450 Apps availability unresolved. History and Totals require the Transactions passcode (lines 163–187). See lines 138–155 for power controls and 213–221 for remote assistance.

> [!warning] Contradiction
> Conflict remains unresolved in the wiki over M450 Apps availability. Both the 2026-09-15 and 2026-12-27 M450 manuals list Apps under the Admin & Settings passcode and say opening it executes scheduled installations or removals (lines 168, 175–181 in each). The wiki reports that the general menu guides restrict Apps to S1U2 and S1E2L on software 1.103 or later. Neither M450 capture resolves that apparent discrepancy. The scope of the restriction needs verification against the dated general menu guides.
>
> On 2026-09-15, the M450 table listed History, Totals and New transaction under the Transactions passcode. It described standalone Refund, MOTO payment, MOTO refund and Manual key entry, AID priority selection, a separate Refunds passcode for New transaction > Refund and a passcode-free Payment button for normal standalone payments (lines 182–190). On 2026-12-27, the table retains History and Totals under the Transactions passcode and omits the other entries (lines 182–187). These omissions do not establish feature removal, changed permissions or standalone eligibility. The Settings passcode distinctions remain unchanged (lines 163–181 in each).
>
> The 2026-10-14 wiki summary overstated two unchanged procedures. It made matching the terminal and box serial numbers appear conditional on Customer Area access. Only the order and carrier checks depend on that access (2026-09-15 and 2026-12-27, lines 63–74 in each). It also extended the company support session procedure to Adyen Support. Both captures specify that company support staff ask the operator to select Start session and enter a passcode. Adyen Support may also provide remote help, but its session procedure is unspecified (2026-09-15 lines 218–226, 2026-12-27 lines 213–221). The earlier summary also omitted the first-use instruction to hold the power button after connecting power and charge while continuing setup. Both captures include those steps despite the shorter general power-on instructions (lines 46–47 and 142–145 in each).

## Related

- [[adyen]] · [[adyen-android-terminals]] · [[adyen-payment-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's M450 user manual covers physical inspection, first setup and store confirmation, Ethernet/Wi-Fi, connection diagnostics, power, on-device menus and troubleshooting for the M450 **payment terminal**. It also warns that a nearby electronic security tag deactivator can freeze the terminal or affect its NFC reader. The page was captured 2026-09-15 and carries older source metadata; it does not establish current regional availability, account eligibility, certification, boarding or successful payment. [[adyen]] [[adyen-payment-terminals]] [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- The listed package contains an M450 with a region-specific power plug or PoE dongle; Ethernet accessories depend on the ordered package. The first-use sequence says to inspect the device, connect power, let its battery charge at least four hours, select a language, connect to a network and confirm or edit the displayed store. If **Confirm store** does not appear, wait for the next Adyen-platform synchronization (on average three hours) and retry. On first start or after a long power-off, a configuration/software maintenance call may take 10–20 minutes. See `### Supplied components`, `## Get started`, and `## Turn on/off`.
- Before use, inspect tamper-evident packing tape, match the order/box/device serial numbers where Customer Area access is available, and inspect for missing screws, added wires or labels, holes and attachments. If any check fails, contact Adyen Support immediately. Keep M450 at least **30.5 cm (12 inches)** from an electronic security tag deactivator, which the manual says can interfere and freeze the terminal; it repeats this check for a freeze or failed NFC reader. See `## Inspect the terminal`, `## Position the terminal`, and `## Troubleshooting`.
- Network choices are Ethernet LAN through the appropriate cube, gigabit-switch or PoE-splitter dongle, or Wi-Fi. The PoE splitter receives power through Ethernet; later Wi-Fi changes use passcode-protected **Settings > Network**. The manual's PSP diagnostic checks platform connectivity, while separate **Terminal API** and **Endpoints** diagnostics check the POS system route and four URLs. A **Successful** result is a point-in-time connection test, not evidence of authorization, settlement or continuing connectivity. See `## Connect to your network`, `## Test the payments platform connection`, and `## Test the POS system connection`.
- This M450 guide says to connect power to turn on, use protected **Settings > Power > Restart** to reboot, and disconnect the power supply to turn off. Its setup text also says to charge the battery for four hours; the page does not give a battery-removal or storage procedure. See `## Get started` and `## Turn on/off`.
- **Settings** exposes device info, diagnostics and display without a passcode; Apps, Configuration, Network, software-version controls and Power require Admin & Settings. **Transactions** History, Totals and New transaction require a Transactions passcode; **New transaction > Refund** needs a Refunds passcode. The **Payment** button starts a normal payment in standalone use without a passcode. Device info shows model, serial/IP, software/configuration, merchant account and store. See `## Payment terminal menus` and `## Device info`.
- Remote troubleshooting requires the operator to select **Start session** and enter a passcode before company staff or Adyen Support can see and interact with the screen. The duplicated freeze/NFC-deactivator warning in Troubleshooting does not describe a separate failure mode. See `## Troubleshooting`.

### Detail locators · 2026-09-15

- `### Supplied components`–`## Position the terminal`: package-dependent power/network accessories, first boarding, serial/tamper checks and 30.5 cm placement.
- `## Connect to your network`: Ethernet dongle/PoE details, Wi-Fi setup and protected later changes.
- `## Test the payments platform connection` and `## Test the POS system connection`: exact PSP, Terminal API and Endpoints diagnostic screens and their success interpretation.
- `## Turn on/off`–`## Device info`: M450-specific power directions, menu/passcode matrix, standalone Payment button and device identity fields.
- `## Troubleshooting`: NFC/freezing placement check and operator-mediated remote assistance.

### Related · 2026-09-15

- [[adyen-payment-terminals]] — physical-terminal model manuals and safety.
- [[adyen-android-terminals]] — on-terminal menus, apps and terminal operating context.
- [[adyen-terminal-api]] — POS-system message integration and connectivity route.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/m450-user-manual/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/user-manuals/m450-user-manual/2026-09-15|Adyen M450 user manual, fetched 2026-09-15]]
