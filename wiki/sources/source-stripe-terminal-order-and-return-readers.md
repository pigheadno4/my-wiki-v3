---
title: "Stripe Terminal: Place Hardware Orders"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/fleet/order-and-return-readers"
raw_files:
  - "stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-12-29.md"
  - "stripe-terminal-fleet-order-and-return-readers-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-11-07.md"
  - "stripe-api-terminal-hardware-orders-create-2026-11-07.md"
  - "stripe-api-terminal-hardware-products-2026-11-07.md"
  - "stripe-api-terminal-hardware-shipping-methods-list-2026-11-07.md"
  - "stripe-api-terminal-hardware-shipping-methods-object-2026-11-07.md"
  - "stripe-api-terminal-hardware-skus-list-2026-11-07.md"
  - "stripe-api-terminal-hardware-skus-object-2026-11-07.md"
  - "stripe-terminal-fleet-order-and-return-readers-2026-11-07.md"
  - "stripe-terminal-order-and-return-readers-2025.md"
tags: [stripe, stripe-terminal, hardware, fleet, orders, returns, api, shipping]
---

## December 29, 2026 · Terminal hardware orders

The Stripe Connect Terminal hardware orders component lets connected accounts view and manage orders they placed, including purchases through the Terminal hardware shop. Orders placed by the platform through the Hardware Ordering API belong to the platform and stay out of the connected account’s history.

Connected accounts can filter and page through orders, inspect items, payment and shipping details, track shipments when tracking information is available, and start or review eligible returns or warranty claims. The demo differs from live use. Stripe gives Custom accounts without Stripe Dashboard access as an example that requires no user authentication in production.

The platform enables `components.terminal_hardware_orders.enabled` for the connected account when creating an Account Session through v1 or private-preview v2. Request access for v2. After creating the session and initializing Connect.js, render the component in the front end. The React example uses `ConnectTerminalHardwareOrders` inside `ConnectComponentsProvider`.

November 7, 2026 showed only `/v1/account_sessions` with `2026-10-28.preview` and `embedded_connect_beta=v2` in the example (lines 27–37). December 29, 2026 labels that route v1, updates the example to `2026-12-16.preview`, retains `embedded_connect_beta=v2` and adds a private-preview `/v2/core/account_sessions` route with an access request link (lines 27–59). The v2 reference link specifies `2026-11-18.preview`, while the sample request uses `2026-12-16.preview` (lines 45–50). Both captures retain the same order visibility and management conditions (lines 9–25) and Connect.js rendering instructions (November lines 39–58, December lines 61–80). The added route does not establish a mandatory migration or general availability.

Evidence — [[raw/stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-12-29|Terminal hardware orders, December 29]] · December 29, 2026, lines 9–19 for actions and demo scope, lines 21–25 for order ownership, lines 27–59 for Account Sessions v1 and private-preview v2, and lines 61–80 for Connect.js and React.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## December 29, 2026 · Place hardware orders

Stripe automatically refunds an Undeliverable Terminal hardware order and sends a notification to the shipping email address when one or more items could not be delivered. A customer-initiated return follows a separate refund process.

- Authorized Dashboard users can cancel a Pending order. Orders remain Pending for at least 30 minutes. Cancellation ends at Ready to ship.
- For eligible Dashboard orders placed and shipped within supported countries, authorized users can select **Return items** when the order is Shipped or Delivered. Returns require original packaging and all accessories within 30 days of purchase. Contact Stripe Support for later returns or when self-service is unavailable.
- Stripe refunds a customer return when its distribution facility receives the package. Credit card funds can take up to 10 days to return. Shipping fees are refunded on the first initiated return.
- The Hardware Orders API preview requires a beta header on requests and version configuration on webhook endpoints. The December guide pairs `2026-12-16.endive` with `terminal_hardware_orders_beta=v5`.

On November 7, 2026, the Undeliverable row described only the failure to deliver one or more items. On December 29, 2026, the row also documents an automatic order refund and notification to the shipping email address. Both captures show the transition from Shipped to Undeliverable and describe general status updates to `shipping.email` (November 7 and December 29, lines 38–43 and 333). The captures do not establish when the refund policy took effect or how long an Undeliverable refund takes. The Hardware Orders API request header and webhook version example changed from `2026-10-28.endive` on November 7 to `2026-12-16.endive` on December 29, retaining `terminal_hardware_orders_beta=v5` (both captures, lines 234 and 355).

Evidence — [[raw/stripe-terminal-fleet-order-and-return-readers-2026-12-29|Place hardware orders, December 29]] · December 29, 2026, Track and cancel orders, lines 27–48, especially line 38. See lines 60–107, 115–119 and 136–142 for returns, lines 201–210 for permissions, and lines 234, 333 and 353–364 for API versioning, shipping email and webhooks.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May and November 2026 [[stripe|Stripe]] Terminal guide covers Dashboard ordering, tracking and eligible returns, plus order creation, retrieval and listing through the Hardware Orders API preview. The 2026-11-07 capture adds preregistration for eligible smart readers and device-level webhook outcomes. See [[stripe-terminal-hardware-orders]] for the fleet workflow.

## Key Details

**Ordering** — Buy pre-certified readers and accessories in Dashboard → Terminal → Shop or through the Hardware Orders API preview. Both guides state a limit of 10,000 of each item in a single order. Contact Stripe sales for volume discounts.

**Order statuses** — Pending lasts at least 30 minutes and allows Dashboard cancellation. Ready to ship ends cancellation. The order becomes Shipped when tracking is available. The November capture includes the v4 state diagram with branches from Pending to Canceled and from Shipped to Delivered or Undeliverable.

**Shipping** — Stripe lists eligible destinations, excluded territories, cutoff times and signature thresholds. Hardware ships to physical addresses. Destination determines available standard, express or priority options. Stripe selects freight for large orders. Terminal Connect platforms can specify a connected account's eligible physical destination address. The chart lists 40 destinations in both captures, with example signature thresholds above 500 USD in the US and 400 EUR at many European destinations.

**Permissions** — Support Specialist and View Only cannot place or cancel Dashboard orders. View Only cannot initiate self-service returns.

## Preregister Smart Readers

The 2026-11-07 guide describes selecting one Terminal location per order when ordering eligible smart readers. Edit that location on the hardware order details page until serial numbers are available. Stripe then automatically registers eligible readers to the selected location. For an order spanning multiple locations, wait for serial numbers and register each reader individually by serial number. Other registration methods are covered by [[source-stripe-terminal-register-readers]].

## Returns

Eligible Dashboard users can start self-service returns from **Return items** for Dashboard orders placed and shipped within the guide's listed countries when the order is Shipped or Delivered. The 30-day window starts at purchase and requires original packaging and accessories. The first initiated return refunds shipping fees. Stripe issues a refund when the distribution facility receives the package. Credit card funds can take up to 10 days to return.

> [!warning] Dated self-service scope
> The 2026-05-01 guide lists 33 self-service countries, including Gibraltar (`GI`). The 2026-11-07 guide lists 32 and omits `GI`, which remains in both shipping tables. The captures leave the effective date and account-specific eligibility unresolved. When self-service is unavailable, use **Contact support** on the Dashboard order and keep the original packaging and accessories within the 30-day window. The guide directs returns past 30 days to Stripe Support.

## Hardware Orders API Preview

Sales assesses preview eligibility. The guide requires a Stripe Account manager, agreement to monthly invoice billing and acknowledgment that timely integration updates may be needed. Retrieve available SKUs and shipping methods with the `country` filter. The shipping method must be available for the shipping address's country, and all SKUs and shipping methods must share a provider. Query availability dynamically. The optional order preview validates and estimates taxes without creating an order. The guide then shows order creation, retrieval and listing.

- **2026-11-07** — `Stripe-Version: 2026-10-28.endive;terminal_hardware_orders_beta=v5`.
- **2026-05-01** — `Stripe-Version: 2026-04-22.dahlia;terminal_hardware_orders_beta=v5`.

The guide also requires version configuration for webhook endpoints and gives the matching dated header as its example. Both captures list six `terminal.hardware_order.*` events for order states. November adds `terminal.hardware_order_device.registered` and `terminal.hardware_order_device.registration_failed` for automatic registration attempts on eligible devices when the account has API preview access. Each event's `data.object` is the Hardware Order Device. Use its device ID, serial number and hardware order relationship to correlate the result.

Status update helpers are sandbox-only. The changelog documents a historical duplicate `terminal.hardware_order.shipped` event when v3 and v4 webhooks are enabled in the same mode, and maps v4 `ready_to_ship` to v3 `shipped`. Both captures pair their API version with beta v5 and mark v1–v3 deprecated.

- [[raw/stripe-api-terminal-hardware-orders-object-2026-11-07]] — Terminal Hardware Order object fields for payment types, purchase order and status.

- [[raw/stripe-api-terminal-hardware-orders-2026-11-07]] — Hardware Orders family, operation map and separate test helpers.

- [[raw/stripe-api-terminal-hardware-orders-list-2026-11-07]] — List Terminal Hardware Orders and use the documented filtering and pagination scope.

- [[raw/stripe-api-terminal-hardware-orders-preview-2026-11-07]] — Preview a Terminal Hardware Order. Exact request fields and fixture breakdown are in the capture.

- [[raw/stripe-api-terminal-hardware-orders-cancel-2026-11-07]] — Cancel a Hardware Order through the dated API. The guide describes the separate Dashboard route.

- [[raw/stripe-api-terminal-hardware-orders-retrieve-2026-11-07]] — Retrieve a Hardware Order by ID.

- [[raw/stripe-api-terminal-hardware-orders-test-mode-mark-ready-to-ship-2026-11-07]] — Test helper that marks a Hardware Order ready to ship.

### November 2026 Create Terminal Hardware Order API

The [November 7 Create reference](https://docs.stripe.com/api/terminal/hardware_orders/create) documents `POST /v1/terminal/hardware_orders`. Supply `hardware_order_items`, `payment_type`, `shipping`, and `shipping_method`. Success returns a `TerminalHardwareOrder`. The optional `po_number` is capped at 15 characters and appears on the packing slip, shipping label, and monthly billing invoice (Create raw lines 91–114).

The example sends `Stripe-Version: 2026-10-28.endive; terminal_hardware_orders_beta=v5` with `payment_type=monthly_invoice` and illustrates a `livemode=true` order in `pending`. The request declares `payment_type` required, but its “Possible enum values” list is empty (Create raw lines 96–99). `monthly_invoice` appears in the sample request (Create raw line 17), and the capture does not establish the full set of writable values. The fixture gives a response shape, with eligibility and fulfillment outside its scope (Create raw lines 11–27, 52–89, and 96–99).

### November 2026 Terminal Hardware Products API

The [November 7 Products reference](https://docs.stripe.com/api/terminal/hardware_products) defines a Terminal Hardware Product as a category of similar devices. SKUs represent variations within that Product, which can differ by shipping country. The reference illustrates this with the WisePOS E Product and its US and UK SKUs (Products raw lines 17–19).

- [[raw/stripe-api-terminal-hardware-products-retrieve-2026-11-07|Retrieve a Terminal Hardware Product]] — lookup by Product ID.
- [[raw/stripe-api-terminal-hardware-products-list-2026-11-07|List Terminal Hardware Products]] — Product collection. Omitting `status` defaults to `available`.

The Product routes are a catalog. Use country-specific SKU and shipping-method discovery for ordering availability (Products raw lines 7–19 and the preview guide above).

- [[source-stripe-api-terminal-hardware-products-object]] — Hardware Product object and modeling scope separate from its SKUs.

### November 2026 List Terminal Hardware Shipping Methods API

The [November 7 Shipping Methods List reference](https://docs.stripe.com/api/terminal/hardware_shipping_methods/list) documents `GET /v1/terminal/hardware_shipping_methods`. Supply a two-letter ISO country code. Optional `name` and `provider` select the shipping option and provider. Optional `status` defaults to `available`. Unavailable methods can no longer be used for order creation (Shipping Methods List raw lines 42–86).

Use the `ending_before` and `starting_after` object ID cursors to paginate. `limit` accepts 1–100 and defaults to 10, and `data` contains Shipping Method objects (Shipping Methods List raw lines 47–51, 76–77, and 88–90).

The example uses `Stripe-Version: 2026-10-28.endive; terminal_hardware_orders_beta=v5` with `country=US` and illustrates a standard method. Its estimated delivery window is fixture data (Shipping Methods List raw lines 9–40).

- [[raw/stripe-api-terminal-hardware-shipping-methods-2026-11-07]] — Country-specific Terminal Hardware Shipping Methods List and Retrieve operation map. See individual methods for expected delivery fields.

- [[raw/stripe-api-terminal-hardware-shipping-methods-retrieve-2026-11-07]] — Retrieve one Terminal Hardware Shipping Method by ID.

- [[source-stripe-terminal-order-and-return-readers#November 2026 Terminal Hardware Shipping Method Object]] — Shipping Method object, country and expected-delivery scope.

### November 2026 Terminal Hardware Shipping Method Object

The [November 7 Shipping Method object reference](https://docs.stripe.com/api/terminal/hardware_shipping_methods/object) defines `terminal.hardware_shipping_method` with the country where the method is available, its name, and nullable provider. The estimated delivery window contains minimum and maximum dates. Stripe says those dates are estimates without a delivery guarantee (Shipping Method object raw lines 24–34 and 285–309).

Status `available` permits new orders. An `unavailable` method can no longer be used for order creation. Nullable `unavailable_after` is the Unix timestamp after which the method becomes unavailable. When absent, the reference says Stripe has no plans to make it unavailable. The example's available US standard method and null cutoff illustrate the object. The country enum describes the schema (Shipping Method object raw lines 9–22, 32–283, and 311–321).

### November 2026 List Terminal Hardware SKUs API

The [November 7 SKUs List reference](https://docs.stripe.com/api/terminal/hardware_skus/list) documents `GET /v1/terminal/hardware_skus`. A two-letter ISO country code is required. Optional `product`, `provider`, and `status` narrow the results. `status` defaults to `available`; unavailable SKUs can no longer be used for order creation (SKUs List raw lines 41–73).

Pagination uses `ending_before` and `starting_after`. `limit` ranges from 1 to 100 and defaults to 10. The response `data` contains SKU objects. The reference points to List Country Specs for available codes (SKUs List raw lines 43–50, 63–64, and 75–77).

The `2026-10-28.endive; terminal_hardware_orders_beta=v5` example queries US and illustrates one SKU with `orderable=100` and no cutoff. This is sample data, with current inventory and access outside its scope. See [[#November 2026 List Terminal Hardware Shipping Methods API]] for the separate country-filtered shipping lookup (SKUs List raw lines 9–39).

- [[raw/stripe-api-terminal-hardware-skus-2026-11-07]] — Terminal Hardware SKU family and dynamic availability lookup.

- [[raw/stripe-api-terminal-hardware-skus-retrieve-2026-11-07]] — Retrieve a Terminal Hardware SKU by SKU ID.

- [[source-stripe-terminal-order-and-return-readers#November 2026 Terminal Hardware SKU Object]] — SKU orderable maximum, provider and status-cutoff fields.

### November 2026 Terminal Hardware SKU Object

The [November 7 SKU object reference](https://docs.stripe.com/api/terminal/hardware_skus/object) defines `terminal.hardware_sku` with a price, country, supported lowercase currency, expandable Product ID, and nullable provider. `orderable` is the maximum quantity of that SKU that can be ordered. It changes over time with inventory and other constraints. This API field is separate from the Dashboard order limit above (SKU object raw lines 23–35, 287–288, and 442–454).

An `available` SKU can be used for new orders. An `unavailable` SKU can no longer be used for order creation. Nullable `unavailable_after` is the Unix cutoff after which the SKU becomes unavailable. When the cutoff is absent, the reference says Stripe has no plans to make it unavailable. The US fixture’s `orderable=100` is illustrative. See [[#November 2026 List Terminal Hardware SKUs API]] for the list operation (SKU object raw lines 9–21 and 456–466).

## November 2026 Connect embedded Terminal hardware order history

The component shows orders placed by the connected account, including orders from its Terminal hardware shop. Orders placed by the platform through the Hardware Ordering API belong to the platform and are absent from the connected account’s history. The shipping destination in the separate ordering guide and the ordering account answer different questions. See [[stripe-terminal-hardware-orders#Ordering|Terminal hardware ordering]]. [Order ownership and visibility](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-11-07.md#L21-L25)

- [[source-stripe-connect-supported-embedded-components-terminal-hardware-shop#November 2026 Connect embedded Terminal hardware shop]] — Separate hardware shop guide for the connected-account shopping surface.

Connected accounts can filter and page through orders, review items and payment, shipping and tracking details, track shipments when information is available, and start or review eligible returns or warranty claims. The capture establishes no specific return or warranty eligibility or order outcome. [History and conditional actions](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-11-07.md#L5-L17)

Enable `components.terminal_hardware_orders` in the connected account’s Account Session. The example uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;` for the embedded session. Initialize Connect.js and render `ConnectTerminalHardwareOrders` inside the React provider. The November demo differs from production and gives Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Demo scope](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-11-07.md#L19-L19) · [Session and rendering](../../raw/stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-11-07.md#L27-L58)

## Related

- [[stripe-terminal-hardware-orders]] — ordering, shipping, returns and the Hardware Orders API preview
- [[stripe-terminal]] — Terminal fleet management

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-12-29|December 29, 2026 · Terminal hardware orders]]

- [[raw/stripe-terminal-fleet-order-and-return-readers-2026-12-29|December 29, 2026 · Place hardware orders]]

- [[raw/stripe-api-terminal-hardware-orders-create-2026-11-07|Create Terminal Hardware Order API, captured 2026-11-07]]
- [[raw/stripe-api-terminal-hardware-products-2026-11-07|Terminal Hardware Products API family, captured 2026-11-07]]
- [[raw/stripe-api-terminal-hardware-shipping-methods-list-2026-11-07|List Terminal Hardware Shipping Methods API, captured 2026-11-07]]
- [[raw/stripe-api-terminal-hardware-shipping-methods-object-2026-11-07|Terminal Hardware Shipping Method object, captured 2026-11-07]]
- [[raw/stripe-api-terminal-hardware-skus-list-2026-11-07|List Terminal Hardware SKUs API, captured 2026-11-07]]
- [[raw/stripe-api-terminal-hardware-skus-object-2026-11-07|Terminal Hardware SKU object, captured 2026-11-07]]
- [[raw/stripe-terminal-fleet-order-and-return-readers-2026-11-07|2026-11-07 Stripe Terminal hardware orders guide]] — full guide with preregistration, device webhooks and updated return list
- [[raw/stripe-terminal-order-and-return-readers-2025|2026-05-01 Stripe Terminal hardware orders guide]] — full earlier guide with shipping table, prior preview header and historical return list
- [[raw/stripe-connect-supported-embedded-components-terminal-hardware-orders-2026-11-07|Connect embedded Terminal hardware order history]]
