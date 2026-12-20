---
title: "November 2026 Connect embedded Terminal hardware shop"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-shop"
raw_files:
  - "stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md"
tags: [stripe, connect, embedded-components, terminal]
---

## November 2026 Connect embedded Terminal hardware shop

The embedded storefront lets connected accounts browse available [[stripe|Stripe]] hardware, view details and complete checkout. Its orders appear in the same account’s [[source-stripe-terminal-order-and-return-readers#November 2026 Connect embedded Terminal hardware order history|Terminal hardware order history]]. Enable Terminal hardware shop configurations in the platform Dashboard before using the component. By default connected accounts can buy any Terminal reader available in their country. Stripe links separate settings for restricting hardware SKUs. [Storefront and catalog](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L5-L11) · [Dashboard prerequisite and reader scope](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L63-L65)

Enable `components.terminal_hardware_shop` in the connected account’s Account Session. The sample uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. After ConnectJS initialization, render `ConnectTerminalHardwareShop` in React. Optional JavaScript `setOnCheckoutFinished` or React `onCheckoutFinished` registers a no-argument callback when checkout finishes. The capture supplies no payment, fulfillment or shipment outcome. The demo differs from production and gives Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Demo](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L13-L13) · [Account Session example](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L15-L27) · [Render and callbacks](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L29-L61)

## Related Pages

- [[stripe-terminal-hardware-orders#Ordering]]
- [[source-stripe-api-account-sessions#Summary]]
- [[source-stripe-terminal-order-and-return-readers#November 2026 Connect embedded Terminal hardware order history]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07|Connect embedded Terminal hardware shop]]
