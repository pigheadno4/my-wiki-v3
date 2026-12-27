---
title: "Stripe — Shell and API Explorer"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workbench/shell"
raw_files:
  - "stripe-workbench-shell-2026-11-07.md"
tags: [stripe, workbench]
---

## Overview

The November 7, 2026 Workbench guide described how to use the browser-based Shell to listen for account events and build API requests with API Explorer. Shell was read-only in live mode. Creating, modifying or deleting API objects required a sandbox. (L9–L22, L24–L32)

## Key takeaways and detail locators

- The guide directed signed-in Dashboard users to open Workbench from the Developers menu and select Shell. It distinguished the browser session from the Stripe CLI, which could receive and trigger webhook events on a local machine using a local listener. (L16–L22)
- Running `stripe listen` in Shell listened for incoming webhook events for the signed-in user’s Stripe account. The guide opened a second pane for API requests alongside the listener. (L24–L38)
- The sandbox example created a product with a name and description and copied its `id` from the response. In API Explorer, selecting `Products` and `Update` and entering that `id` as a path argument loaded the existing product’s properties. (L34–L54)
- Editing the optional `description` populated Shell with the update command. Pressing Enter executed it. The monthly amounts were descriptive text, and the example showed no change to a billing price. **Print SDK code** displayed equivalent code in the selected language. (L43–L48, L55–L56)
- The command table covered documentation and Dashboard navigation, session output, keyboard shortcuts, available Stripe CLI commands and signed-in user details. (L58–L70)

## Related

- [[stripe]]
- [[stripe-workbench]]

## Raw Sources

- [[raw/stripe-workbench-shell-2026-11-07|workbench/shell · 2026-11-07]]
