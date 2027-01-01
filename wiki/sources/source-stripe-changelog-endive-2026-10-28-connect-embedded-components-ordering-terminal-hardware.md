---
title: "Stripe — Adds Connect embedded components for buying Terminal hardware"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-connect-embedded-components]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/connect-embedded-components-ordering-terminal-hardware"
raw_files:
  - "stripe-changelog-endive-2026-10-28-connect-embedded-components-ordering-terminal-hardware-2026-12-29.md"
---

## December 29, 2026 · Adds Connect embedded components for buying Terminal hardware

Stripe’s October 28, 2026 Endive release adds two Connect embedded components. Platforms can embed `terminal-hardware-shop` so connected accounts can discover and order Terminal hardware directly from Stripe, and `terminal-hardware-orders` so they can view order history and manage orders.

The platform must enable Terminal hardware shop configurations in Dashboard settings before configuring an Account Session and rendering the shop. API version `2026-10-28.endive` adds `terminal_hardware_orders` and `terminal_hardware_shop` to both Account Session creation parameters and the returned object’s `components` field. For the REST upgrade, use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect. The language-specific upgrade instructions document a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-connect-embedded-components-ordering-terminal-hardware-2026-12-29|Adds Connect embedded components for buying Terminal hardware, December 29]] · What’s new, lines 9–14. Impact, line 18. Changes, lines 20–68. Upgrade, REST API lines 72–81 and SDK instructions lines 83–158.

## Related

[[stripe]] · [[stripe-connect-embedded-components]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-connect-embedded-components-ordering-terminal-hardware-2026-12-29|December 29, 2026 · Adds Connect embedded components for buying Terminal hardware]]

