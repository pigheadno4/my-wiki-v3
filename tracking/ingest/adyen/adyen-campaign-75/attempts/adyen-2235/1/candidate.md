---
title: "Adyen Docs: Assign terminals in Customer Area"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/managing-terminals/assign-terminals"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-12-27.md"
  - "adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-management, customer-area, terminal-assignment]
---

## Overview

Adyen’s 2026-12-27 guide covers Customer Area assignment and reassignment for Terminal API and standalone terminals. Assign the terminal to a store or a merchant account representing a store, then board the physical device. Customer Area users need Merchant POS Terminal Management Admin, Merchant POS Terminal Support or Manage terminals (lines 19–40).

## Key takeaways

Adyen adds shipped terminals to company inventory. Use the matching test or live Customer Area to assign one or more terminals to the same store or return a terminal to inventory. For bulk assignment, follow the CSV instructions under Bulk reassignment and correct upload errors before submitting (2026-12-27, lines 44–94).

Before moving a boarded terminal to another store, check that the destination store or merchant account has active payment methods or reassignment will fail. Keep the terminal on with stable internet to receive its new configuration (lines 98–100, 111–117).

The old configuration remains until the automatic maintenance call every three hours. To clear it immediately, ensure WebSockets are enabled before reassignment and the connection is active, or manually update configuration afterward. Board again when prompted. The temporary reassignmentInProgress status resolves when the terminal receives its new configuration (lines 100–107, 116–119).

> [!info] Documentation changes
> The 2026-09-15 guide listed Merchant POS Terminal Management Admin and Manage terminals for Customer Area assignment (lines 37–39). The 2026-12-27 guide also lists Merchant POS Terminal Support (lines 37–40). Both retain the same integration scope, inventory, test/live and CSV routes (2026-09-15, lines 19–29, 37, 43–93 and 2026-12-27, lines 19–29, 37, 44–94).
>
> The 2026-09-15 wiki summary overstated the initial assignment flow by describing assignment generally as a move from company inventory. The September guide describes inventory for shipped devices and also allows store selection during boarding and Management API assignment (2026-09-15, lines 19–29, 43–45, 63–65). December preserves those distinctions (2026-12-27, lines 19–29, 44–46, 64–66).
>
> September described up to three hours for reassignment, WebSockets enabled beforehand and manual updates for non-Android terminals (2026-09-15, lines 99–110). December identifies the three-hour maintenance cycle and specifies immediate configuration removal with an active WebSocket connection or a manual update after reassignment. It omits the non-Android qualifier without establishing Android support (2026-12-27, lines 100–107). December also makes active destination payment methods an explicit prerequisite for boarded-terminal reassignment, retains power, connectivity and reboarding requirements, and adds an API route and temporary status guidance (2026-09-15, lines 97–116 and 2026-12-27, lines 98–119). The wiki distinguishes the maintenance call that ends the described wait from receipt of the new configuration that resolves reassignmentInProgress. The guide does not establish that these events coincide (2026-12-27, lines 100, 117–119).

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide, last modified 2024-08-19 and captured 2026-09-15, explains initial terminal assignment and reassignment through Customer Area for Terminal API or standalone payment terminals. Assignment sends a terminal from company inventory to a store or merchant account representing a store; the physical terminal must then be boarded. The page also points to assignment during boarding and Management API automation, but its detailed steps are for Customer Area. See [[adyen-terminal-management]], [[adyen-standalone-terminals]], and [[adyen]].

### Key takeaways · 2026-09-15

- Adyen adds shipped terminals to the **Inventory** of the company account. A user with **Merchant POS Terminal Management Admin** or **Manage terminals** Customer Area role can select terminals in **Devices > Device list > Terminals** and reassign them to a store, or back to inventory. Use the test Customer Area for a test terminal and live Customer Area for a live terminal. Pre-assignment by itself is not physical boarding or payment readiness.
- Customer Area also offers **Bulk reassignment** by CSV for many terminals or stores. The guide directs users to the Customer Area file-description and example links; it does not specify a durable CSV schema in this source.
- A terminal already boarded to an old store keeps that store's configuration until it synchronizes with Adyen. It then removes that configuration and displays **Board the terminal**, after which staff must board it again to obtain the new configuration. Keep the device powered on with stable internet; the guide says reassignment can take up to three hours because platform synchronization occurs every three hours.
- For faster effect, the guide points to enabling WebSockets **before** reassignment, or manually updating configuration for **non-Android** terminals. These are conditional routes, not proof of immediate completion. The device's observed state and boarding must be checked before using it at the new store.
- Assignment is a fleet-management action. The page does not report payment outcomes, hardware order creation, or current account-specific authorization. Management API assignment and manual boarding have separate linked procedures.

### Detail locators · 2026-09-15

- Three assignment routes, integration scope, Customer Area roles: [[raw/adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-09-15#Requirements|Requirements]] and the introduction immediately above it.
- Company inventory, environment selection and single-store assignment steps: [[raw/adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-09-15#Assign a terminal from your Customer Area|Assign a terminal from your Customer Area]].
- CSV file-instructions route and upload flow: [[raw/adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-09-15#Assign terminals in bulk|Assign terminals in bulk]].
- Old-store configuration, synchronization timing, WebSockets/non-Android alternatives and reboarding: [[raw/adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-09-15#Reassign boarded terminals|Reassign boarded terminals]].

### Related · 2026-09-15

- [[adyen-terminal-management]] — fleet administration and Management API route.
- [[adyen-standalone-terminals]] — standalone payment solution supported by this assignment guide.
- [[adyen-terminal-api]] — integrated POS payment messages, distinct from Customer Area assignment.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/managing-terminals/assign-terminals/2026-09-15|Adyen Assign terminals, 2026-09-15 snapshot]]
