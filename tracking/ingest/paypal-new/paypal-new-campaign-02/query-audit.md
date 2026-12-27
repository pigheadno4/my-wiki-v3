# P02 retrieval audit

Each group received up to three assigned guides and both dated versions with two fixed questions per guide. The audit used the installed pages and verified evidence. It measures assisted retrieval on the named documents.

All routes start at [the root index](../../../../wiki/index.md) and continue through [the PayPal index](../../../../wiki/paypal-index.md). For a curated guide the next steps are the reciprocal concept and source. For every page the coordinator checked the variant, URL, hash and sibling filenames. The input records list related sources and additional evidence. Two FX checks also recorded qualifications about inconsistent quote fields and a change in how the number of holding currencies is described. Both passed. The primary December 26 capture was read in full, with representative line numbers recorded for each pair.

## Positions 1–3

[Route and search evidence](queries/q01-03/454401221750/input.json) · [Audit responses](queries/q01-03/454401221750/answer.json)

### 1. PayPal developer portal · Use Disputes API

[disputes](../../../../wiki/concepts/disputes.md) → [source-paypal-portal-api-disputes](../../../../wiki/sources/paypal/source-paypal-portal-api-disputes.md)

**PASS**  Which December 26 PayPal developer portal route covers Use Disputes API and what is its scope?

[[paypal-index]] → [[disputes]] → [[source-paypal-portal-api-disputes]]. The December 26, 2026 guide at https://developer.paypal.com/api/disputes covers programmatic dispute retrieval, lifecycle-dependent responses, resolution and server-side webhook verification. It displays SDKv6 and API v6 badges while documenting /v1/customer/disputes endpoints. Merchants need a PayPal developer account, configured accounts and environment, a valid access token and appropriate permissions.

**PASS**  Which lifecycle stages does the guide distinguish and how does a merchant determine the available actions?

The four dispute_life_cycle_stage values are INQUIRY, CHARGEBACK, PRE_ARBITRATION and ARBITRATION. INQUIRY applies only to internal non-receipt or significantly-not-as-described disputes. Either party can escalate within 20 days, otherwise an unresolved inquiry closes as canceled. Merchants can opt out through PayPal or their account manager. External and non-merchandise disputes proceed directly to claims. CHARGEBACK denotes PayPal's claim stage, distinct from a card chargeback. PRE_ARBITRATION is the first merchant appeal and ARBITRATION is the second following denial of the first. Missing the first appeal period leaves the case resolved. Missing the second returns it to resolved PRE_ARBITRATION. PayPal adjudicates internal claims within 10 days. For external cases the issuer adjudicates the first two claim stages and the card network adjudicates ARBITRATION. RESOLVED is a status possible at any stage. Retrieve GET /v1/customer/disputes/{ID} using the listed dispute_id and inspect the HATEOAS links, lifecycle stage, status and allowed_response_options. An OPEN inquiry has no action. An inquiry awaiting the seller can permit messaging, offers, acceptance, escalation, evidence or return acknowledgement. Claim stages awaiting the seller can permit evidence, acceptance, offers, eligible appeals or return acknowledgement. UNDER_REVIEW permits supporting information in claim stages. Waiting for the buyer and RESOLVED have no actions in the table, although the appeal section specifically requires checking for an appeal link after a buyer-favorable resolution. Check reason, evidence_type, REQUESTED_FROM_SELLER and seller_response_due_date because missing the deadline risks automatic buyer-favorable closure. December clarifies that messaging alone leaves an inquiry awaiting the seller while required evidence remains outstanding. Accelerated Response applies only to notified eligible merchants, with an initial 10-day documentation window and escalation-dependent exceptions. Return acknowledgement requires the buyer to ship and report the return, with evidence requirements determined by the acknowledgement type and mandatory flags.

[disputes-2026-12-26.md](../../../../raw/paypal-new/api/disputes-2026-12-26.md#L6) lines 6, 11, 13, 16, 20, 26, 27, 35, 37, 39, 41, 43, 49, 53, 59, 61, 63, 67, 69, 71, 77, 79, 81, 87, 89, 95, 96, 97, 98, 99, 100, 102, 114, 118, 120, 122, 130, 235, 245, 247, 395, 396, 397, 398, 399, 400, 402, 403, 404, 416, 417, 421, 422, 423, 424, 425, 426, 718, 780, 782, 788, 789, 790, 858, 864, 872, 875, 876 · [July version](../../../../raw/paypal-new/api/disputes-2026-07-15.md)

### 2. PayPal developer portal · Package tracking with the Orders v2 API

[paypal-order-tracking](../../../../wiki/concepts/paypal-order-tracking.md) → [source-paypal-portal-api-orders-v2-track-orders-integrate](../../../../wiki/sources/paypal/source-paypal-portal-api-orders-v2-track-orders-integrate.md)

**PASS**  Which December 26 PayPal developer portal route covers Package tracking with the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-order-tracking]] → [[source-paypal-portal-api-orders-v2-track-orders-integrate]]. The December 26, 2026 overview at https://developer.paypal.com/api/orders-v2/track-orders/integrate covers Orders v2 package tracking for captured orders involving physical goods paid for with PayPal. It explains shipment association, item-level disputes, eligibility for earlier release of held funds, reserve benefits and payer notifications. Push notifications require the payer's device permission. Tracking emails are enabled with notify_payer=true. Legacy integrations outside Orders v2 are directed to the separate Add Tracking API v1 overview.

**PASS**  How does Orders v2 represent a shipment split between two packages and when can tracking be added?

A shipment split between two packages uses two trackers, one per package. Each tracker associates its own tracking number and carrier with the captured payment, optionally identifying the items in that package. For example, the jacket and boots can have separate trackers so the payer sees each package's status and can dispute an individual item. Create the order with item details, obtain payer approval, capture payment and submit tracking as each package ships. Tracking is available only for captured orders. Repeating the same capture ID and tracking number does not create another tracker. December explicitly documents these eligibility and duplicate-handling rules, which the July overview did not specify.

[integrate-2026-12-26.md](../../../../raw/paypal-new/api/orders-v2/track-orders/integrate-2026-12-26.md#L6) lines 6, 12, 16, 18, 22, 24, 25, 26, 27, 29, 33, 35, 36, 37, 39, 43, 45, 49, 51 · [July version](../../../../raw/paypal-new/api/orders-v2/track-orders/integrate-2026-07-15.md) · [Related integrate-2026-12-26.md](../../../../raw/paypal-new/api/tracking/track-orders/integrate-2026-12-26.md)

### 3. PayPal developer portal · Add tracking information with the Orders v2 API

[paypal-order-tracking](../../../../wiki/concepts/paypal-order-tracking.md) → [source-paypal-portal-api-orders-v2-track-orders-use](../../../../wiki/sources/paypal/source-paypal-portal-api-orders-v2-track-orders-use.md)

**PASS**  Which December 26 PayPal developer portal route covers Add tracking information with the Orders v2 API and what is its scope?

[[paypal-index]] → [[paypal-order-tracking]] → [[source-paypal-portal-api-orders-v2-track-orders-use]]. The December 26, 2026 implementation guide at https://developer.paypal.com/api/orders-v2/track-orders/use covers creating an itemized Orders v2 order, obtaining approval, capturing payment, adding package trackers and optionally updating or permanently canceling them. Tracking supports payer updates and qualifies held funds for early release. The sandbox walkthrough requires seller and payer accounts and an access token. Production requires the live host and live credentials.

**PASS**  What must happen before tracking is added and how can a tracker later be changed or canceled?

Create the order with item details, direct the payer to the payer-action link, obtain approval and capture payment. Verify that the capture itself is COMPLETED and save both the order ID and capture ID. December explicitly requires COMPLETED and returns 422 CAPTURE_STATUS_NOT_VALID otherwise. July inconsistently listed COMPLETED, PARTIALLY_REFUNDED and PENDING while also requiring a completed order. After creating the shipping label, call POST /v2/checkout/orders/{ORDER-ID}/track once per package with capture_id, carrier and tracking_number. Use OTHER with carrier_name_other for an unlisted carrier. Package items and notify_payer are optional. A new tracker returns 201 Created. Repeating the same capture ID and tracking number returns 200 OK without duplication. Save the tracker ID from purchase_units[0].shipping.trackers, which combines the capture ID and tracking number. Use PATCH /v2/checkout/orders/{ORDER-ID}/trackers/{TRACKER-ID} to add or replace notify_payer, replace the entire items array or replace status with CANCELLED, the only supported status change. Success returns 204 No Content. Cancellation is irreversible. Further changes return 422 CANNOT_PATCH_CANCELLED_TRACKER and require adding a new tracker through /track. The separate legacy v1 PUT workflow and five-update limit are outside this guide's scope.

[use-2026-12-26.md](../../../../raw/paypal-new/api/orders-v2/track-orders/use-2026-12-26.md#L6) lines 6, 11, 15, 21, 22, 24, 28, 131, 135, 140, 180, 182, 244, 246, 247, 251, 294, 295, 296, 297, 298, 299, 303, 325, 327, 335, 337, 401, 403, 407, 409, 410, 411, 422, 423, 424, 428, 438, 440, 441 · [July version](../../../../raw/paypal-new/api/orders-v2/track-orders/use-2026-07-15.md) · [Related use-2026-12-26.md](../../../../raw/paypal-new/api/tracking/track-orders/use-2026-12-26.md)

## Positions 4–6

[Route and search evidence](queries/q04-06/65b76998135f/input.json) · [Audit responses](queries/q04-06/65b76998135f/answer.json)

### 4. PayPal developer portal · Use API to create payment links

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-api-payment-links-buttons](../../../../wiki/sources/paypal/source-paypal-portal-api-payment-links-buttons.md)

**PASS**  Which December 26 PayPal developer portal route covers Use API to create payment links and what is its scope?

[[paypal-payment-links]] → [[source-paypal-portal-api-payment-links-buttons]] → https://developer.paypal.com/api/payment-links-buttons. The December 26 guide covers the Payment Links and Buttons v1 REST API for creating, listing, retrieving, fully replacing and permanently deleting reusable links to PayPal-hosted checkout. It supports payment links only and returns no button code. It is available wherever PayPal operates, subject to supported countries and currencies.

**PASS**  How is the call to create a payment link authenticated and what result can be shared?

The merchant needs a PayPal Business account and app credentials with Payment Links & Buttons enabled. Obtain an OAuth 2.0 access token through POST /v1/oauth2/token using the client credentials grant. Send the valid, appropriately scoped bearer token in the Authorization header of POST /v1/checkout/payment-resources with the required product details and return URL. A successful creation returns 201 Created, a resource ID and a shareable checkout URL. Share the href from links[] whose rel is payment_link by text or email, or embed it behind a website button. Creation does not establish that a customer has paid.

[payment-links-buttons-2026-12-26.md](../../../../raw/paypal-new/api/payment-links-buttons-2026-12-26.md#L14) lines 14, 18, 20, 24, 25, 26, 27, 36, 39, 40, 42, 45, 52, 53, 61, 76, 80, 120, 121, 169, 170, 171, 172, 173, 181, 614, 646, 665, 666 · [July version](../../../../raw/paypal-new/api/payment-links-buttons-2026-07-15.md)

### 5. PayPal developer portal · Add Tracking API v1 overview

[paypal-order-tracking](../../../../wiki/concepts/paypal-order-tracking.md) → [source-paypal-portal-api-tracking-track-orders-integrate](../../../../wiki/sources/paypal/source-paypal-portal-api-tracking-track-orders-integrate.md)

**PASS**  Which December 26 PayPal developer portal route covers Add Tracking API v1 overview and what is its scope?

[[paypal-order-tracking]] → [[source-paypal-portal-api-tracking-track-orders-integrate]] → https://developer.paypal.com/api/tracking/track-orders/integrate. The December 26 Add Tracking API v1 overview covers shipment tracking for physical goods paid through PayPal by integrations outside Orders v2. It identifies payments by transaction ID, supports adding tracking for up to 20 transactions per call and covers showing, updating and cancelling tracking. Adding tracking through /v1/shipping/trackers-batch is deprecated. PayPal directs new integrations to Orders v2.

**PASS**  What benefits can the Add Tracking v1 integration provide for sellers and payers?

Sellers should submit tracking numbers as soon as they ship. PayPal can confirm shipments, investigate fraud and resolve payment holds sooner by releasing held sale proceeds after delivery. Tracking helps PayPal determine seller protection eligibility without guaranteeing protection. For an item-not-received claim, sellers should submit tracking promptly. PayPal closes the claim on the seller’s behalf if it confirms delivery to the correct destination. Payers receive updated tracking details on the Transaction Details page, optional tracking emails controlled by notify_buyer and shipping-status push notifications when enabled in their device settings. Payers can manage notification preferences in the PayPal app.

[integrate-2026-12-26.md](../../../../raw/paypal-new/api/tracking/track-orders/integrate-2026-12-26.md#L12) lines 12, 16, 18, 20, 22, 26, 35, 39, 41, 47, 48, 49, 53 · [July version](../../../../raw/paypal-new/api/tracking/track-orders/integrate-2026-07-15.md) · [Related integrate-2026-12-26.md](../../../../raw/paypal-new/api/orders-v2/track-orders/integrate-2026-12-26.md)

### 6. PayPal developer portal · Add tracking information with the Add Tracking API v1

[paypal-order-tracking](../../../../wiki/concepts/paypal-order-tracking.md) → [source-paypal-portal-api-tracking-track-orders-use](../../../../wiki/sources/paypal/source-paypal-portal-api-tracking-track-orders-use.md)

**PASS**  Which December 26 PayPal developer portal route covers Add tracking information with the Add Tracking API v1 and what is its scope?

[[paypal-order-tracking]] → [[source-paypal-portal-api-tracking-track-orders-use]] → https://developer.paypal.com/api/tracking/track-orders/use. The December 26 Add Tracking API v1 implementation guide covers adding transaction tracking with or without tracking numbers, retrieving trackers, updating each tracker up to five times using a full-body PUT and cancelling through the same PUT with status CANCELLED. Adding tracking through /v1/shipping/trackers-batch is deprecated. PayPal recommends Orders v2 for new integrations.

**PASS**  What is needed to add tracking through v1 and which identifier connects it to the payment?

The sandbox prerequisites are seller and payer accounts, an access token and the transaction ID of a completed PayPal transaction. Live use requires live credentials and the live API host. Send an authorized bearer-token POST to /v1/shipping/trackers-batch for up to 20 transactions per call. Each tracker requires transaction_id, which connects it to the payment, and shipment status. Include tracking_number for physical goods and carrier whenever a number is supplied. For an unlisted carrier, use OTHER with carrier_name_other. For the documented numberless flow, omit both tracking_number and carrier. HTTP 200 OK can include partial failures. Check tracker_identifiers and errors, then save each accepted tracker’s self link for later operations. The tracker ID combines the transaction ID with the tracking number or NOTRACKER. Orders v2 order and capture identifiers belong to a separate integration.

[use-2026-12-26.md](../../../../raw/paypal-new/api/tracking/track-orders/use-2026-12-26.md#L11) lines 11, 15, 17, 23, 24, 25, 27, 31, 38, 40, 42, 43, 60, 61, 65, 66, 68, 108, 110, 111, 115, 129, 133, 171, 192, 216, 217, 218, 219 · [July version](../../../../raw/paypal-new/api/tracking/track-orders/use-2026-07-15.md) · [Related use-2026-12-26.md](../../../../raw/paypal-new/api/orders-v2/track-orders/use-2026-12-26.md)

## Positions 7–9

[Route and search evidence](queries/q07-09/f686218147e0/input.json) · [Audit responses](queries/q07-09/f686218147e0/answer.json)

### 7. PayPal developer portal · Create buy button

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-payment-links-buttons-create-buy-button](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-create-buy-button.md)

**PASS**  Which December 26 PayPal developer portal route covers Create buy button and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-create-buy-button]], https://developer.paypal.com/payment-links-buttons/create-buy-button. This no-code UI Editor guide covers creating, embedding and testing single or stacked buy buttons for a specific product or service, with fixed or customer-set pricing. A PayPal Business account and website HTML access are required. A sandbox account is optional.

**PASS**  What must a seller do to get a buy button onto a website after creating it?

After selecting Build it, the seller must embed the generated code on the website. For stacked HTML buttons, place Part 1 once per applicable page in the <head>, or at the top of the <body> if the head is inaccessible, and Part 2 where the buttons should appear in the body. For stacked React buttons, place Part 1 once per applicable page in the head and Parts 2 and 3 at the intended body location. For a single button, paste its one snippet into the body near the product or call to action. Save and publish the site, refresh it, make a test purchase, verify the transaction in PayPal and refund it. Most saved configuration changes apply automatically, but changing the product currency code requires replacing the embedded code.

[create-buy-button-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/create-buy-button-2026-12-26.md#L15) lines 15, 19, 23, 24, 25, 31, 32, 45, 49, 53, 59, 60, 62, 63, 69, 71, 73, 77, 81, 82, 88, 89, 90, 91, 97 · [July version](../../../../raw/paypal-new/payment-links-buttons/create-buy-button-2026-07-15.md)

### 8. PayPal developer portal · Customize your checkout and buttons

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-payment-links-buttons-customize](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-customize.md)

**PASS**  Which December 26 PayPal developer portal route covers Customize your checkout and buttons and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-customize]], https://developer.paypal.com/payment-links-buttons/customize. This no-code UI Editor guide covers payment methods, business branding, stacked, single and cart button styles, and auto-return URLs. Merchants sign in to their PayPal Business account and open Settings from either creation screen under Pay & Get Paid. Auto-return applies across all cart transactions or individually to each Payment Link or Buy Button through its Confirmation tab.

**PASS**  Which payment options and business identity settings can a merchant customize?

Merchants can choose which checkout methods appear, including PayPal, Pay Later, Venmo and Apple Pay. Credit and debit cards are enabled by default. The second stacked button depends on payment methods available in the buyer's region, with Venmo as an example and None available to hide it. Merchants can display their business name and logo and set a homepage URL that customers reach by selecting the logo or home icon. Business name, logo and profile details can be updated in account settings. The guide gives conflicting descriptions of stacked checkout, describing on-site completion while also saying the checkout button redirects buyers to PayPal Checkout. It therefore does not establish that every stacked checkout stays on-site.

[customize-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/customize-2026-12-26.md#L16) lines 16, 20, 24, 25, 26, 30, 32, 36, 37, 38, 39, 41, 47, 48, 49, 53, 62, 66, 87, 89 · [July version](../../../../raw/paypal-new/payment-links-buttons/customize-2026-07-15.md)

### 9. PayPal developer portal · Payment Links and Buttons FAQ

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-payment-links-buttons-faq](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-faq.md)

**PASS**  Which December 26 PayPal developer portal route covers Payment Links and Buttons FAQ and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-faq]], https://developer.paypal.com/payment-links-buttons/faq. The FAQ covers no-code and REST API topics for Payment Links and Buttons, including setup, customization, testing, notifications, button maintenance and payment-link limitations. The separate REST API use-cases guide establishes that the API supports payment links only and does not return button code.

**PASS**  What distinguishes sharing a link from using a button and when would you choose each?

Choose a payment link to collect payments by sharing a URL, especially for in-person or contactless payments without building a website. Choose a payment button when selling a specific product or service through a website where you can embed button code in the page's HTML and provide a direct payment option. Payment links support one-time payments only, with no subscriptions, single-use links or expiration. A reusable link can therefore collect separate one-time payments. International payment-method availability varies by market.

[faq-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/faq-2026-12-26.md#L10) lines 10, 12, 15, 19, 21, 23, 25, 42, 75, 79, 95, 103, 105, 150, 158, 162, 166, 170 · [July version](../../../../raw/paypal-new/payment-links-buttons/faq-2026-07-15.md) · [Related use-cases-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/use-cases-2026-12-26.md)

## Positions 10–12

[Route and search evidence](queries/q10-12/4f5d86986480/input.json) · [Audit responses](queries/q10-12/4f5d86986480/answer.json)

### 10. PayPal developer portal · Manage inventory, variants, and taxes

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-payment-links-buttons-manage-inventory-variants-taxes](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-manage-inventory-variants-taxes.md)

**PASS**  Which December 26 PayPal developer portal route covers Manage inventory, variants, and taxes and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/payment-links-buttons/manage-inventory-variants-taxes, reached through [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-manage-inventory-variants-taxes]]. This no-code UI Editor guide covers inventory tracking, stock alerts, product variations, pricing, shipping address collection, shipping fees, item-level taxes, discounts and handling fees. Where tax-inclusive pricing is required, the item price must already include tax.

**PASS**  How can a merchant handle inventory and product variants when setting up checkout?

Sign in to a PayPal Business Account and select Pay & Get Paid → Create Payment Links and Buttons or Create Shopping Cart Buttons. Under Show More Options, enable Inventory and enter Item ID, Quantity in stock and Alert quantity for low-stock or out-of-stock email notifications. Choose whether customers may buy out-of-stock items. Enable Variants, name each variation and provide up to 10 options per variation. December permits five variations per item, increased from three in July, and supports images and prices only for the first variation’s options. December omits July’s per-transaction quantity cap instructions for One set price, so its continued availability or removal is unconfirmed.

[manage-inventory-variants-taxes-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/manage-inventory-variants-taxes-2026-12-26.md#L6) lines 6, 11, 13, 16, 20, 24, 25, 31, 32, 33, 37, 39, 40, 41, 45, 49, 53, 56, 57, 58, 59, 60, 66, 67, 68 · [July version](../../../../raw/paypal-new/payment-links-buttons/manage-inventory-variants-taxes-2026-07-15.md)

### 11. PayPal developer portal · Share a payment link or QR

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-payment-links-buttons-share-payment-link](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-share-payment-link.md)

**PASS**  Which December 26 PayPal developer portal route covers Share a payment link or QR and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/payment-links-buttons/share-payment-link, reached through [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-share-payment-link]]. This no-code UI Editor guide covers sharing an existing payment link or QR code, testing the resulting PayPal checkout and understanding buyer payment-method availability.

**PASS**  What needs to exist first and how can the same checkout be shared by link or QR code?

A PayPal business account and an existing payment link are required. A sandbox account is optional. Sign in and go to Sales → Payment Links and Buttons. Locate the link and use its three-dot menu → Copy URL to share through email, text, social media or a website. For in-person or offline sharing, use the same link’s three-dot menu → View → QR code → Download QR code. Scanning opens the same payment page. The QR code does not expire, but deleting the underlying link causes scans to show Page not found. Before sharing, verify the product name, price and payment options, complete a low-value live transaction or use a sandbox buyer account, confirm successful payment in Dashboard activity and check the Auto-return URL if configured. Available payment methods depend on buyer country and eligibility.

[share-payment-link-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/share-payment-link-2026-12-26.md#L6) lines 6, 10, 12, 15, 19, 23, 24, 28, 29, 30, 34, 36, 37, 38, 39, 41, 45, 47, 48, 49, 50, 51, 52, 58 · [July version](../../../../raw/paypal-new/payment-links-buttons/share-payment-link-2026-07-15.md)

### 12. PayPal developer portal · Troubleshoot Payment Links and Buttons

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-payment-links-buttons-troubleshooting](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-troubleshooting.md)

**PASS**  Which December 26 PayPal developer portal route covers Troubleshoot Payment Links and Buttons and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/payment-links-buttons/troubleshooting, reached through [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-troubleshooting]]. The guide covers Payment Links and Buttons account access, buyer payment-method eligibility, payment restrictions, button display and integration, and checkout behavior, country and language. Its documented scope includes no-code, REST API and JavaScript SDK v5. For multiple different button IDs, it specifies loading the SDK once per currency per page. Product-specific locale and country overrides affect all buyers.

**PASS**  What should a merchant check if Payment Links and Buttons are missing from the account?

Check whether the merchant is signed in to a PayPal Business account. Payment Links and Buttons are available only to Business accounts. Upgrade the existing account or create a new Business account to gain access. The guide gives no additional remedy specifically for a feature missing from an existing Business account. Account restrictions that prevent payment and website button-rendering failures are separate troubleshooting scenarios.

[troubleshooting-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/troubleshooting-2026-12-26.md#L6) lines 6, 11, 13, 15, 18, 22, 24, 26, 28, 30, 34, 38, 42, 43, 45, 51, 117, 118, 124, 130, 134, 140, 141, 142, 146, 152, 153, 154 · [July version](../../../../raw/paypal-new/payment-links-buttons/troubleshooting-2026-07-15.md)

## Positions 13–15

[Route and search evidence](queries/q13-15/084573262c2a/input.json) · [Audit responses](queries/q13-15/084573262c2a/answer.json)

### 13. PayPal developer portal · Payment Links and Buttons API use cases

[paypal-payment-links](../../../../wiki/concepts/paypal-payment-links.md) → [source-paypal-portal-payment-links-buttons-use-cases](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-use-cases.md)

**PASS**  Which December 26 PayPal developer portal route covers Payment Links and Buttons API use cases and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-use-cases]] → https://developer.paypal.com/payment-links-buttons/use-cases. The REST API v1 guide covers creating, listing, retrieving, fully replacing and permanently deleting payment links for PayPal-hosted checkout. Merchants need a PayPal business account, Payment Links and Buttons enabled under Apps and Credentials, and an OAuth 2.0 access token for each call. PUT preserves the link ID and URL while replacing the configuration. PATCH is unsupported. Despite the product name and DELETE wording, the guide explicitly limits API support to payment links and excludes button code.

**PASS**  What does the guide demonstrate about creating payment links or buttons with POST?

POST /v1/checkout/payment-resources creates a shareable, reusable PayPal-hosted checkout URL using integration_mode LINK, type BUY_NOW and reusable MULTIPLE. The examples demonstrate fixed or variant-specific pricing, a return URL, percentage tax, flat shipping with an additional per-unit charge, shipping-address collection, optional gift messages and a maximum quantity of 10 in the main example. Other examples cover preconfigured account tax and shipping preferences, percentage discounts, handling charged once per line item regardless of quantity, free shipping overriding account rates, and up to two customer input fields with individual required flags. Successful creation returns HTTP 201 Created with JSON containing the active resource, its ID, configuration, timestamps and a links array whose payment_link relation supplies the customer-facing URL. The API does not generate button code. A merchant can place the returned URL behind its own button. December adds the per-unit shipping charge and additional configuration examples relative to July. The separate FAQ cautions against assuming that account-level bulk shipping overrides apply automatically.

[use-cases-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/use-cases-2026-12-26.md#L14) lines 14, 18, 20, 24, 25, 26, 27, 28, 32, 33, 34, 38, 40, 46, 47, 48, 49, 50, 51, 52, 56, 57, 58, 75, 76, 151, 155, 234, 235, 236, 237, 254, 255, 268, 294, 347, 404, 443, 475, 507, 540, 796, 797, 799, 881, 902 · [July version](../../../../raw/paypal-new/payment-links-buttons/use-cases-2026-07-15.md) · [Related payment-links-buttons-2026-12-26.md](../../../../raw/paypal-new/api/payment-links-buttons-2026-12-26.md) · [Related faq-2026-12-26.md](../../../../raw/paypal-new/payment-links-buttons/faq-2026-12-26.md)

### 14. PayPal developer portal · Payouts frequently asked questions

[paypal-payouts](../../../../wiki/concepts/paypal-payouts.md) → [source-paypal-portal-payouts-faqs](../../../../wiki/sources/paypal/source-paypal-portal-payouts-faqs.md)

**PASS**  Which December 26 PayPal developer portal route covers Payouts frequently asked questions and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payouts]] → [[source-paypal-portal-payouts-faqs]] → https://developer.paypal.com/payouts/faqs. This sender-facing PayPal Payouts FAQ covers fees, sending limits, recipient countries, currencies, payment confirmation, tracking, cancellation and missing-payment troubleshooting. It distinguishes request-completion notifications from individual payment records. Only unclaimed payments can be canceled. They expire automatically after 30 days, when PayPal returns the funds to the sender's PayPal account. The FAQ does not specify a payout product tier or API version.

**PASS**  What does the FAQ say about fees and the amount that can be sent?

The FAQ says PayPal charges the sender a percentage of each individual payment, capped at a set amount in the sender's primary currency. Recipients pay no fee regardless of PayPal account type. The FAQ refers readers to Merchant Fees for the actual rate and cap. The total payout amount is unlimited, while each individual payment defaults to a maximum of USD 20,000 or its local-currency equivalent. Senders needing higher individual amounts should contact their account representative or Customer Service. These terms are unchanged from July. The separate April product overview's flat-rate API pricing should not be substituted for this FAQ's stated fee model.

[faqs-2026-12-26.md](../../../../raw/paypal-new/payouts/faqs-2026-12-26.md#L6) lines 6, 7, 8, 9, 12, 16, 18, 19, 20, 21, 22, 23, 24, 28, 32, 36, 40, 48, 50, 51, 57, 67, 73, 74, 75 · [July version](../../../../raw/paypal-new/payouts/faqs-2026-07-15.md)

### 15. PayPal developer portal · Choose a payout solution

[paypal-payouts](../../../../wiki/concepts/paypal-payouts.md) → [source-paypal-portal-payouts-overview](../../../../wiki/sources/paypal/source-paypal-portal-payouts-overview.md)

**PASS**  Which December 26 PayPal developer portal route covers Choose a payout solution and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payouts]] → [[source-paypal-portal-payouts-overview]] → https://developer.paypal.com/payouts/overview. Choose a payout solution is a product-selection guide comparing PayPal Payouts and Enterprise Payouts with Hyperwallet for businesses paying multiple recipients across regions and currencies. It compares onboarding, payout methods, integrations, reporting and geographic and currency coverage. It is a product comparison without a specified API version.

**PASS**  How do the two payout offerings differ in onboarding and payment options?

PayPal Payouts offers self-serve onboarding, one payout program and a PayPal-managed experience. It supports batch payments using recipients' email addresses, phone numbers or PayPal IDs. Enterprise Payouts with Hyperwallet offers personalized onboarding, multiple programs through one integration, drop-in UI integration and a pay portal or embedded experience. Both offerings list PayPal and Venmo payments and API, web-upload and file-transfer integrations. Enterprise additionally lists physical or virtual prepaid cards, eGift cards, checks and cash at pickup, plus 1099 reporting, detailed payee and transaction reporting and multilingual payee support. December lists 20+ currencies and 90+ countries and regions for PayPal Payouts, compared with 50+ currencies and 240+ countries and regions for Enterprise. July called the offerings Standard and Advanced, listed 96 countries and regions for Standard, and included Standard detailed payout history and Advanced bank-account or debit-card payments. December omits those two feature rows. Their omission does not establish withdrawal of support, and the revised coverage figure does not establish a reduction.

[overview-2026-12-26.md](../../../../raw/paypal-new/payouts/overview-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 17, 19, 21, 23, 27, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46 · [July version](../../../../raw/paypal-new/payouts/overview-2026-07-15.md)

## Positions 16–18

[Route and search evidence](queries/q16-18/d021d44b5928/input.json) · [Audit responses](queries/q16-18/d021d44b5928/answer.json)

### 16. PayPal developer portal · Troubleshoot payouts

[paypal-payouts](../../../../wiki/concepts/paypal-payouts.md) → [source-paypal-portal-payouts-troubleshooting](../../../../wiki/sources/paypal/source-paypal-portal-payouts-troubleshooting.md)

**PASS**  Which December 26 PayPal developer portal route covers Troubleshoot payouts and what is its scope?

The December 26 guide at https://developer.paypal.com/payouts/troubleshooting is reached through [[paypal-payouts]] → [[source-paypal-portal-payouts-troubleshooting]]. It covers payout API error references, incorrect recipient email addresses, missing notifications, reversal restrictions and unclaimed payments.

**PASS**  How should a sender troubleshoot a payout sent to an incorrect email address?

Sign in to the PayPal Business account and ensure the PayPal balance covers the full payout. Create a CSV or TXT file containing the corrected recipient email address, payment amount and currency, then upload and submit it. Check transaction history for unclaimed payments. PayPal cannot reverse payments sent to incorrect email addresses or mobile numbers in an uploaded file unless the funds remain unclaimed after 30 days. PayPal then returns those funds to the sender’s PayPal account. The troubleshooting guide itself does not document an earlier cancellation procedure or guarantee that resubmission reverses the original payment.

[troubleshooting-2026-12-26.md](../../../../raw/paypal-new/payouts/troubleshooting-2026-12-26.md#L11) lines 11, 19, 21, 23, 25, 26, 27, 31, 35, 39 · [July version](../../../../raw/paypal-new/payouts/troubleshooting-2026-07-15.md)

### 17. PayPal developer portal · Subscriptions overview

[paypal-subscriptions](../../../../wiki/concepts/paypal-subscriptions.md) → [source-paypal-portal-subscriptions-about](../../../../wiki/sources/paypal/source-paypal-portal-subscriptions-about.md)

**PASS**  Which December 26 PayPal developer portal route covers Subscriptions overview and what is its scope?

The December 26 overview at https://developer.paypal.com/subscriptions/about is reached through [[paypal-subscriptions]] → [[source-paypal-portal-subscriptions-about]]. It covers recurring billing through the PayPal Business dashboard or Subscriptions REST API and links to the v6 integration guide.

**PASS**  How are subscriptions created and how does recurring billing work in this overview?

A product represents the goods or service sold. Its plan defines the billing cycle, price and any trial terms. Merchants can create both in the Business dashboard and copy a ready-made checkout button to their website without coding. Alternatively, they can create both through the Subscriptions API and add a JavaScript SDK button to checkout. The buyer selects the button and agrees to the plan, the button calls the API to create the subscription, and the buyer sees confirmation. Billing occurs at regular intervals with fixed, user-count-based, volume-based or tier-based pricing. PayPal supports free or discounted trials, subscriber-initiated upgrades and downgrades, and automatic recovery of failed payments. Merchants can manage products, plans and billing programmatically from their backend.

[about-2026-12-26.md](../../../../raw/paypal-new/subscriptions/about-2026-12-26.md#L17) lines 17, 21, 25, 27, 28, 32, 34, 35, 39, 40, 41, 42, 52, 54 · [July version](../../../../raw/paypal-new/subscriptions/about-2026-07-15.md)

### 18. PayPal developer portal · Add package tracking to orders

[paypal-order-tracking](../../../../wiki/concepts/paypal-order-tracking.md) → [source-paypal-portal-track-orders](../../../../wiki/sources/paypal/source-paypal-portal-track-orders.md)

**PASS**  Which December 26 PayPal developer portal route covers Add package tracking to orders and what is its scope?

The December 26 guide at https://developer.paypal.com/track-orders is reached through [[paypal-order-tracking]] → [[source-paypal-portal-track-orders]]. It covers package tracking for captured PayPal payments for physical goods. Use Orders v2 for all new integrations and orders created with Orders v2. The deprecated Add Tracking API v1 is reserved for existing integrations that do not use Orders v2.

**PASS**  When should package details be sent and what can PayPal use them for?

Send PayPal each package’s tracking number and carrier after shipping the physical goods and only after PayPal has captured the payment. The goods must have been paid for with PayPal. PayPal can use tracking to help resolve item-not-received disputes, release held funds sooner, support seller protection eligibility and update payers through the PayPal app, push notifications and email. Tracking does not guarantee early release or seller protection. Orders v2 uses an order ID and capture ID, supports package item details and accepts one tracking number per call. Legacy v1 uses a transaction ID, lacks package item details and supports up to 20 transactions per call.

[track-orders-2026-12-26.md](../../../../raw/paypal-new/track-orders-2026-12-26.md#L12) lines 12, 16, 20, 22, 23, 24, 25, 27, 31, 35, 39, 40, 41, 42, 43 · [July version](../../../../raw/paypal-new/track-orders-2026-07-15.md)

## Positions 19–21

[Route and search evidence](queries/q19-21/e4d017312407/input.json) · [Audit responses](queries/q19-21/e4d017312407/answer.json)

### 19. PayPal developer portal · Carriers for the Add Tracking API v1

[paypal-order-tracking](../../../../wiki/concepts/paypal-order-tracking.md) → [source-paypal-portal-track-orders-carriers](../../../../wiki/sources/paypal/source-paypal-portal-track-orders-carriers.md)

**PASS**  Which December 26 PayPal developer portal route covers Carriers for the Add Tracking API v1 and what is its scope?

[[paypal-index]] → [[paypal-order-tracking]] → [[source-paypal-portal-track-orders-carriers]] → https://developer.paypal.com/track-orders/carriers. The December 26, 2026 guide lists the carrier values for adding, updating or canceling tracking information with the Add Tracking API v1.

**PASS**  Which API version uses this carrier list and how are the global and country lists organized?

The carrier list applies exclusively to Add Tracking API v1. Orders v2 has a separate reference at /api/orders/v2/orders-track-create. The tables list global carriers first, followed by OTHER and alphabetical country sections from Argentina through Vietnam. Each row identifies the carrier, enumerated value and country code. Choose the country-specific version when available, otherwise use the global version. For unlisted carriers, set carrier to OTHER and supply carrier_name_other. The note references two-character ISO country codes, while the tables display GLOBAL or three-letter labels such as ARG and AUS.

[carriers-2026-12-26.md](../../../../raw/paypal-new/track-orders/carriers-2026-12-26.md#L11) lines 11, 15, 17, 19, 21, 23, 25, 27, 29, 545, 547, 551, 553, 557, 561, 567, 1566, 1577 · [July version](../../../../raw/paypal-new/track-orders/carriers-2026-07-15.md) · [Related shipping-status-2026-12-26.md](../../../../raw/paypal-new/track-orders/shipping-status-2026-12-26.md)

### 20. PayPal developer portal · Shipping statuses for the Add Tracking API v1

[paypal-order-tracking](../../../../wiki/concepts/paypal-order-tracking.md) → [source-paypal-portal-track-orders-shipping-status](../../../../wiki/sources/paypal/source-paypal-portal-track-orders-shipping-status.md)

**PASS**  Which December 26 PayPal developer portal route covers Shipping statuses for the Add Tracking API v1 and what is its scope?

[[paypal-index]] → [[paypal-order-tracking]] → [[source-paypal-portal-track-orders-shipping-status]] → https://developer.paypal.com/track-orders/shipping-status. The December 26, 2026 guide defines the status field values for adding or updating tracking information with the Add Tracking API v1.

**PASS**  What shipping statuses does the page list and which tracking API uses them?

Add Tracking API v1 uses four statuses. CANCELLED marks a canceled shipment whose tracking number is invalid. DELIVERED means delivery occurred before the tracking number was uploaded. ON_HOLD covers customs or other holds. SHIPPED means dispatched and in transit and is recommended for most items. Set the status once when adding or updating the tracking number. Updates for every shipment change are unnecessary. Adding tracking through /v1/shipping/trackers-batch is deprecated. PayPal directs new integrations to Orders v2, which does not use shipping statuses when adding tracking and has separate tracker cancellation guidance.

[shipping-status-2026-12-26.md](../../../../raw/paypal-new/track-orders/shipping-status-2026-12-26.md#L11) lines 11, 15, 17, 19, 21, 22, 23, 24, 26, 28 · [July version](../../../../raw/paypal-new/track-orders/shipping-status-2026-07-15.md) · [Related carriers-2026-12-26.md](../../../../raw/paypal-new/track-orders/carriers-2026-12-26.md)

### 21. PayPal developer portal · Accept Boleto Bancário payments

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-boleto-bancario](../../../../wiki/sources/paypal/source-paypal-portal-boleto-bancario.md)

**PASS**  Which December 26 PayPal developer portal route covers Accept Boleto Bancário payments and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-boleto-bancario]] → https://developer.paypal.com/boleto-bancario. The December 26, 2026 beta guide covers Boleto Bancário voucher checkout using JavaScript SDK v5 payment fields and buttons, server-side Orders v2 order creation and webhook handling.

**PASS**  Which buyers and currencies does this guide cover and how does the merchant know a Boleto payment is complete?

The guide covers buyers in Brazil and merchants located in Brazil only. Boleto requires BRL orders, with a maximum of 35,000 BRL. The SDK currency must match the order currency. The redirect voucher supports one-time capture only, without authorization, billing agreements, multiple sellers, shipping callbacks or chargebacks. Refunds are listed as N/A. Configure the Business account to accept and convert payments and subscribe to all four webhooks. CHECKOUT.ORDER.APPROVED allows retrieval of BARCODE_URL for the voucher. PAYMENT.CAPTURE.PENDING means the buyer has not completed payment and funds remain uncredited. PAYMENT.CAPTURE.DENIED means the voucher expired unpaid. Only PAYMENT.CAPTURE.COMPLETED confirms that PayPal credited the payee's account and the merchant can deliver goods. The guide says capture is automatic, although its onApprove example requests capture. Approval alone does not establish payment completion.

[boleto-bancario-2026-12-26.md](../../../../raw/paypal-new/boleto-bancario-2026-12-26.md#L6) lines 6, 7, 8, 11, 13, 16, 20, 24, 28, 36, 37, 38, 39, 45, 46, 47, 48, 56, 60, 61, 62, 63, 84, 191, 192, 253, 255, 271, 275, 276, 277, 278 · [July version](../../../../raw/paypal-new/boleto-bancario-2026-07-15.md)

## Positions 22–24

[Route and search evidence](queries/q22-24/ecbbe4dee148/input.json) · [Audit responses](queries/q22-24/ecbbe4dee148/answer.json)

### 22. PayPal developer portal · Accept GrabPay payments

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-grabpay](../../../../wiki/sources/paypal/source-paypal-portal-grabpay.md)

**PASS**  Which December 26 PayPal developer portal route covers Accept GrabPay payments and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-grabpay]] → https://developer.paypal.com/grabpay. The December 26, 2026 beta guide covers accepting GrabPay wallet payments through Orders v2, from order creation and buyer redirection through automatic capture and webhook confirmation.

**PASS**  Which markets and currencies are listed and what happens in the GrabPay approval flow?

The guide lists Singapore (SG) and SGD only, with a maximum of SGD 5,000 and refunds within 365 days. It identifies Singapore buyers without separately specifying merchant eligibility. Collect the buyer’s full name and create a CAPTURE order using payment_source.grabpay, SG and ORDER_COMPLETE_ON_PAYMENT_APPROVAL. Both return_url and cancel_url are required for this integration. The buyer follows the payer-action link to GrabPay and authenticates using a one-time password. After approval, PayPal automatically captures payment without a separate merchant capture call, despite the generic checkout description suggesting merchant-initiated completion. Successful wallet completion returns the buyer to return_url. Unsuccessful approval, cancellation or payment-site errors use cancel_url. PAYMENT.CAPTURE.COMPLETED confirms capture success and PAYMENT.CAPTURE.DENIED indicates failure. Order creation or browser return alone does not establish successful capture.

[grabpay-2026-12-26.md](../../../../raw/paypal-new/grabpay-2026-12-26.md#L7) lines 7, 11, 14, 18, 19, 23, 43, 51, 53, 57, 61, 85, 88, 97, 126, 128, 149, 164, 173, 181, 183, 187, 193, 195, 466, 468 · [July version](../../../../raw/paypal-new/grabpay-2026-07-15.md)

### 23. PayPal developer portal · Accept MB WAY payments

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-mbway](../../../../wiki/sources/paypal/source-paypal-portal-mbway.md)

**PASS**  Which December 26 PayPal developer portal route covers Accept MB WAY payments and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-mbway]] → https://developer.paypal.com/mbway. The December 26, 2026 beta Orders v2 guide covers Portugal’s MB WAY mobile wallet, merchant enablement, order creation, in-app approval, automatic capture and payment-status webhooks.

**PASS**  Who can use MB WAY and how does the buyer authorize payment?

MB WAY serves buyers in Portugal (PT) making online EUR purchases. The maximum is listed as N/A and refunds are available within 395 days. Merchants worldwide except those in Russia, Japan and Brazil may request enablement for sandbox and live. Partners must onboard merchants before accepting payments. Progressive onboarding, billing agreements, multiple-seller payments, shipping callbacks, order authorization, chargebacks and buying online to pay in store are unsupported. Collect the buyer’s full name and MB WAY-associated phone number with its country code. Create a CAPTURE order using payment_source.mbway, PT and ORDER_COMPLETE_ON_PAYMENT_APPROVAL. MB WAY sends a push notification and the buyer approves in the mobile app while remaining on the merchant website. Step 3 explicitly requires no redirection, despite the generic redirect table and payer-action wording. The sample response contains only a self link. PayPal captures automatically after approval. PAYMENT.CAPTURE.COMPLETED signals success, while PAYMENT.CAPTURE.DENIED and CHECKOUT.PAYMENT-APPROVAL.REVERSED signal failure.

[mbway-2026-12-26.md](../../../../raw/paypal-new/mbway-2026-12-26.md#L7) lines 7, 11, 14, 18, 22, 30, 33, 39, 40, 41, 42, 43, 49, 51, 52, 53, 61, 65, 67, 89, 92, 103, 126, 128, 139, 148, 158, 165, 167, 173, 174 · [July version](../../../../raw/paypal-new/mbway-2026-07-15.md)

### 24. PayPal developer portal · Pay Later overview

[paypal-pay-later](../../../../wiki/concepts/paypal-pay-later.md) → [source-paypal-portal-pay-later-overview](../../../../wiki/sources/paypal/source-paypal-portal-pay-later-overview.md)

**PASS**  Which December 26 PayPal developer portal route covers Pay Later overview and what is its scope?

[[paypal-index]] → [[paypal-pay-later]] → [[source-paypal-portal-pay-later-overview]] → https://developer.paypal.com/pay-later/overview. The December 26, 2026 overview explains buyer financing with upfront merchant payment, eight markets’ products and eligibility, dynamic messaging, and integration through the JavaScript SDK or third-party commerce platforms. It does not specify a single SDK version or serve as the SDK configuration reference.

**PASS**  How does the overview distinguish country-specific offers and what should a merchant check before offering them?

Offers differ by market, purchase amount, payment count and frequency. US Pay in 4 covers USD 10–2,000 biweekly and Pay Monthly covers USD 49–10,000 over 3, 6, 12 or 24 months, subject to credit approval. Australia offers interest-free Pay in 4 for AUD 1–1,999.99, starting at purchase and continuing every two weeks. Canada offers biweekly Pay in 4 for CAD 10–2,000 with English and French buttons. France offers monthly Pay in 4X for EUR 20–3,000 and 6, 12 or 24X for EUR 120–2,900. Germany offers 3, 6, 12 or 24 monthly Ratenzahlung installments for EUR 99–10,000 and one payment after 30 days for EUR 1–3,000. Italy and Spain offer monthly Pay in 3 for EUR 20–3,000 and EUR 20–2,000 respectively, plus 6, 12 or 24 monthly installments for EUR 120–5,000 in both markets. The UK offers interest-free Pay in 3 for GBP 20–3,000 and Pay in 30 Days for GBP 1–900 without interest, fees or a down payment. Check local PayPal merchant establishment, a market-facing website, local currency, a PayPal one-time payment integration and applicable program terms. France also requires French-language website access. Reference Transaction and Recurring Payment integrations are ineligible. Use official PayPal code without promotional edits or merchant-created, displayed or hosted substitute content. The US, Australia, Canada and UK expressly require complete supplied wording and links without removals. France, Germany, Italy, Spain and the UK condition availability on merchant status, sector and integration, consumer status and approval, and PayPal approval for cross-border messaging. UK merchant availability is limited. The guide warns that unauthorized promotional content or JS SDK use outside the User Agreement may carry criminal sanctions. The separate Messages SDK reference does not override these eligibility rules.

[overview-2026-12-26.md](../../../../raw/paypal-new/pay-later/overview-2026-12-26.md#L7) lines 7, 12, 16, 18, 23, 24, 28, 36, 37, 43, 46, 47, 48, 49, 51, 63, 78, 82, 92, 93, 94, 96, 117, 121, 131, 132, 133, 135, 154, 155, 162, 165, 166, 167, 169, 175, 194, 195, 209, 215, 234, 235, 249, 255, 271, 272, 286, 292, 306, 307, 311, 312, 316, 322, 323, 324, 326, 332, 338, 355, 356 · [July version](../../../../raw/paypal-new/pay-later/overview-2026-07-15.md) · [Related reference-2026-12-26.md](../../../../raw/paypal-new/pay-later/reference-2026-12-26.md)

## Positions 25–27

[Route and search evidence](queries/q25-27/cba1e7da212a/input.json) · [Audit responses](queries/q25-27/cba1e7da212a/answer.json)

### 25. PayPal developer portal · Pay Later reference

[paypal-pay-later](../../../../wiki/concepts/paypal-pay-later.md) → [source-paypal-portal-pay-later-reference](../../../../wiki/sources/paypal/source-paypal-portal-pay-later-reference.md)

**PASS**  Which December 26 PayPal developer portal route covers Pay Later reference and what is its scope?

[[paypal-index]] → [[paypal-pay-later]] → [[source-paypal-portal-pay-later-reference]] → https://developer.paypal.com/pay-later/reference. The December 26, 2026 web Messages SDK reference supplements the integration guide with component attributes, JavaScript methods, configuration options, styling, analytics callbacks and SDK behavior. Eligibility and country availability belong to the separate overview.

**PASS**  What is the messaging component for and which attributes control its display?

The Lit <paypal-message> component displays Pay Later offers such as Pay in 4 or Pay Monthly based on shopper location and cart value. Initialize the SDK with either the recommended clientId or a server-generated clientToken, create a Messages instance and fetch the content. The amount attribute drives installment calculations and accepts up to two decimal places. currency-code takes three characters. auto-bootstrap defaults to false, requiring manual fetchContent unless enabled. logo-position supports LEFT (default), RIGHT, TOP and INLINE. logo-type supports WORDMARK (default), MONOGRAM (requires LEFT) and TEXT (requires INLINE). text-color supports BLACK (default), MONOCHROME and WHITE. presentation-mode controls Learn More through AUTO (default), MODAL, POPUP or REDIRECT. December additionally documents alternative-prefix with LOWERCASE_OR or UPPERCASE_OR, forcing INLINE, and message-length with COMPACT for shorter messaging. INLINE falls back to LEFT for PayPal Debit Card and PayPal Cashback Mastercard. CSS controls font size (10–16px, clamped, default 16px) and alignment (left by default, right or center). buyerCountry is an instance option restricted to merchants approved for cross-border presentment.

[reference-2026-12-26.md](../../../../raw/paypal-new/pay-later/reference-2026-12-26.md#L11) lines 11, 15, 17, 27, 29, 37, 38, 39, 40, 41, 42, 43, 44, 45, 66, 77, 87, 93, 94, 103, 115, 116, 127, 128, 169, 182, 183 · [July version](../../../../raw/paypal-new/pay-later/reference-2026-07-15.md) · [Related overview-2026-12-26.md](../../../../raw/paypal-new/pay-later/overview-2026-12-26.md)

### 26. PayPal developer portal · Payment method categories and behaviors

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-payment-methods](../../../../wiki/sources/paypal/source-paypal-portal-payment-methods.md)

**PASS**  Which December 26 PayPal developer portal route covers Payment method categories and behaviors and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-payment-methods]] → https://developer.paypal.com/payment-methods. The December 26, 2026 guide compares alternative payment methods across five categories (bank redirect, direct banking, voucher, digital wallets and deferred payment), checkout behaviors, supported markets, seller eligibility, currencies, minimum amounts and refunds. Sellers must disclose PayPal processing using the specified checkout statement and privacy link or the prescribed privacy notice shown before payment.

**PASS**  Which payment behaviors does the guide distinguish and what does each mean for checkout?

The guide distinguishes three behavioral dimensions. Payment type determines who directs payment. In a push payment, the buyer sends funds and instructs the bank on amount and destination. In a pull payment, the buyer authorizes the payee to debit the account, with the payee controlling amount and destination in the direct-debit example. Funds availability can be instant or near-immediate, or delayed between initiation and completion. Voucher transactions require later buyer action even though the guide describes funds as immediately available. Multiparty partner disbursement timing is a separate concept. Buyer flow can be direct, with the buyer remaining on the seller’s checkout page as with ACH, or require an action. Redirect sends the buyer to the payment method’s experience for approval and return, as with iDEAL. Offline requires an additional step such as paying at an authorized location or scanning a QR code. The guide describes Boleto completion as offline while its comparison table labels the flow redirect. Both qualifications apply when interpreting the page.

[payment-methods-2026-12-26.md](../../../../raw/paypal-new/payment-methods-2026-12-26.md#L11) lines 11, 15, 21, 22, 23, 25, 27, 28, 36, 37, 38, 39, 40, 48, 50, 54, 56, 60, 62, 66, 68, 72, 76, 78, 82, 84, 86, 88, 92, 115 · [July version](../../../../raw/paypal-new/payment-methods-2026-07-15.md)

### 27. PayPal developer portal · Alternative payment method error codes

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-payment-methods-error-codes](../../../../wiki/sources/paypal/source-paypal-portal-payment-methods-error-codes.md)

**PASS**  Which December 26 PayPal developer portal route covers Alternative payment method error codes and what is its scope?

[[paypal-index]] → [[paypal-apm]] → [[source-paypal-portal-payment-methods-error-codes]] → https://developer.paypal.com/payment-methods/error-codes. The December 26, 2026 reference identifies alternative payment method checkout failures through cancel URL error codes, explains their causes and provides corrective or retry guidance where applicable.

**PASS**  Where is an APM failure code returned and what warning applies to the URL parameters?

PayPal returns the failure code in the errorcode query parameter of the cancel URL received by the merchant. The cancel URL query parameters are case-insensitive. A returned code need not mean a terminal failure. For order_completion_in_progress, retry the request when the order was created with ORDER_COMPLETE_ON_PAYMENT_APPROVAL, the customer has approved payment and PayPal is still capturing the order.

[error-codes-2026-12-26.md](../../../../raw/paypal-new/payment-methods/error-codes-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 17, 19, 21, 25, 26, 35, 37, 38 · [July version](../../../../raw/paypal-new/payment-methods/error-codes-2026-07-15.md) · [Related payment-methods-2026-12-26.md](../../../../raw/paypal-new/payment-methods-2026-12-26.md)

## Positions 28–30

[Route and search evidence](queries/q28-30/ddf2733e80a7/input.json) · [Audit responses](queries/q28-30/ddf2733e80a7/answer.json)

### 28. PayPal developer portal · Accept Przelewy24 payments

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-przelewy24](../../../../wiki/sources/paypal/source-paypal-portal-przelewy24.md)

**PASS**  Which December 26 PayPal developer portal route covers Accept Przelewy24 payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-przelewy24]] → https://developer.paypal.com/przelewy24. The December 26, 2026 guide covers online bank-redirect payments for buyers in Poland through PayPal-hosted JavaScript SDK payment fields or the direct Orders v2 REST API. Buyers approve payment at their bank and return to the merchant. The merchant initiates completion and PayPal transfers the funds. Orders support capture only. Order authorization, billing agreements, multiple-seller payments, shipping callbacks, chargebacks and buying online to pay in-store are unsupported.

**PASS**  What are the country, currencies and refund conditions for Przelewy24?

The buyer country is Poland (PL). Supported currencies are PLN and EUR, the listed minimum is 1 PLN, and refunds are available within 180 days. No separate EUR minimum is specified. Merchants are eligible globally except in Russia, Japan and Brazil. December explicitly requires a company tax ID or VAT number and excludes individuals operating without a separately registered company. July did not document those two requirements. The country, currencies, minimum, refund window and merchant-country exclusions are unchanged.

[przelewy24-2026-12-26.md](../../../../raw/paypal-new/przelewy24-2026-12-26.md#L11) lines 11, 15, 17, 19, 25, 27, 28, 29, 30, 34, 35, 36, 37, 38, 39, 45, 47, 49, 53, 55, 57 · [July version](../../../../raw/paypal-new/przelewy24-2026-07-15.md) · [Related payment-methods-2026-12-26.md](../../../../raw/paypal-new/payment-methods-2026-12-26.md)

### 29. PayPal developer portal · Accept Satispay payments

[paypal-apm](../../../../wiki/concepts/paypal-apm.md) → [source-paypal-portal-satispay](../../../../wiki/sources/paypal/source-paypal-portal-satispay.md)

**PASS**  Which December 26 PayPal developer portal route covers Accept Satispay payments and what is its scope?

[[paypal-apm]] → [[source-paypal-portal-satispay]] → https://developer.paypal.com/satispay. The December 26, 2026 beta guide covers EUR wallet redirects, Orders v2 creation, automatic capture and webhook verification across 18 listed seller countries, with refunds within 90 days. The client/server integration uses the JavaScript SDK, whose version is unspecified, and the Webhooks Management REST API. Request sandbox and live enablement approval, obtain sandbox credentials, configure the Business account to accept and convert payments to its default currency, and subscribe to approval and capture events. Partners must onboard merchants before accepting payments. Progressive Onboarding is unsupported. The applicable alternative payment methods and country user agreements apply.

**PASS**  What steps does the buyer take to approve a Satispay payment and how should the merchant verify the result?

The buyer supplies personal details, including their full name, selects Satispay and follows the payment button's payer-action URL to approve the purchase in their wallet. The Satispay-specific instructions clarify the generic overview's bank wording. The merchant creates the order with satispay, name, country_code, return and cancellation URLs, CAPTURE intent and ORDER_COMPLETE_ON_PAYMENT_APPROVAL. Successful creation can still leave the order in PAYER_ACTION_REQUIRED. PayPal automatically captures after approval and redirects the buyer to return_url after wallet completion or cancel_url if approval fails. CHECKOUT.ORDER.APPROVED provides order details. PAYMENT.CAPTURE.PENDING remains unresolved, PAYMENT.CAPTURE.COMPLETED confirms success and PAYMENT.CAPTURE.DENIED confirms failure. For both final events, match the original order ID to resource.supplementary_data.related_ids.order_id. December strengthens July's recommendation into an explicit requirement. The optional, rate-limited GET /v2/checkout/orders/{id} lookup should show COMPLETED for both the order and purchase_units[0].payments.captures[0].status on success. The up link identifies the associated order. Notify the buyer of success only after confirming capture.

[satispay-2026-12-26.md](../../../../raw/paypal-new/satispay-2026-12-26.md#L6) lines 6, 7, 8, 11, 14, 22, 24, 31, 32, 33, 37, 41, 42, 46, 47, 48, 49, 50, 51, 52, 53, 54, 59, 61, 62, 127, 128, 129, 130, 133, 134, 135, 144, 145, 155, 170, 181, 189, 190, 192, 198, 199, 200, 201, 286, 363, 365, 367, 374, 460, 464, 465, 466, 470 · [July version](../../../../raw/paypal-new/satispay-2026-07-15.md)

### 30. PayPal developer portal · FXaaS currency codes

[paypal-fxaas](../../../../wiki/concepts/paypal-fxaas.md) → [source-paypal-portal-v5-checkout-fx-currency-codes](../../../../wiki/sources/paypal/source-paypal-portal-v5-checkout-fx-currency-codes.md)

**PASS**  Which December 26 PayPal developer portal route covers FXaaS currency codes and what is its scope?

[[paypal-fxaas]] → [[source-paypal-portal-v5-checkout-fx-currency-codes]] → https://developer.paypal.com/v5/checkout/fx/currency-codes. The December 26, 2026 FXaaS reference identifies three-character ISO 4217 currency codes for Currency Exchange v2 exchange-rate requests, with separate presentment and settlement tables, precision rules, account-location restrictions and a Bulgaria currency-transition warning. The v5 portal path contains a Currency Exchange v2 API reference.

**PASS**  How do quote and settlement currencies differ and which table should be checked for each?

quote_currency is the buyer's local presentment currency. Check the Quote (presentment) currency codes table at lines 17–131. base_currency is the settlement account's primary holding currency. Check the Settlement currency codes table at lines 139–168 for Create Exchange Rate Quote. Check each role independently. Both tables flag zero-digit currencies that permit no fractions. MGA requires two decimals and multiples of 0.20, with PayPal rounding other amounts to the nearest multiple. BRL, CNY and MYR require in-country PayPal accounts for payment or settlement. For an out-of-country settlement account, PayPal converts funds to the account's primary currency at a rate including a spread or fee. Since January 1, 2026, BGN is unsupported for authorization or settlement and the guide directs use of EUR for Bulgaria. The settlement row prints EURO, contradicting the three-character rule and EUR warning. The separate integration guide also illustrates GBP as quote_currency although the named presentment table omits it. That example does not establish table-listed quote eligibility. July already contained the Euro discrepancy and the same substantive restrictions.

[currency-codes-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/fx/currency-codes-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 17, 19, 23, 39, 79, 131, 133, 137, 139, 141, 145, 146, 148, 151, 153, 155, 156, 158, 163, 168, 172, 173, 174, 175, 176 · [July version](../../../../raw/paypal-new/v5/checkout/fx/currency-codes-2026-07-15.md) · [Related integrate-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/fx/integrate-2026-12-26.md)

## Positions 31–33

[Route and search evidence](queries/q31-33/0285bfd56eff/input.json) · [Audit responses](queries/q31-33/0285bfd56eff/answer.json)

### 31. PayPal developer portal · Get started with FXaaS

[paypal-fxaas](../../../../wiki/concepts/paypal-fxaas.md) → [source-paypal-portal-v5-checkout-fx-get-started](../../../../wiki/sources/paypal/source-paypal-portal-v5-checkout-fx-get-started.md)

**PASS**  Which December 26 PayPal developer portal route covers Get started with FXaaS and what is its scope?

[[paypal-index]] → [[paypal-fxaas]] → [[source-paypal-portal-v5-checkout-fx-get-started]] → https://developer.paypal.com/v5/checkout/fx/get-started. This December 26, 2026 v5 Checkout guide covers FXaaS sandbox prerequisites, payment-flow testing, currency terminology and production PayPal Business account configuration. Sandbox testing requires developer and sandbox accounts, app credentials, account logins and a development environment. Verify personal-to-business transfers for PayPal wallet and receipt in the appropriate business-account currency for other payments.

**PASS**  What must a merchant do to prepare a production business account for FXaaS?

Log into the PayPal Business account and open Account Settings > Money, Banks, and Card > Currency Management. Review or change the primary currency and add or remove holding currencies as needed. Default holding currencies depend on country eligibility and can serve as settlement or quote currencies. Presentment currencies depend on currency eligibility and can serve as quote currencies but cannot hold balances. To receive payments outside holding currencies, open Account Settings > Payment Preferences > Block Payments, unblock those payments and select Update. Choose conversion into the primary currency for automatic settlement. Otherwise, payments remain pending until manually approved in the PayPal account. Other blocking preferences are optional.

[get-started-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/fx/get-started-2026-12-26.md#L10) lines 10, 14, 16, 18, 20, 22, 26, 28, 29, 30, 32, 34, 40, 41, 42, 46, 48, 54, 55, 56, 57, 61, 62, 63, 64, 68, 73, 74, 78 · [July version](../../../../raw/paypal-new/v5/checkout/fx/get-started-2026-07-15.md)

### 32. PayPal developer portal · Integrate Foreign Exchange as a Service

[paypal-fxaas](../../../../wiki/concepts/paypal-fxaas.md) → [source-paypal-portal-v5-checkout-fx-integrate](../../../../wiki/sources/paypal/source-paypal-portal-v5-checkout-fx-integrate.md)

**PASS**  Which December 26 PayPal developer portal route covers Integrate Foreign Exchange as a Service and what is its scope?

[[paypal-index]] → [[paypal-fxaas]] → [[source-paypal-portal-v5-checkout-fx-integrate]] → https://developer.paypal.com/v5/checkout/fx/integrate. This December 26, 2026 v5 Checkout guide covers Currency Exchange v2 quote retrieval and rate locking, Orders v2 creation and capture, market-event recovery and sandbox testing before production. Merchants must verify eligibility, obtain contract-based FXaaS activation, complete the setup prerequisites and generate a server-side access token using sandbox app credentials. The contract governs expiration, refresh timing and FX fees.

**PASS**  Where is the exchange rate requested and how is the result used in checkout?

Request the rate server-side through POST /v2/pricing/quote-exchange-rates. The integration guide specifies the account’s primary holding currency as base_currency and the buyer’s local currency as quote_currency. Request product-specific quotes with optional base_amount and markup_percent, or request a currency pair alone and cache the rate across products. Save fx_id and the available quote amount, calculate local prices where necessary and display them after buyer authentication. The guide inconsistently says omitting base_amount prevents quote_amount calculation while its rate-only example returns that field and its pricing instructions use it. At checkout, create the order server-side through POST /v2/checkout/orders with purchase_units[].payment_instruction.payee_receivable_fx_rate_id set to fx_id. Save the order ID, redirect the buyer for approval and then capture server-side through POST /v2/checkout/orders/{id}/capture. PayPal resolves the associated rate from the order ID. Capture within expiry_time to retain the lock, including the default three-hour grace period after rate_refresh_time, which can be changed by contract subject to PayPal review. Omitting the rate ID forfeits that grace period. After the applicable window expires, PayPal uses the prevailing rate. The transaction fee is charged in buyer currency and the merchant receives the base-currency amount. Save the capture ID and receivable amount for reconciliation. If a market event interrupts the lock between quote and order creation, handle HTTP 422 FX_RATE_CHANGE_DUE_TO_MARKET_EVENT by fetching the new_fx_id link, redisplaying prices and retrying with the new ID. Retrying with the old ID after that error returns HTTP 200 with the replacement ID and capture uses the new rate.

[integrate-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/fx/integrate-2026-12-26.md#L11) lines 11, 17, 18, 19, 20, 21, 25, 26, 27, 37, 41, 42, 46, 48, 49, 50, 51, 55, 56, 57, 58, 59, 63, 64, 69, 113, 115, 116, 125, 130, 157, 159, 161, 172, 173, 174, 175, 179, 181, 183, 188, 189, 194, 199, 205, 206, 264, 265, 266, 270, 274, 275, 276, 280, 281, 282, 283, 288, 416, 420, 422, 424, 425, 484, 485, 486, 488, 492, 494 · [July version](../../../../raw/paypal-new/v5/checkout/fx/integrate-2026-07-15.md) · [Related currency-codes-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/fx/currency-codes-2026-12-26.md)

### 33. PayPal developer portal · FXaaS overview

[paypal-fxaas](../../../../wiki/concepts/paypal-fxaas.md) → [source-paypal-portal-v5-checkout-fx-overview](../../../../wiki/sources/paypal/source-paypal-portal-v5-checkout-fx-overview.md)

**PASS**  Which December 26 PayPal developer portal route covers FXaaS overview and what is its scope?

[[paypal-index]] → [[paypal-fxaas]] → [[source-paypal-portal-v5-checkout-fx-overview]] → https://developer.paypal.com/v5/checkout/fx/overview. This December 26, 2026 v5 Checkout overview covers Foreign Exchange as a Service features, rate locking, conversion and settlement, merchant and partner eligibility, and integration planning. Integration is API-only and requires payment methods using Orders v2 capture, including PayPal wallet, advanced credit and debit cards, Apple Pay and Google Pay. Partners choose immediate or delayed disbursement.

**PASS**  Who is eligible for FXaaS and what does it let a merchant offer?

Merchants and partners need a PayPal Business account approved for FXaaS before integration and launch. New applicants contact PayPal to create the account and request FXaaS. Existing applicants contact their account manager to confirm country and currency eligibility and enable the service. PayPal activates FXaaS under a contract finalized with the account manager covering rate expiration, refresh timing, FX fees and other terms. The overview does not enumerate eligible countries. Merchants can display prices in over 100 local currencies, accept buyer-local-currency payments, hold funds in over 20 currencies, convert payments into a preferred currency and lock rates against volatility. The merchant or partner requests and caches the rate, which includes PayPal’s FX fee and any requested additional markup. The buyer pays in local currency. PayPal verifies the lock, applies the valid rate, converts into the merchant’s or partner’s base currency, deducts applicable fees and settles the converted funds into that account.

[overview-2026-12-26.md](../../../../raw/paypal-new/v5/checkout/fx/overview-2026-12-26.md#L11) lines 11, 15, 21, 22, 23, 24, 25, 31, 35, 36, 38, 42, 44, 46, 50, 51, 52, 56, 58, 59, 61, 65, 67, 69, 70, 71, 72, 73 · [July version](../../../../raw/paypal-new/v5/checkout/fx/overview-2026-07-15.md)

## Positions 34–36

[Route and search evidence](queries/q34-36/a716d082fc32/input.json) · [Audit responses](queries/q34-36/a716d082fc32/answer.json)

### 34. PayPal developer portal · Partner reports · Attempts and Declines reports

[paypal-partner-reports](../../../../wiki/concepts/paypal-partner-reports.md) → [source-paypal-portal-platforms-reports-partner-merchant-reconciliation-attempts-declines](../../../../wiki/sources/paypal/source-paypal-portal-platforms-reports-partner-merchant-reconciliation-attempts-declines.md)

**PASS**  Which December 26 PayPal developer portal route covers Partner reports · Attempts and Declines reports and what is its scope?

[[paypal-index]] → [[paypal-partner-reports]] → [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-attempts-declines]] → https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/attempts-declines. The December 26, 2026 partner guide covers daily authorization attempts, successful authorizations, decline reasons and PayPal product flags for payment methods including debit cards, credit cards, Apple Pay and Google Pay. Fraud decline details, applied risk filters and risk scores require a PayPal fraud protection subscription.

**PASS**  What preparatory steps and file naming pattern apply to the partner Attempts and Declines report?

Merchants must have unbranded transactions and use Orders v2 API or JavaScript SDK v5 or later. Legacy integrations and branded-only merchants are excluded. December explicitly documents these restrictions, which July 15 omitted. Contact your PayPal account manager to subscribe. PayPal generates the previous day's report daily by noon in the reporting window's leading time zone and delivers it through SFTP to /ppreports/outgoing. Parse UTF-8 CSV by column name and interpret amounts in major currency units. Files hold up to one million records. Larger reports split across files, with the header only in the first and the footer and record count only in the last. The partner filename pattern is <ATTEMPTS_AND_DECLINES_REPORT>.<yyyymmdd>.<ReportIdentifier>.<ReportingWindow>.<SequenceNumber>.<MajorVersion>.<MinorVersion>.<Format>. The date is the generation date, the identifier is a configured BN code or organization name, and the window is A (New York to Los Angeles), H (Los Angeles to Hong Kong), R (Hong Kong to London) or X (London to New York). The format is CSV. The mandatory sequence is two characters, right-justified and zero-filled, even for one file. The specification says numbering begins at 0, while its example identifies 01 as the first file. The starting value is therefore inconsistent. The separate direct-merchant naming convention does not govern this report.

[attempts-declines-2026-12-26.md](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/attempts-declines-2026-12-26.md#L9) lines 9, 13, 15, 19, 21, 25, 29, 33, 34, 35, 36, 37, 38, 39, 41, 42, 48, 52, 53, 54, 55, 56, 57, 58, 59, 61, 69, 110, 120, 122, 123, 124 · [July version](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/attempts-declines-2026-07-15.md) · [Related attempts-declines-2026-12-26.md](../../../../raw/paypal-new/reports/attempts-declines-2026-12-26.md)

### 35. PayPal developer portal · Partner reports · Disbursement Reconciliation report

[paypal-partner-reports](../../../../wiki/concepts/paypal-partner-reports.md) → [source-paypal-portal-platforms-reports-partner-merchant-reconciliation-disbursement-reconciliation-report](../../../../wiki/sources/paypal/source-paypal-portal-platforms-reports-partner-merchant-reconciliation-disbursement-reconciliation-report.md)

**PASS**  Which December 26 PayPal developer portal route covers Partner reports · Disbursement Reconciliation report and what is its scope?

[[paypal-index]] → [[paypal-partner-reports]] → [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-disbursement-reconciliation-report]] → https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report. The December 26, 2026 partner Disbursement Reconciliation report is restricted to embedded integrations using automated settlements. It links successful bank payouts to underlying merchant pay-ins through Transfer ID, separately by merchant account and settlement currency. It also covers payout reversals, fees and gross billing auto-debits when enabled. The Balance report applies to manual withdrawals, auto sweep or daily reconciliation before payouts occur.

**PASS**  How does a partner obtain this disbursement report and what must be in place first?

Opt into automated settlements with PayPal, enable them on the applicable merchant accounts or settlement account, configure a valid settlement bank account and have account activity after July 2025. Enable automated settlements for every settlement currency immediately after account setup. Enabling them after setup day prevents automatic generation of the first day's report. Contact PayPal support or your account manager for late currency enablement or unsuccessful settlements caused by zero or negative balances. Ask your PayPal account team to enable scheduled reports, then configure SFTP credentials in the merchant portal. Configure the report at the Partner Organization account for merchant settlement or the Partner Settlement account for partner settlement. PayPal delivers UTF-8 CSV daily before noon in the account's time zone to /ppreports/outgoing. Transactions occur on T, payout initiation on T+1 and delivery on T+2. Transactions appear only once a positive balance accumulates and a payout initiates. The partner guide requires successful payouts initiated on or after March 2026 and all associated pay-ins after March 2026. No successful payouts in the period or any pre-March pay-in produces a blank report. The wording leaves March pay-ins unresolved. ACH returns appear in the next report, with funds credited back to the available balance for re-settlement. The separate merchant guide's October 2025 payout cutoff, July 2025 pay-in cutoff and dashboard self-service or on-demand options do not establish those conditions for this partner route.

[disbursement-reconciliation-report-2026-12-26.md](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report-2026-12-26.md#L9) lines 9, 13, 15, 21, 22, 23, 24, 26, 30, 36, 37, 38, 39, 43, 46, 47, 48, 49, 54, 55, 57, 59, 60, 66, 148, 216, 217, 218, 224, 225, 240, 265, 269, 278 · [July version](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report-2026-07-15.md) · [Related disbursement-reconciliation-2026-12-26.md](../../../../raw/paypal-new/reports/disbursement-reconciliation-2026-12-26.md)

### 36. PayPal developer portal · Partner reports · Marketplace Case Reconciliation report

[paypal-partner-reports](../../../../wiki/concepts/paypal-partner-reports.md) → [source-paypal-portal-platforms-reports-partner-merchant-reconciliation-marketplace-case-reconciliation](../../../../wiki/sources/paypal/source-paypal-portal-platforms-reports-partner-merchant-reconciliation-marketplace-case-reconciliation.md)

**PASS**  Which December 26 PayPal developer portal route covers Partner reports · Marketplace Case Reconciliation report and what is its scope?

[[paypal-index]] → [[paypal-partner-reports]] → [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-marketplace-case-reconciliation]] → https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation. The December 26, 2026 Marketplace Case Reconciliation (MCR) guide supports platform case management for approved partners who onboard sellers before payment. Its documented scope is cases opened or closed during the reporting period, including PayPal-initiated reversals, chargebacks, disputes and dispute claims.

**PASS**  What does the marketplace case report cover and which filename identifies it?

PayPal places all covered cases in one CSV file on SFTP daily by 9 AM in the reporting window's leading time zone. Amounts are expressed in cents, multiplied by 100. Integrations should use column names because PayPal may add fields. The report includes case identifiers, reasons, status, filing and response dates, parent transaction references, disputed and refunded amounts, and outcomes. FINAL_CASE_OUTCOME remains blank for unresolved disputes or chargebacks. December adds PROCESSOR_REASON_CODE and BUYER_NOTES compared with July 15. The documented single-account filename is MCR.<yyyymmdd>.<ReportIdentifier>.<ReportingWindow>.<SequenceNumber>.<MajorVersion>.<MinorVersion>.<Format>. The date is the latest or ending data date, the identifier is a BN code or organization name, and the reporting window is A (New York to Los Angeles), H (Los Angeles to Hong Kong), R (Hong Kong to London) or X (London to New York). Sequence numbering starts at 0 and remains mandatory for one file. Major versions increment for significant changes, minor versions increment for any change and are 0 when unchanged. The format is CSV. The linked sample filename omits the separate report identifier shown in the formal pattern. The separate merchant DDR specification does not establish a two-year open-case history or DDR filename for MCR.

[marketplace-case-reconciliation-2026-12-26.md](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation-2026-12-26.md#L9) lines 9, 13, 15, 19, 22, 27, 28, 29, 30, 31, 32, 33, 34, 38, 42, 43, 44, 45, 46, 85, 90, 91, 92, 93, 94, 95, 98, 100, 101, 102, 105, 106, 107 · [July version](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation-2026-07-15.md) · [Related case-report-specification-2026-12-26.md](../../../../raw/paypal-new/reports/case-report-specification-2026-12-26.md)

## Positions 37–39

[Route and search evidence](queries/q37-39/db54cb530101/input.json) · [Audit responses](queries/q37-39/db54cb530101/answer.json)

### 37. PayPal developer portal · Partner reports · Revenue Share Transactions report

[paypal-partner-reports](../../../../wiki/concepts/paypal-partner-reports.md) → [source-paypal-portal-platforms-reports-partner-merchant-reconciliation-revenue-share-transactions](../../../../wiki/sources/paypal/source-paypal-portal-platforms-reports-partner-merchant-reconciliation-revenue-share-transactions.md)

**PASS**  Which December 26 PayPal developer portal route covers Partner reports · Revenue Share Transactions report and what is its scope?

[[paypal-index]] → [[paypal-partner-reports]] → [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-revenue-share-transactions]]. The December 26, 2026 guide at https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions covers partner revenue share reconciliation for Net TPV, Net Revenue and Buy-Sell, including transaction-level calculations and settled payouts.

**PASS**  What does the revenue share report reconcile and who can obtain it?

The report reconciles each transaction’s contribution to the partner’s revenue share payout for a specific period. Match the summary Transfer ID to the payout in the partner’s bank or PayPal account. For each Transfer ID, the summary Payout Amount must equal the sum of contributing transactions’ Revshare Payout in payout currency. Partner Revshare is expressed in record currency. The summary Transfer ID and Payout Amount are optional, and the guide inconsistently specifies Numeric(23,2) and six-decimal rounding for Revshare Payout. Partners must have revenue share payouts enabled with PayPal and SFTP access. PayPal automatically delivers UTF-8 CSV reports after each payout cycle, splitting reports exceeding one million records across files. Read columns by header name.

[revenue-share-transactions-2026-12-26.md](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions-2026-12-26.md#L9) lines 9, 13, 15, 25, 26, 27, 35, 36, 37, 40, 42, 110, 114, 115, 153, 155, 156, 157, 181, 182, 183 · [July version](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/revenue-share-transactions-2026-07-15.md)

### 38. PayPal developer portal · Activity Download report

[paypal-reports](../../../../wiki/concepts/paypal-reports.md) → [source-paypal-portal-reports-activity-download](../../../../wiki/sources/paypal/source-paypal-portal-reports-activity-download.md)

**PASS**  Which December 26 PayPal developer portal route covers Activity Download report and what is its scope?

[[paypal-index]] → [[paypal-reports]] → [[source-paypal-portal-reports-activity-download]]. The December 26, 2026 guide at https://developer.paypal.com/reports/activity-download covers account-level transaction history exports through PayPal’s reporting portal for analysis, account reconciliation and integration with external systems.

**PASS**  What is needed for an Activity Download and how is its report file identified?

Use the reporting portal to select a custom or preset date range and an eligible file format. Each report covers at most 12 months within the preceding seven years and uses UTF-8. PDF has predefined fields. CSV and TAB allow field customization, although mandatory fields cannot be removed. QuickBooks IIF is restricted to US accounts and Quicken QIF to USD. CSV and TAB exports exceeding 50,000 records are split into multiple files packaged in a ZIP archive. The documented filename convention is Download.<format>, where the extension is CSV, TAB, PDF, IIF or QIF. The guide does not specify a separate ZIP filename convention.

[activity-download-2026-12-26.md](../../../../raw/paypal-new/reports/activity-download-2026-12-26.md#L9) lines 9, 13, 19, 21, 22, 23, 24, 25, 26, 27, 35, 36, 40, 43, 48, 49, 50, 51, 52, 56, 161, 162, 163 · [July version](../../../../raw/paypal-new/reports/activity-download-2026-07-15.md)

### 39. PayPal developer portal · Merchant reports · Attempts and Declines report

[paypal-reports](../../../../wiki/concepts/paypal-reports.md) → [source-paypal-portal-reports-attempts-declines](../../../../wiki/sources/paypal/source-paypal-portal-reports-attempts-declines.md)

**PASS**  Which December 26 PayPal developer portal route covers Merchant reports · Attempts and Declines report and what is its scope?

[[paypal-index]] → [[paypal-reports]] → [[source-paypal-portal-reports-attempts-declines]]. The December 26, 2026 merchant guide at https://developer.paypal.com/reports/attempts-declines covers daily payment authorization attempts, successful authorizations and decline reasons for merchants using the Orders v2 API or JavaScript SDK v5 or later. Legacy integrations are excluded.

**PASS**  What does the merchant Attempts and Declines report cover and how does a merchant get access?

The merchant report contains one row per authorization attempt, covering payment methods such as debit cards, credit cards, Apple Pay and Google Pay. It records authorized and declined outcomes, platform, processor and fraud protection decline categories, and applicable PayPal product flags. Fraud decline details, applied risk filters, risk scores and score breakdowns require a PayPal fraud protection subscription. Eligible merchants need SFTP access and retrieve the UTF-8 CSV report from /ppreports/outgoing. PayPal generates it daily before noon in the reporting window’s leading time zone for the previous day (T-1). Files hold up to one million records each. The merchant guide does not establish an account-manager subscription requirement or an unbranded-transaction eligibility condition. Those additional requirements appear in the separate partner report guide.

[attempts-declines-2026-12-26.md](../../../../raw/paypal-new/reports/attempts-declines-2026-12-26.md#L9) lines 9, 13, 15, 17, 23, 24, 25, 27, 29, 30, 31, 32, 77, 88, 98, 99, 100, 101, 102, 103, 104, 105, 106 · [July version](../../../../raw/paypal-new/reports/attempts-declines-2026-07-15.md) · [Related attempts-declines-2026-12-26.md](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/attempts-declines-2026-12-26.md)

## Positions 40–42

[Route and search evidence](queries/q40-42/70fec025bd37/input.json) · [Audit responses](queries/q40-42/70fec025bd37/answer.json)

### 40. PayPal developer portal · Balance Reconciliation report

[paypal-reconciliation](../../../../wiki/concepts/paypal-reconciliation.md) → [source-paypal-portal-reports-balance](../../../../wiki/sources/paypal/source-paypal-portal-reports-balance.md)

**PASS**  Which December 26 PayPal developer portal route covers Balance Reconciliation report and what is its scope?

[[paypal-index]] → [[paypal-reconciliation]] → [[source-paypal-portal-reports-balance]] → [[raw/paypal-new/reports/balance-2026-12-26]]. The December 26, 2026 Balance Reconciliation report guide at https://developer.paypal.com/reports/balance covers daily merchant reconciliation of payments, disputes, fee-incurring events, account balances and bank payouts.

**PASS**  What can a merchant reconcile with the balance report and what is required to receive it?

Merchants can match PayPal receipts to their order management system, reconcile sales, refunds, disputes, fees and withdrawals against end-of-day PayPal balances, and trace bank deposits using Transfer ID. Sum Total Net Fees for fees deducted upfront. For periodically billed gross-settled fees, filter by Merchant Account ID and sum Invoiced Fees, including periodic charges. Event fees appear only in the invoicing currency. Convert gross-settled amounts to the invoice currency when exchange-rate differences cause discrepancies. The report is accessible through the PayPal website or SFTP at /ppreports/outgoing. PayPal generates UTF-8 CSV files daily before noon in the reporting window’s leading time zone, splitting reports exceeding one million records. Read columns by header name. This guide specifies no additional account eligibility, subscription or enrollment requirement for receipt.

[balance-2026-12-26.md](../../../../raw/paypal-new/reports/balance-2026-12-26.md#L9) lines 9, 13, 17, 18, 19, 20, 34, 35, 39, 40, 41, 43, 84, 112, 149, 176, 180, 184, 186, 190, 192, 196, 203, 207 · [July version](../../../../raw/paypal-new/reports/balance-2026-07-15.md)

### 41. PayPal developer portal · Case Report specification

[paypal-reconciliation](../../../../wiki/concepts/paypal-reconciliation.md) → [source-paypal-portal-reports-case-report-specification](../../../../wiki/sources/paypal/source-paypal-portal-reports-case-report-specification.md)

**PASS**  Which December 26 PayPal developer portal route covers Case Report specification and what is its scope?

[[paypal-index]] → [[paypal-reconciliation]] → [[source-paypal-portal-reports-case-report-specification]] → [[raw/paypal-new/reports/case-report-specification-2026-12-26]]. The December 26, 2026 Case Report specification at https://developer.paypal.com/reports/case-report-specification covers the daily merchant Case Report, formerly the Downloadable Dispute Report (DDR). It supports high-volume merchants’ existing dispute and claim workflows, accounting and transaction tracking. It documents access, file structure, fields and versioning. Its version history lists 8.1, and it supports concurrent testing of two versions, including nonconsecutive versions.

**PASS**  Which case report types are described and how does their scope differ?

The guide compares four daily reports. Settlement covers transactions producing money movement eventually swept to another account. Transaction Detail covers transaction events affecting payment history. Agreement covers pre-payment agreements and events, including authorizations and orders. Case covers PayPal payment claims and disputes, including chargebacks. The Case Report includes newly created disputes, status changes during the preceding reporting period, typically 24 hours, and still-open claims from the last two years. It does not provide a complete claims history. Merchants filter and sort the data themselves and can use Invoice ID for internal matching. Its six case classifications are Bank Return, Chargeback, Claim, Dispute, Reversal/Temporary Hold and Unauthorized Claim. Single-account and multiple-account reports differ in account coverage and file naming. The separate Marketplace Case Reconciliation report covers platform cases opened or closed during the reporting period for approved partners that onboard sellers before payment. The merchant DDR requires an SFTP user account, is available through the website and SFTP for 45 days after delivery, and requires explicit third-party read permission. The specification conflicts on file limits, stating 150,000 records in the structure section and one million in the version 8.1 history.

[case-report-specification-2026-12-26.md](../../../../raw/paypal-new/reports/case-report-specification-2026-12-26.md#L9) lines 9, 13, 15, 17, 19, 23, 25, 27, 29, 31, 33, 39, 41, 43, 45, 47, 49, 55, 59, 60, 61, 62, 66, 71, 77, 91, 104, 121, 125, 127, 155, 286, 352 · [July version](../../../../raw/paypal-new/reports/case-report-specification-2026-07-15.md) · [Related marketplace-case-reconciliation-2026-12-26.md](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation-2026-12-26.md)

### 42. PayPal developer portal · Merchant reports · Disbursement Reconciliation report

[paypal-reconciliation](../../../../wiki/concepts/paypal-reconciliation.md) → [source-paypal-portal-reports-disbursement-reconciliation](../../../../wiki/sources/paypal/source-paypal-portal-reports-disbursement-reconciliation.md)

**PASS**  Which December 26 PayPal developer portal route covers Merchant reports · Disbursement Reconciliation report and what is its scope?

[[paypal-index]] → [[paypal-reconciliation]] → [[source-paypal-portal-reports-disbursement-reconciliation]] → [[raw/paypal-new/reports/disbursement-reconciliation-2026-12-26]]. The December 26, 2026 merchant Disbursement Reconciliation Report (DRR) guide at https://developer.paypal.com/reports/disbursement-reconciliation covers automatic settlements, matching bank payouts to their underlying payments, refunds, fees and reversals using Transfer ID. Manual withdrawals, auto sweep and daily reconciliation before payouts belong to the Balance report. The separate embedded-partner DRR has different coverage dates and reconciliation instructions.

**PASS**  What is included in the disbursement report and how can a merchant access it?

The merchant DRR includes successful payouts, associated funding pay-ins and gross-billing automatic fee debits, with transaction amounts, payment methods, settlement details and applicable fee breakdowns. ACH returns or bank rejections appear as reversals in the next report, with returned funds credited to the available balance for the next settlement cycle. Merchants need an active PayPal Business account, a valid settlement bank account, automatic settlements enabled for every settlement currency and account activity from July 2025 onward. Coverage requires successful payouts initiated on or after October 2025 and associated pay-ins on or after July 2025. No successful payouts or any earlier associated pay-in may produce an empty report. Zero or negative balances delay reporting until sufficient funds accumulate and a payout is successfully initiated. Enabling settlements after setup may leave the first day unavailable. Contact the account team or Support for later currency activation or prolonged absence of successful settlements. Merchants can generate reports on demand in the Reports dashboard or subscribe there or through their PayPal account team for daily SFTP delivery to /ppreports/outgoing. Scheduled transactions on T pay out on T+1 and appear on T+2. Delivery is before noon, although the introduction specifies the leading time zone and the access table specifies the account time zone. Files are UTF-8 CSV, split above one million records and parsed by column name. The schema marks Transfer ID optional despite the overview describing every transaction as linked. The merchant deposit check includes applicable net or gross fees and pending settlement amounts for threshold holds. The embedded-partner guide’s March 2026 coverage and settlement-amount-only check do not govern this merchant report.

[disbursement-reconciliation-2026-12-26.md](../../../../raw/paypal-new/reports/disbursement-reconciliation-2026-12-26.md#L9) lines 9, 13, 15, 21, 23, 24, 25, 33, 34, 35, 43, 44, 45, 46, 47, 58, 59, 60, 61, 62, 70, 71, 74, 75, 77, 85, 86, 87, 95, 96, 97, 98, 99, 100, 101, 109, 110, 150, 178, 246, 247, 248, 249, 250 · [July version](../../../../raw/paypal-new/reports/disbursement-reconciliation-2026-07-15.md) · [Related disbursement-reconciliation-report-2026-12-26.md](../../../../raw/paypal-new/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report-2026-12-26.md)

## Positions 43–45

[Route and search evidence](queries/q43-45/5f95ee7ccdf5/input.json) · [Audit responses](queries/q43-45/5f95ee7ccdf5/answer.json)

### 43. PayPal developer portal · Fees report

[paypal-reports](../../../../wiki/concepts/paypal-reports.md) → [source-paypal-portal-reports-fees-reports](../../../../wiki/sources/paypal/source-paypal-portal-reports-fees-reports.md)

**PASS**  Which December 26 PayPal developer portal route covers Fees report and what is its scope?

[[paypal-index]] → [[paypal-reports]] → [[source-paypal-portal-reports-fees-reports]] → https://developer.paypal.com/reports/fees-reports. The December 26, 2026 guide covers transaction-level card-processing fees for merchants using IC++ pricing. The report is available exclusively as UTF-8 CSV through the merchant portal or SFTP. The guide specifies creation on the sixth of each month and daily availability by noon in the reporting window’s leading time zone.

**PASS**  What fees can the merchant investigate with this report and how should it be used?

Merchants can investigate issuer interchange fees, card-network scheme fees and PayPal fees, including applicable rates, fixed charges and transaction totals. Passthrough fees equal interchange plus scheme fees. Select all records sharing the merchant account ID, identify the transaction accruing each fee through Related record type and aggregate the three fee components. Use the monthly statement for complete monthly scheme fees because some charges cannot be attributed to individual transactions and are omitted. Integrate by column name because fields can be added. The specification and field tables disagree on RH/RD assignments and date separators. December adds six optional analytical fields beyond July’s 34 detail columns. The separate reporting overview restricts its Fee Transaction report recommendation to gross-billed IC++ merchants, while this guide explicitly specifies IC++ pricing alone.

[fees-reports-2026-12-26.md](../../../../raw/paypal-new/reports/fees-reports-2026-12-26.md#L9) lines 9, 13, 15, 17, 18, 21, 27, 28, 30, 42, 44, 45, 46, 47, 48, 49, 51, 57, 58, 73, 76, 84, 85, 90, 91, 99, 105, 107, 109, 111, 112, 113, 114, 118, 123 · [July version](../../../../raw/paypal-new/reports/fees-reports-2026-07-15.md)

### 44. PayPal developer portal · Monthly and custom statements

[paypal-reports](../../../../wiki/concepts/paypal-reports.md) → [source-paypal-portal-reports-monthly-custom-statements](../../../../wiki/sources/paypal/source-paypal-portal-reports-monthly-custom-statements.md)

**PASS**  Which December 26 PayPal developer portal route covers Monthly and custom statements and what is its scope?

[[paypal-index]] → [[paypal-reports]] → [[source-paypal-portal-reports-monthly-custom-statements]] → https://developer.paypal.com/reports/monthly-custom-statements. The December 26, 2026 guide covers UTF-8 PDF and CSV statements for any merchant with reporting portal access. They reconcile beginning and ending balances, debits, credits and transaction activity against internal accounting records. The guide excludes pending transactions and describes coverage as balance-affecting activity, although its activity table also lists a non-balance-impacting category.

**PASS**  What availability and retention limits apply to monthly and custom statements?

Monthly statements are available after the second of each month, with automatic PDF generation by the tenth in some countries. The portal provides up to two years of monthly history. Custom statements can cover any period within the preceding three years, but the portal retains access to only 12 custom statements, listed in request order. Coverage runs from 00:00:00 on the first day through 23:59:59 on the last day in the account time zone. Current-day custom data stops at the displayed time, and time-zone changes affect subsequently generated statements only. Refresh custom requests after two minutes to check readiness. PDFs omit all transaction details above 10,000 transactions, except monthly statements for merchants in AU, DE, ES, FR, GB and IT. CSV files exceeding 150,000 records split into a ZIP with column names only in the first file. Monthly MIF details apply only to merchants transacting in currencies for ES, FR, GB and IT. Where automatic PDF generation applies, earlier downloads omit MIF details and the Download link refreshes with the updated PDF by the tenth. December also documents informational cryptocurrency estimates for US sellers and monthly gross-billed fee summaries for IC++ merchants.

[monthly-custom-statements-2026-12-26.md](../../../../raw/paypal-new/reports/monthly-custom-statements-2026-12-26.md#L9) lines 9, 13, 15, 21, 23, 24, 28, 30, 32, 46, 48, 52, 54, 56, 58, 103, 104, 110, 112, 139, 150, 152, 167, 178, 182, 188, 211, 212, 230, 237 · [July version](../../../../raw/paypal-new/reports/monthly-custom-statements-2026-07-15.md)

### 45. PayPal developer portal · Merchant reporting overview

[paypal-reports](../../../../wiki/concepts/paypal-reports.md) → [source-paypal-portal-reports-overview](../../../../wiki/sources/paypal/source-paypal-portal-reports-overview.md)

**PASS**  Which December 26 PayPal developer portal route covers Merchant reporting overview and what is its scope?

[[paypal-index]] → [[paypal-reports]] → [[source-paypal-portal-reports-overview]] → https://developer.paypal.com/reports/overview. The December 26, 2026 Merchant reporting overview helps merchants select reports for monitoring and reconciling transactions, revenue, fees, payouts and disputes across one or more merchant accounts. PayPal encourages new and existing users to adopt the recommended reports while continuing to support other reports.

**PASS**  Which reports are recommended for reconciliation and how does a merchant reach the dashboard?

For daily payments and fees, use Balance Reconciliation Report for net or gross billing, available on demand or by subscription, with Settlement Report by subscription for legacy merchants. For automated payouts only, use Disbursement Reconciliation Report through either access method. For all activity, including pending and declined transactions, use Activity Download Report on demand or Transaction Detail Report by subscription. For gross-billed IC++ card fees, use Fee Transaction report through either method. Use Monthly Statement report on demand for monthly balances and Orders report by subscription for outstanding authorized, uncaptured orders. July also listed on-demand Transaction Detail access. December lists subscription alone, which does not establish withdrawal of on-demand access. Log in to the PayPal Business account and navigate to the Reporting Dashboard for on-demand downloads. Subscription reports arrive through the SFTP Dropbox or Reporting Dashboard selected during setup. The guide provides an embedded navigation video whose title refers to revenue share reconciliation, without a written menu sequence. The separate Attempts and Declines report has its own Orders v2 or JavaScript SDK v5-or-later eligibility requirement, which does not govern dashboard access generally.

[overview-2026-12-26.md](../../../../raw/paypal-new/reports/overview-2026-12-26.md#L7) lines 7, 8, 14, 18, 22, 24, 25, 29, 30, 31, 32, 33, 34, 35, 38, 39, 44, 46, 48 · [July version](../../../../raw/paypal-new/reports/overview-2026-07-15.md) · [Related attempts-declines-2026-12-26.md](../../../../raw/paypal-new/reports/attempts-declines-2026-12-26.md)

## Positions 46–48

[Route and search evidence](queries/q46-48/7871acf08be1/input.json) · [Audit responses](queries/q46-48/7871acf08be1/answer.json)

### 46. PayPal developer portal · Transaction event code (T-code) reference

[paypal-reconciliation](../../../../wiki/concepts/paypal-reconciliation.md) → [source-paypal-portal-reports-reference-t-codes](../../../../wiki/sources/paypal/source-paypal-portal-reports-reference-t-codes.md)

**PASS**  Which December 26 PayPal developer portal route covers Transaction event code (T-code) reference and what is its scope?

The December 26, 2026 Transaction event code (T-code) reference is at https://developer.paypal.com/reports/reference/t-codes, via [[paypal-reconciliation]] → [[source-paypal-portal-reports-reference-t-codes]]. It organizes transaction events by category, describing each code, its credit or debit direction and applicable conditions for consistent report parsing and reconciliation. It also covers informational entries that leave balances unchanged. PayPal warns that the reference may change.

**PASS**  What does a T-code identify and how are its characters structured?

PayPal assigns every transaction event a five-character alphanumeric T-code that classifies the merchant transaction type by money movement and direction. The format is T<event-group><event-type-code>. The initial T is followed by a two-digit general accounting event group and a two-digit specific event type. The event group alone suffices for reconciliation and report parsing. Credit (CR) or debit (DR) depends on the reporting subject where both directions apply. For example, T0006 is a credit for the receiving seller and a debit for the paying buyer.

[t-codes-2026-12-26.md](../../../../raw/paypal-new/reports/reference/t-codes-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 17, 22, 27, 28, 30, 32, 175, 179, 203 · [July version](../../../../raw/paypal-new/reports/reference/t-codes-2026-07-15.md) · [Related terminology-2026-12-26.md](../../../../raw/paypal-new/reports/reference/terminology-2026-12-26.md)

### 47. PayPal developer portal · Reporting terminology

[paypal-reconciliation](../../../../wiki/concepts/paypal-reconciliation.md) → [source-paypal-portal-reports-reference-terminology](../../../../wiki/sources/paypal/source-paypal-portal-reports-reference-terminology.md)

**PASS**  Which December 26 PayPal developer portal route covers Reporting terminology and what is its scope?

The December 26, 2026 Reporting terminology guide is at https://developer.paypal.com/reports/reference/terminology, via [[paypal-reconciliation]] → [[source-paypal-portal-reports-reference-terminology]]. It defines standardized accounting record types and subtypes, payment method and payment instrument classifications, and filename conventions for individual merchant reports. The method and instrument tables contain different subtype lists. The filename specification gives conflicting maximum lengths of 185 and 200 characters.

**PASS**  How do record types and subtypes help interpret a reporting entry?

The record type identifies the broad accounting category of a transaction. The record subtype supplies the more specific classification needed to interpret and account for the entry appropriately. Some entries have no subtype. For example, a Sale can have no subtype or identify an Invoice payment. A Refund can reference the original PayPal payment, reference the original authorization, or be non-referenced when the original payment was made offline.

[terminology-2026-12-26.md](../../../../raw/paypal-new/reports/reference/terminology-2026-12-26.md#L9) lines 9, 13, 15, 17, 21, 22, 151, 153, 155, 166, 169, 177, 185, 187, 206 · [July version](../../../../raw/paypal-new/reports/reference/terminology-2026-07-15.md) · [Related t-codes-2026-12-26.md](../../../../raw/paypal-new/reports/reference/t-codes-2026-12-26.md)

### 48. PayPal developer portal · Transaction detail report

[paypal-reconciliation](../../../../wiki/concepts/paypal-reconciliation.md) → [source-paypal-portal-reports-transaction-detail](../../../../wiki/sources/paypal/source-paypal-portal-reports-transaction-detail.md)

**PASS**  Which December 26 PayPal developer portal route covers Transaction detail report and what is its scope?

The December 26, 2026 Transaction Detail report specification is at https://developer.paypal.com/reports/transaction-detail, via [[paypal-reconciliation]] → [[source-paypal-portal-reports-transaction-detail]]. It documents the daily SFTP report, including delivery, filenames, file structure and field definitions. It covers every account transaction, including those without balance impact, summarizes credits and debits by currency and details individual payments for any single day in the preceding 45 days. The intended audience includes merchants and payment processing partners. The guide requires approved merchant status and an SFTP account for SFTP retrieval.

**PASS**  How does a merchant learn about new or revised versions of the transaction detail report?

When PayPal supports multiple report versions, it notifies merchants of new versions and the deprecation of older versions. PayPal maintains business and technical notification contacts and explicitly lists new-version availability as a notification event. It recommends a distribution list or email alias so multiple recipients receive notices. Merchants can receive two versions concurrently for testing and integration, including non-consecutive versions. Contact the PayPal account manager or customer support to provide the notification alias, enable different versions or change report distribution.

[transaction-detail-2026-12-26.md](../../../../raw/paypal-new/reports/transaction-detail-2026-12-26.md#L6) lines 6, 7, 8, 11, 15, 20, 21, 31, 32, 34, 36, 40, 42, 43, 49, 54, 55, 56, 57, 58, 96, 245 · [July version](../../../../raw/paypal-new/reports/transaction-detail-2026-07-15.md)
