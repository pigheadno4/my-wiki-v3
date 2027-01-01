---
title: "Adyen SFO1 payment terminal user manual"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/sfo1-user-manual"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/sfo1-user-manual/2026-12-27.md"
  - "adyen/docs/point-of-sale/user-manuals/sfo1-user-manual/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminal, sfo1, hardware, boarding, diagnostics]
---

## Overview

The SFO1 combines a customer-facing display and payment terminal. The December 27, 2026 manual covers inspection, power, networking, boarding and diagnostics. The first powered USB-C port the terminal detects determines its power source. Incorrect LAN cabling can cause repeated terminal restarts (lines 23–30, 32–60, 83–97).

## Key takeaways

Check the unopened box, match terminal and box serial numbers and inspect for tampering. With Customer Area access, also verify the box serial number against the order and confirm carrier delivery. Contact Adyen Support immediately if any check fails (lines 62–77).

For LAN, start with the terminal uncabled. Power the separately ordered dongle with the supplied adapter, attach Ethernet to the dongle, then plug it into the terminal. Leave the other port empty. For shutdown, disconnect the dongle at the terminal before removing adapter power and note the port. Reuse that port in the prescribed sequence at next startup. If the terminal restarts unexpectedly or behaves erratically on LAN, check the cables, disconnect the dongle first and reconnect in order using the same port. For Wi-Fi, use one USB-C port and unplug the cable at the terminal to shut down (lines 28, 83–97, 155–173, 234–238).

Follow the OTP or store confirmation prompt, then check platform and POS diagnostics (lines 46–60, 131–149). See lines 175–214 for permissions and totals reset, 216–230 for assistance and 240–248 for Wi-Fi and contactless faults.

> [!warning] Contradiction
> Conflict. The wiki identifies opposite LAN connection orders. On 2026-09-15, if the SFO1 was not already powered, the operator powered the dongle and connected it to the terminal before attaching Ethernet. Shutdown simply called for disconnecting power (lines 38–43, 80–87, 154–156). On 2026-12-27, start with the terminal uncabled, power the dongle with the supplied adapter, attach Ethernet to the dongle and only then connect it to the terminal. Leave the other port empty. The wrong order can cause repeated restarts because the terminal tries to draw power from Ethernet (lines 38–44, 83–97). For LAN shutdown, disconnect the dongle at the terminal first and note the port. Removing adapter power while the dongle remains connected can cause repeated restarts. Reuse the same port in the prescribed sequence when next turning on the terminal. If the terminal restarts unexpectedly or behaves erratically while connected to LAN, check the cables, disconnect the dongle first and reconnect in order using that port (lines 168–173, 234–238).
>
> Wi-Fi startup now specifies one USB-C port and shutdown requires unplugging the cable at the terminal. The reboot procedure now names Admin & Settings, already listed for Power in September’s menu table (2026-09-15 lines 143–156, 174–179 and 2026-12-27 lines 155–170, 191–196).
>
> The 2026-10-14 wiki summary overstated the maintenance trigger as prolonged idleness and generalized the company support session procedure to all remote assistance (lines 22–23). Both manuals describe a possible 10–20 minute maintenance call at first startup or after prolonged power-off. After unsuccessful self-service troubleshooting, company support staff may ask the operator to select Start session on the terminal and enter a passcode, enabling those staff to see and interact with the terminal screen. Adyen Support may also assist remotely, but neither manual specifies its session procedure (2026-09-15 lines 141, 203–213 and 2026-12-27 lines 153, 220–230). Inspection, boarding, cellular failover and connection tests remain materially unchanged (2026-09-15 lines 45–74, 114–137 and 2026-12-27 lines 48–77, 126–149).

## Related

- [[adyen]] · [[adyen-android-terminals]] · [[adyen-payment-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This dated SFO1 manual covers physical setup and operation of Adyen's **SFO1 payment terminal**, which combines a customer-facing display and payment terminal. It is a countertop, pole- or wall-mountable device, separate from a merchant phone running Mobile POS and from an NYC1 reader paired to a phone. The separate Adyen Android-terminal catalog lists SFO1 as a Datecs Android 13 model in its 2026-09-15 snapshot; that catalog warns model availability varies by region. The manual is operational guidance, not proof of current supply, account eligibility, cardholder PIN support or payment success. See [[adyen-payment-terminals]] and [[adyen-android-terminals]].

### Key takeaways · 2026-09-15

- Before use, check that the box is unopened, match the device serial number to the box, and inspect for missing screws, extra wires or labels, holes, or attached objects. If Customer Area access is available, also match the box serial number to the order and check the carrier delivery record. The manual says to contact Adyen Support **immediately** if any check fails. See raw § Inspect the terminal (lines 59–74).
- Initial setup connects power through the adapter for Wi-Fi or through the separately ordered Ethernet-to-USB-C dongle for LAN, configures the network, and then follows either the Customer Area one-time-password route or **Board the terminal → select store → Confirm**. The manual says boarding can take up to 30 minutes; if the boarding option is absent, wait for a platform sync (stated average three hours) and try again. See raw §§ Supplied components, Get started and Connect to your network (lines 23–57, 76–117).
- Wi-Fi and Ethernet LAN are documented network routes. The manual describes preinstalled eSIM cellular failover when internet connectivity fails and says cellular can be used to board; it does not give a current coverage guarantee. After boarding, changing Wi-Fi under **Settings → Network** requires a passcode. See raw § Connect to your network (lines 76–117).
- The **PSP connection** diagnostic checks the terminal's link to Adyen. The manual says a red **Receiving data** cross paired with **No Error** can still mean a successful platform connection. For a POS system, run **Terminal API** and **Endpoints** diagnostics; the latter tests four URLs. A successful diagnostic is a point-in-time connectivity check, not an authorization, capture or settlement result. See raw §§ Test the payments platform connection and Test the POS system connection (lines 119–137).
- The dated menu table lists Device info and Diagnostics without passcodes, **Admin & Settings** for the separate Configuration, Network, Software and Power menus, and **Transactions** for History and Totals. Yet its Device info description also says software version can be updated there; the manual does not reconcile that no-passcode listing with the protected Software menu, so do not infer that every software-update path has the same passcode requirement. Totals includes viewing, printing **and resetting** transaction totals; History can reprint receipts for approved transactions. A remote troubleshooting session requires an operator to select **Start session** and enter a passcode, giving support screen visibility and interaction. See raw §§ Payment terminal menus and Troubleshooting (lines 158–183, 199–213).
- On power-up after a long idle period, a maintenance call may take 10–20 minutes. The contactless troubleshooting note says the original power adapter matters because NFC may malfunction with another adapter, and directs hardware diagnosis from the terminal. See raw §§ Turn on/off and Troubleshooting tips (lines 139–156, 215–225).

### Detail locators · 2026-09-15

- Raw §§ Supplied components, Get started and Inspect the terminal: SFO1 identity, mounts, boarding choices and tamper escalation (lines 23–74).
- Raw §§ Connect to your network and connection tests: power, dongle, Wi-Fi, eSIM and point-in-time diagnostics (lines 76–137).
- Raw §§ Payment terminal menus, Device info and Troubleshooting: protected settings, totals reset, store display and assisted session (lines 158–225).

### Related · 2026-09-15

- [[adyen-payment-terminals]] — model-specific physical-terminal route.
- [[adyen-android-terminals]] — dated Android-terminal model catalog and on-terminal app boundary.
- [[adyen-terminal-management]] — fleet assignment and configuration outside this manual.
- [[adyen-mobile-pos]] — merchant-phone in-person route, distinct from SFO1.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/sfo1-user-manual/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/user-manuals/sfo1-user-manual/2026-09-15|SFO1 user manual, fetched 2026-09-15]]
