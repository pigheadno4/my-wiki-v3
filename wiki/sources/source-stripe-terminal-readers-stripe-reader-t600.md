---
title: "Stripe — Reader T600 product reference"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/readers/stripe-reader-t600"
raw_files:
  - "stripe-terminal-readers-stripe-reader-t600-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 reference described the Reader T600 as an Android smart reader for countertop and pole-mounted checkout. It covered integration options, payment sounds, diagnostics, power requirements, software maintenance, regional firmware versions and hardware specifications (L11–L15, L17–L135).

## Key takeaways and detail locators

- The guide listed JavaScript, iOS, Android and React Native SDK compatibility, with SDK connections over the internet, LAN or handoff. It recommended server-driven integration when the POS ran on a separate device and offline card collection was unnecessary (L11–L15).
- A successful tap produced one long, high-pitched beep. A failed tap produced two short, low-pitched beeps. Chip payments were silent for either outcome. A failed swipe produced two short beeps, and the table marked swipe success as inapplicable (L17–L24).
- Stripe recommended running built-in diagnostics first. The menu covered DNS, Stripe connectivity, Terminal events, Wi-Fi and hardware. A failed Stripe connectivity test prevented payment processing and software updates. The guide provided separate network and update troubleshooting steps (L32–L53, L63–L75).
- The T600 had no battery. Stripe recommended 20 W and the supplied AC adapter. For computer power, the USB-C port had to support 20 W. Stripe explicitly warned against using USB-A for power (L55–L61).
- Stripe managed automatic updates while the reader was idle. Missing a required update could prevent payment acceptance. The daily midnight restart served PCI compliance, and the reader disconnected from the POS app each morning. Leaving power connected scheduled updates for midnight in the assigned location’s time zone. Disconnecting power overnight could defer an update until power returned. Rebooting manually checked for updates (L77–L81).
- The November table listed reader app `2.44.1.0`, firmware `1.00.06.00` and ROM `2.2.22` for US, CA, AU, MY/SG, NZ, GB, FI, FR, AT/BE/CZ/DK/IE/IT/LU/NL/NO/PT/ES/SE/CH and PL. Regional configuration identifiers appear in the individual rows (L91–L96, L98–L103). HK listed app `2.45.9.0`, firmware `1.00.07.01`, configuration `szzz_hk_v3` and ROM `3.0.20.1` (L97). The separate history dated `1.00.06.00` to August 4, 2026 and supplied no release date for the HK firmware. These rows do not establish live market availability (L105–L114).
- Stripe described all listed versions as PCI compliant. The PCI identifier encoded ROM first and firmware second. The guide mapped `STT6x-11-22404-10016` to ROM `2.2.4.4` and firmware `1.00.00.16`, with `00` for the final ROM pair when the ROM had only three components (L85–L89).
- The specifications listed Android 15, an 8-inch display, 4 GB RAM, 64 GB storage, Wi-Fi and Ethernet through an optional hub. They identified end-to-end encryption, P2PE readiness and PCI 6.x. The front camera was marked for future support. Dimensions, mounting options and other hardware details appear in the same table (L116–L135).

> [!warning] Contradiction
> The Terminal concept’s general requirement for more than 50% battery charge before installing updates cannot apply to the battery-free T600. The product guide instructed users to keep it connected to power for automatic updates (L57–L61, L79–L81).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-readers-stripe-reader-t600-2026-11-07|terminal/readers/stripe-reader-t600 · 2026-11-07]]
