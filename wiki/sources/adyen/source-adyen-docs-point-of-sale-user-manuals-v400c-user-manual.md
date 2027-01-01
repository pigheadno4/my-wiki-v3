---
title: "V400c Plus user manual | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/v400c-user-manual"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/v400c-user-manual/2026-12-27.md"
  - "adyen/docs/point-of-sale/user-manuals/v400c-user-manual/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminals, v400c-plus, hardware]
---

## Overview

The 2026-12-27 V400c Plus manual covers setup and operation of existing terminals. New orders are unavailable. Adyen repairs existing units until April 2029 and recommends ordering the S1F4Pro with Bluetooth base station instead (lines 19–20).

## Key takeaways

Inspect the packaging and terminal for tampering and match their serial numbers. With Customer Area access, also verify the order serial number and carrier delivery. Contact Support immediately if any check fails (lines 69–84).

Insert paper, connect the rear dongle cable, power on and configure Ethernet or Wi-Fi. Use the dongle’s ETH port for Ethernet. Incorrect cabling can severely damage the terminal (lines 49–57, 86–114). Select Board the terminal, choose the store and confirm. Boarding can take up to 30 minutes. If the option is missing, retry after the next synchronization, which averages three hours (lines 59–61).

Check PSP connection for Successful status. Only POS-integrated setups also require Terminal API and four-URL Endpoints tests (lines 63–65, 130–148).

For standalone use, the Payment button needs no passcode. Normal payment and the special payments menu under Transactions require its passcode. Refund and MOTO refund require the Refunds passcode (lines 191–203). Reset starts a new totals period. The previous report remains accessible. Contact Support for scheduled daily resets (lines 221–241).

> [!info] Documentation changes
> The wiki identifies a dated change in replacement advice. Adyen recommended ordering the P630 on 2026-09-15 (line 20) and the S1F4Pro with Bluetooth base station on 2026-12-27 (line 20). Both notices say new V400c Plus orders were already unavailable. Both state that Adyen repairs existing units until April 2029. Neither dates the order cutoff or the change in recommendation. The 2026-10-14 wiki summary called the dongle supplied. Both manuals instruct operators to connect its cable without listing it among supplied components (2026-09-15 lines 36–41, 53 and 2026-12-27 lines 36–41, 53). The same summary understated the Refunds passcode requirement as conditional. Both tables require it for standalone Refund and MOTO refund and distinguish passcode-protected Normal payment under Transactions from the passcode-free Payment button (2026-09-15 lines 193–203 and 2026-12-27 lines 193–203).

## Related

- [[adyen]] · [[adyen-payment-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's V400c Plus physical-terminal manual, captured 2026-09-15, covers inspection, receipt-paper and power setup, Ethernet/Wi-Fi connection, store boarding, point-in-time connectivity diagnostics, menus, totals and receipts. Its captured discontinuation notice says V400c Plus is unavailable for new orders, existing-device repairs continue until April 2029, and P630 is the suggested replacement. These are dated statements, not proof of present ordering, repair eligibility, device support, certification or successful payment execution. See [[adyen]], [[adyen-payment-terminals]], and [[adyen-terminal-management]].

### Key takeaways · 2026-09-15

- Before use, inspect the unopened shipping box and intact tamper tape; compare box and terminal serial numbers, and, if Customer Area access is available, compare the order's serial number and carrier delivery record. Inspect the device for missing screws, extra wires or labels, holes, or attached/inserted items. Adyen says to contact Support immediately if any check fails.
- Initial setup inserts a 57 × 40 mm receipt-paper roll, connects the supplied dongle at the terminal's rear, powers the unit from its supply, configures Ethernet LAN or Wi-Fi, then uses **Board the terminal** to choose and confirm a store. The guide says boarding can take up to 30 minutes; if the option is absent, wait for the next Adyen synchronization (average three hours in this snapshot). A setup instruction is not evidence that a particular device is assigned, boarded or ready to accept payments.
- Ethernet uses the dongle's **ETH** port. The guide warns that wrong cable/port choices, including the RS232 port, may severely damage the terminal. After boarding, Wi-Fi changes use **Settings > Network** and a passcode. First power-on or power-on after a long outage may trigger maintenance/configuration/software synchronization lasting 10–20 minutes; power-on uses the supply, reboot uses protected **Settings > Power**, and power-off disconnects the supply.
- The **PSP connection** diagnostic checks connection to Adyen's platform. For POS-integrated use, separate **Terminal API** and four-URL **Endpoints** diagnostics check the POS path; standalone use skips that POS-system test. A displayed **Successful** is a result at test time, not proof of sustained connectivity, payment authorization or settlement. Device info exposes model, serial, IP, software/configuration versions, merchant account and store for diagnosis.
- The captured menu table says Settings network/software/configuration/power need Admin & Settings passcode, while Transactions history/totals and standalone special payments use the Transactions passcode; standalone Refund or MOTO refund can require Refunds passcode. Those menu labels do not establish feature enablement. A **Totals** reset starts a new reporting period and previous-period totals are no longer shown as current; automatic daily reset requires Support. The manual also gives receipt reprint steps. It notes common Android/non-Android menu structure from software 1.90, with older non-Android menus possible.

### Detail locators · 2026-09-15

- Discontinuation notice and supplied components: raw lines 15–43; [[raw/adyen/docs/point-of-sale/user-manuals/v400c-user-manual/2026-09-15#Get started|Get started]] gives the initial sequence.
- Shipment/device tamper checks and Support escalation: [[raw/adyen/docs/point-of-sale/user-manuals/v400c-user-manual/2026-09-15#Inspect the terminal|Inspect the terminal]] (raw lines 69–84).
- Paper, dongle Ethernet/RS232 damage warning, Wi-Fi and post-boarding passcode: raw lines 86–128 under **Insert the receipt paper roll** and **Connect to your network**.
- PSP, Terminal API and Endpoints diagnostics: raw lines 130–148; [[raw/adyen/docs/point-of-sale/user-manuals/v400c-user-manual/2026-09-15#Turn on/off|Turn on/off]] for maintenance and power effects.
- Menus and passcodes, Device info, Totals reset and receipt reprint: raw lines 169–252. The separate menu-access and standalone guides linked there remain navigation for detailed eligibility and passcode administration.

### Related · 2026-09-15

- [[adyen-payment-terminals]] — physical-terminal model and safety hub.
- [[adyen-terminal-management]] — assignment, boarding and fleet configuration.
- [[adyen-standalone-terminals]] — separately documented terminal-initiated transaction scope.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/v400c-user-manual/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/user-manuals/v400c-user-manual/2026-09-15|Adyen V400c Plus user manual, 2026-09-15 snapshot]]
