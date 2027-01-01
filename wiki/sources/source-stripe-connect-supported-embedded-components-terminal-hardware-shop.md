---
title: "November 2026 Connect embedded Terminal hardware shop"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-shop"
raw_files:
  - "stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md"
tags: [stripe, connect, embedded-components, terminal]
---

## December 29, 2026 · Terminal hardware shop

Stripe’s embedded Terminal hardware shop lets connected accounts browse and order hardware directly from Stripe. Orders appear in the Terminal hardware orders component.

- First enable Terminal hardware shop configurations in the platform Dashboard. Connected accounts can buy any reader available in their country by default. The platform can restrict which SKUs appear.
- Enable `components.terminal_hardware_shop.enabled` when creating the connected account’s Account Session. Use v1 or request private preview access for v2. After initializing ConnectJS, render `ConnectTerminalHardwareShop` in React. The optional checkout callback signals checkout completion only.

On 2026-11-07, the guide showed only `/v1/account_sessions` with `2026-10-28.preview` (lines 15–25). On 2026-12-29, the v1 example uses `2026-12-16.preview` and retains `embedded_connect_beta=v2`. The guide adds a private preview `/v2/core/account_sessions` JSON example using `2026-12-16.preview` (lines 17–47). The Dashboard prerequisite, country-based reader selection and optional checkout callbacks remain unchanged (2026-11-07 lines 51–65, 2026-12-29 lines 73–87).

Evidence — [[raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-12-29|Terminal hardware shop, December 29]] · Lines 7–13 cover the storefront and demo caveat, 17–47 cover Account Sessions v1 and private preview v2, 49–83 cover rendering and callbacks, and 85–87 cover Dashboard configuration and SKU restrictions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded Terminal hardware shop

The embedded storefront lets connected accounts browse available [[stripe|Stripe]] hardware, view details and complete checkout. Its orders appear in the same account’s [[source-stripe-terminal-order-and-return-readers#November 2026 Connect embedded Terminal hardware order history|Terminal hardware order history]]. Enable Terminal hardware shop configurations in the platform Dashboard before using the component. By default connected accounts can buy any Terminal reader available in their country. Stripe links separate settings for restricting hardware SKUs. [Storefront and catalog](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L5-L11) · [Dashboard prerequisite and reader scope](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L63-L65)

Enable `components.terminal_hardware_shop` in the connected account’s Account Session. The sample uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. After ConnectJS initialization, render `ConnectTerminalHardwareShop` in React. Optional JavaScript `setOnCheckoutFinished` or React `onCheckoutFinished` registers a no-argument callback when checkout finishes. The capture supplies no payment, fulfillment or shipment outcome. The demo differs from production and gives Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Demo](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L13-L13) · [Account Session example](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L15-L27) · [Render and callbacks](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07.md#L29-L61)

## Related Pages

- [[stripe-terminal-hardware-orders#Ordering]]
- [[source-stripe-api-account-sessions#Summary]]
- [[source-stripe-terminal-order-and-return-readers#November 2026 Connect embedded Terminal hardware order history]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-12-29|December 29, 2026 · Terminal hardware shop]]

- [[raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-11-07|Connect embedded Terminal hardware shop]]
