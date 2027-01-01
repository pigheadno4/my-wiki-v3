---
title: "Adyen · S1F4Pro with Bluetooth base station"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/s1f4pro-with-bt-base"
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/s1f4pro-with-bt-base/2026-12-27.md"
tags: [adyen, payment-terminals, docs]
---

## Overview

Adyen’s December 27, 2026 manual explains how to set up the S1F4Pro payment terminal with its separately ordered Bluetooth base station. The base provides Ethernet access for fixed countertop use while docked or mobile use within Bluetooth range after pairing. It charges the terminal whenever docked (lines 15–40).

## Key takeaways

The S1F4Pro requires software v1.135.2 or later to work with the Bluetooth base. The barcode scanner button is nonfunctional. An Android app on the terminal can initiate camera scanning if your organization has implemented it (lines 29–42).

Before setup, verify the shipping box and security tape, match the terminal serial number to the box and inspect the device for tampering. If you have Customer Area access, also check the order serial number and carrier delivery confirmation. Contact Adyen Support immediately if any check fails (lines 67–82).

Insert the paper roll, power the base with the supplied cable and plug, dock the terminal and hold the power button until the display turns on. Allow at least four hours of charging while continuing setup. Select the language, configure the connection and confirm or correct the store assignment. If the store screen is missing, wait for the next Adyen synchronization, averaging three hours, and retry. Initial startup or startup after prolonged inactivity may include a 10–20 minute maintenance call (lines 31–35, 44–65, 84–98).

Connect the base to power first, then attach Ethernet. Green indicates power and blinking blue indicates readiness to pair. The terminal’s Network menu requires the Admin & Settings passcode. For fixed countertop use, enable Settings → Network → Ethernet, choose Static or DHCP for your network and dock the terminal. Look for Base station detected and keep it docked (lines 143–170, 263–269).

For mobile use, enable Settings → Network → Bluetooth and choose Static or DHCP under IP settings. Check for blinking blue, dock the terminal and select Pair now after detection. Solid blue accompanies the start of pairing. Wait for both Paired and Connection successful before undocking. The terminal disconnects outside Bluetooth range and reconnects automatically if it returns within 10 minutes. After 10 minutes, dock it to reconnect (lines 172–192).

To disconnect manually, select the base under Connected devices → Saved devices and choose Disconnect. To reconnect, enable Bluetooth and dock if automatic reconnection fails. Restarting the terminal restores Bluetooth automatically while it remains paired. Forget removes the pairing and requires pairing again. Loss of the base connection can trigger automatic cellular failover (lines 194–223).

Under Settings → Diagnostics, check PSP connection for Successful. A red cross for Receiving data with No Error still indicates a successful platform connection. For POS system use, also check Terminal API and Endpoints, including the four endpoint URLs. These tests establish connectivity at test time and do not demonstrate payment authorization or settlement (lines 225–243).

The manual lists Apps under Admin & Settings and says opening it executes scheduled app installations or removals. The wiki flags a potential conflict with the general menu guidance on model availability. Confirm availability before relying on Apps for this variant (lines 245–269). For standalone use, the Payment button starts a normal payment without a passcode. History, Totals and New transaction require the Transactions passcode. The table specifies the Refunds passcode for New transaction → Refund. It lists MOTO refund separately without explicitly extending that additional requirement to it. These are menu access instructions and establish no transaction authentication exemptions (lines 270–280, 321–324).

Resetting Totals starts a new reporting period and leaves the previous report accessible. Contact Adyen Support for automatic daily resets at a specified hour. Kiosk mode hides navigation and settings and transaction controls for unattended use. Airplane mode requires Support enablement and the Network passcode. Its steps describe turning off Wi-Fi, Bluetooth and cellular and restoring previous connections when switched off (lines 263–269, 298–319, 326–356).

For long-term storage, keep batteries at 40–70 percent in a cool, dry location away from heat and sunlight. Check every six months for swelling or leakage and recharge as needed. Dispose of faulty batteries under local regulations and exclude them from terminal returns because of leakage and thermal discharge risks. Always use the supplied Adyen charging cable, inspect the cable and socket for debris and avoid bending, sideways pressure or excessive force (lines 104–141).

For ordinary faults, try the troubleshooting documentation first. Your company’s support staff or Adyen Support may offer remote assistance. Starting a session and entering a passcode lets support staff see and interact with the terminal screen. Have the merchant account, terminal serial number and applicable transaction PSP reference ready for Adyen Support (lines 358–372).

> [!info] Scope and limitations
> The December 27 guide says the S1F4Pro can switch automatically to cellular if it loses the Bluetooth base connection. It refers to the separate S1F4Pro manual for failover details and does not establish that cellular service is enabled or that failover will succeed on a particular terminal (lines 221–223).

## Related

- [[adyen]] · [[adyen-payment-terminals]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/s1f4pro-with-bt-base/2026-12-27|December 27, 2026 snapshot]]
