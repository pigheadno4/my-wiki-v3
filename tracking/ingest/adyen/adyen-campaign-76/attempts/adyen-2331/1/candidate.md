---
title: "Adyen e280 payment terminal user manual"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/user-manuals/e280-user-manual"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/user-manuals/e280-user-manual/2026-12-27.md"
  - "adyen/docs/point-of-sale/user-manuals/e280-user-manual/2026-09-15.md"
tags: [adyen, point-of-sale, payment-terminals, e280, hardware]
---

## Overview

The December 27, 2026 manual covers setup and maintenance of the physical e280 payment terminal. Adyen marks it discontinued for new orders and recommends AMS1 instead (lines 15–20).

## Key takeaways

Inspect the seal, match the device and box serial numbers and check for tampering. With Customer Area access, also verify the order serial number and carrier delivery. Contact Adyen Support immediately if any check fails (lines 66–81).

Use Adyen’s USB-C cable and a 5V DC, 1A charger, sold separately. Charge for at least four hours while continuing setup. Connect to Wi-Fi, select Board the terminal, choose the store and confirm. Allow up to 30 minutes. If the option is missing, retry after the next platform synchronization, averaging three hours (lines 38–58, 87–96, 176–188).

Check PSP connection, then Terminal API and Endpoints for the POS system. A red Receiving data mark with No Error still indicates a successful platform connection (lines 112–130).

Transactions requires its passcode for Totals and History. The common menu structure applies from software 1.90 (lines 213–218).

The wiki identifies a handling gap. The e280 battery cannot be replaced, yet generic return instructions exclude faulty batteries and require local disposal. The manual gives no e280 removal procedure (lines 44, 170–174).

> [!info] Documentation changes
> On 2026-09-15, Transactions listed report printing, approved receipt reprinting and standalone payment options. Its Transactions passcode list named Normal payment and the special payments menu. Refund and MOTO refund required the Refunds passcode. A separate standalone Payment button started a normal payment without a passcode (lines 213–225). On 2026-12-27, the table explicitly requires the Transactions passcode for Totals and History, retains report viewing and reset and stored transaction viewing, and omits printing, standalone controls and the Refunds passcode instructions (lines 213–216). September did not specify access for Totals and History. These edits establish neither a permissions change nor feature removal. Both captures retain the software 1.90 menu boundary (September line 227, December line 218). The October 14 wiki locator overstated the passcode requirement for powering off. Both captures require it for Settings > Power and also describe holding the physical power button for 5–20 seconds until the display turns off (2026-09-15 and 2026-12-27, lines 145–150). The October 14 wiki also presented the battery guidance as a definite conflict. Both captures say the e280 battery cannot be replaced and give generic disposal and return precautions without explaining e280 removal (both dates, lines 44 and 170–174). The wiki finds an unresolved handling question, not an instruction to remove the battery.

## Related

- [[adyen]] · [[adyen-payment-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's e280 user manual, captured 2026-09-15, describes inspection, charging, Wi-Fi setup, store boarding, connection diagnostics, battery care, menus and support for this physical payment terminal. The page marks e280 **discontinued and unavailable for new orders** and recommends AMS1 instead. This model-specific [[adyen-payment-terminals]] guide is distinct from merchant-phone [[adyen-mobile-pos]] solutions and mobile card-reader pairing. Its dated operational instructions do not prove current account/device availability, certification status, or payment authorization.

### Key takeaways · 2026-09-15

- **Inspect before use.** Check the shipping seal, order/box/device serial numbers, carrier delivery confirmation where available, and signs of physical tampering. If any check fails, contact Adyen Support immediately.
- **Power and battery are model-specific.** The manual lists a supplied USB cable but no charger, specifies a 5V DC, 1A charger, and says the e280 battery cannot be replaced. Let it charge for at least four hours during initial setup. Use the Adyen-provided charging cable; improper insertion or strain can damage the USB-C socket. For long storage, the page recommends cool, dry conditions, 40–70% charge, and six-month leakage/swelling checks. The later, generic battery-care text warns against packing a faulty battery in a terminal return and calls for local disposal, but this conflicts with the e280-specific statement that its battery cannot be replaced. For an e280 battery failure or return, seek Adyen Support or the linked battery-management guidance for model-specific handling; the manual does not explain how an e280 owner could remove that battery.
- **Board after connecting Wi-Fi.** Select a store when boarding; the page says boarding can take up to 30 minutes. If the Board option is absent, wait for the next platform synchronization (given as an average of three hours) and try again. After boarding, changing Wi-Fi through Settings > Network requires a passcode. After long downtime, maintenance synchronization or software update at startup can take 10–20 minutes.
- **Connection checks are point-in-time diagnostics.** The PSP connection test checks the terminal's Adyen platform link. The Terminal API and Endpoints tests check the POS-system path; the Endpoints test covers four URLs. A successful diagnostic is not proof of payment success or continuing connectivity.
- **Menu and access scope matter.** Settings for Configuration, Network, Software and Power require Admin & Settings passcode, while Device info and Diagnostics do not. Standalone Normal payment, special payment options and refunds have their own stated passcode gates; the manual places the Payment button under a no-passcode row. The described common Android/non-Android menu structure applies from terminal software 1.90; earlier devices may show the old non-Android menu. Totals can be reset from Transactions, so treat that menu action as changing the terminal's totals report.

### Detail locators · 2026-09-15

- Raw opening and `## Get started` (lines 15–64): discontinued notice, supplied items, charger and nonreplaceable battery, charging, Wi-Fi, boarding and tests.
- Raw `## Inspect the terminal` (lines 66–81): shipment and device tamper checks and immediate Support escalation.
- Raw `## Connect to your network` and diagnostic sections (lines 83–130): Wi-Fi, post-boarding passcode, PSP/Terminal API/Endpoints tests and their status fields.
- Raw `## Turn on/off`, `### Maintain battery performance`, and `## Use the USB-C charging cable` (lines 132–189): startup synchronization, passcode to power off, storage, faulty battery handling and cable care.
- Raw `## Payment terminal menus` and `## Device info` (lines 191–241): passcode table, standalone payment controls, transaction-history and totals actions, software 1.90 menu boundary and device identification fields.
- Raw `## Troubleshooting` (lines 243–255): self-service route and information to supply Adyen Support.

### Related · 2026-09-15

- [[adyen-payment-terminals]] — physical terminal hardware hub.
- [[adyen-terminal-management]] — fleet ordering, boarding and configuration route.
- [[adyen-terminal-api]] — POS messaging and diagnostics context.
- [[adyen-mobile-pos]] — separate merchant-device payment route.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/user-manuals/e280-user-manual/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/user-manuals/e280-user-manual/2026-09-15|e280 user manual, fetched 2026-09-15]]
