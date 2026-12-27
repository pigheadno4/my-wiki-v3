---
title: "Stripe — Troubleshooting the Stripe app for Cegid"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/cegid/troubleshooting"
raw_files:
  - "stripe-use-stripe-apps-cegid-troubleshooting-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide covered payment reversals, connectivity recovery, cache checks and diagnostics for the Stripe app for Cegid Retail Y2.

## Key takeaways and detail locators

- Cegid Retail Y2 version 21 removed `ssleay32.dll` and `libeay32.dll` from the core installation. The app installer placed them in `C:\Program Files (x86)\mwcApps\Lib` by default. If moved, their new directory could be specified in the register’s EPT debug settings (L13–L15, L92–L95).
- When a basket was only partly paid and the cashier confirmed **Yes** to abort on leaving the payments screen, Cegid reversed all payments made so far. A recap showed each cancellation and its status (L19–L21).
- To prevent duplicate payment references, the guide recommended enabling **ReceiptRef** under **Register Settings** > **Peripherals** to generate a sequential counter of configurable length for each payment (L25–L27).
- For terminal-connected devices, the guide recommended checking cables and lights. For freestanding devices, an authorized person should check WiFi connectivity, and the PED and Terminal reader should share a network. If WiFi was lost and the PED could not reconnect, the guide directed staff to use the backup payment process and report the fault (L33–L41).
- If the PED and reader remained connected to WiFi and the router but the router lost internet access, **Yes** on the connection error retried the connection. **No** closed Cegid so staff could reopen Front Office in standalone mode. Staff could also accept a standalone mode prompt and retry the connection later. In that mode, the PED stayed connected to Cegid and card payments could continue, potentially more slowly (L45–L53).
- A successful online transaction created a cache file in the **Local Stripe directory** configured under EPT Communications. If no file existed, the guide advised attempting a transaction once online. If files existed, it advised checking that register settings had been exported and retrying the transaction (L57–L61).
- Selecting **cancel** on the PED triggered a cancellation alert. The cashier then needed to follow the backup process (L65–L67).
- When Stripe requested additional logs, only a Y2 user with the relevant access rights could enable Customer Service View in Front or Back Office preferences to reveal the app’s **Debug** tab. The guide described file and console logging levels and directed the user to send logs and reproduction steps to Stripe Support (L71–L90).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-cegid-troubleshooting-2026-11-07|use-stripe-apps/cegid/troubleshooting · 2026-11-07]]
