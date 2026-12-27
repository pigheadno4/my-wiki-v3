---
title: "Stripe Terminal: Stripe Reader S700/S710 Accessories"
type: source
date_ingested: 2026-04-23
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/stripe-reader-s700-s710/accessories"
raw_files:
  - "stripe-terminal-payments-stripe-reader-s700-s710-accessories-2026-11-07.md"
  - "stripe-terminal-s700-s710-accessories-2025.md"
tags: [stripe, terminal, in-person, card-reader, s700, s710, hardware, accessories, dock, hub, ethernet]
date_updated: 2026-12-22
---

## November 2026 · terminal/payments/stripe-reader-s700-s710/accessories

The November 7, 2026 accessories guide covered the S700/S710 Case, Dock, power adapter, cable and stand options. It also documented Stripe Reader Hub compatibility with the S700, S710 and T600 and clarified which applications could access connected peripherals.

> [!warning] Contradiction
> The April 23, 2026 guide said the Hub connected peripherals to a separate POS device. The November guide said that for standard SDK or server-driven integrations, only an Apps on Devices application running on the reader could access Hub peripherals. A separate POS device could not access them through the Hub (L25).

- The Hub provided 10/100M Ethernet and two USB-A ports. Connecting a compatible reader activated its communication ports. Stripe warned that alternative hubs might cause unreliable communication or charging. The compatibility list named the S700, S710 and T600 for the Hub (L25, L31–35).
- The Hub supplied power through a built-in six-foot USB-C cable. Stripe recommended the reader’s supplied adapter for full power capabilities without specifying a Hub wattage. Both USB-A ports shared 1A in total. High-power peripherals such as printers required their own power source, and some charging protocols might be unsupported (L27–29).
- The S700/S710 Dock accommodated readers with or without the Case and provided continuous power and USB pass-through to the reader. It could be combined with the Hub. The reader used internet connectivity for payments and did not support payment connectivity over USB (L53, L67–75).
- The Dock excluded the USB-C power cable. The reader included a right-angle cable suitable for the Dock and a region-specific adapter. The guide described replacement adapter ordering through the Dashboard (L77–89, L115).
- The Case allowed tap, chip and swipe access and protected against countertop-height drops (L11–13). Stripe recommended a third-party stand (L119).
- The two regional availability lists lacked reader labels, so their model-specific applicability remained undetermined (L8).

## Stripe Terminal: Stripe Reader S700/S710 Accessories

Official accessory lineup for the Stripe Reader S700/S710.

## Key Takeaways

### Accessory lineup

| Accessory | Purpose | Key specs |
| --- | --- | --- |
| **Case** | Drop protection at countertop height | Exposes all ports (headphone, USB, volume); compatible with Dock |
| **Hub** | I/O expansion | 10/100M Ethernet + 2× USB-A (1A shared); 6ft USB-C cable built-in; 27W via S700/S710 adapter |
| **Dock** | Countertop display + power | Magnetic attachment + locking nut; 3 countertop mount points; power + USB pass-through; front/rear cable exit |
| **Power Adapter** | Charging | 20W; region-specific (US/UK/EU/AU); replaceable via Dashboard |
| **Stand** | Countertop mounting | No first-party stand — Stripe recommends third-party vendors |

### Critical Hub distinction

> The Hub connects peripheral devices (barcode scanner, printer, cash drawer) to **your POS device** (tablet, cash register) — NOT to the Stripe Reader S700/S710.

Hub USB-A power limit: 1A shared across both ports. High-power peripherals (printers) must have their own power source.

### Critical Dock rule

> The Dock does **not** support payment connectivity through USB. The reader must use its internet connection for payments even when docked.

The Dock provides: countertop mounting (magnetic + locking nut + 3 screw points), continuous power, USB pass-through to POS device. Dock cable exits: front or rear options. Dock does not include a USB-C power cable — use the cable included with the reader.

### Dock + Hub combination

Together, Hub + Dock create a complete countertop I/O solution:
- Dock: power + countertop mount
- Hub: Ethernet + USB peripherals connected to POS

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-stripe-reader-s700-s710-accessories-2026-11-07|terminal/payments/stripe-reader-s700-s710/accessories · 2026-11-07]]

- [[stripe-terminal-s700-s710-accessories-2025]] — verbatim S700/S710 accessories page
