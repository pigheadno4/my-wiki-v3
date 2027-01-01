# P04 retrieval audit

Independent reviewers received up to three installed guides from a single review group, their verified routes and complete primary captures. All 16 July comparisons were for different URLs. Each guide had two questions fixed in the manifest before classification. The reviewers supplied answers and graded the retrieval evidence. This tests assisted retrieval on the assigned guide. It does not establish unaided search accuracy or current product availability.

Start at the [root index](../../../../wiki/index.md), continue through [PayPal](../../../../wiki/paypal-index.md) and follow the assigned concept or a source link to the dated capture.

## Positions 1–1

[Evidence and questions](queries/q01-01/7005f69b7534/input.json) · [Reviewer answers](queries/q01-01/7005f69b7534/answer.json)

### 1. PayPal developer portal · Universal Commerce Protocol integration with PayPal

[Source](../../../../wiki/sources/paypal/source-paypal-portal-agent-ready-universal-commerce-protocol-with-paypal.md) · [December evidence](../../../../raw/paypal-new/agent-ready/universal-commerce-protocol-with-paypal-2026-12-26.md) · Lines 11, 15, 19, 23, 24, 25, 26, 34, 84, 85, 86, 88, 90, 94, 125, 129, 131, 133, 134, 140, 141, 145, 165, 167, 186, 187, 191, 195, 197, 206, 208, 209

**PASS**  Which December 26, 2026 PayPal portal route covers Universal Commerce Protocol integration with PayPal and what is its scope?

The December 26, 2026 route is /agent-ready/universal-commerce-protocol-with-paypal, titled Universal Commerce Protocol integration with PayPal. It covers Google Pay UCP checkout in Google AI Mode (Gemini) through PayPal Orders v2 and its payment_source.google_pay object. It applies to direct, connected and embedded PayPal merchants with an active account, Google Pay enabled and Google UCP merchant registration completed. Familiarity with Orders v2 and the Google Pay payment-source object is also required.

**PASS**  Which checkout actors, credentials and payment processing steps are distinguished for each integration?

Standard Google Pay tokenizes client-side. With UCP, Google tokenizes server-side and sends the encrypted ECv2 credential to the merchant’s checkout completion endpoint. All three merchant integration paths share the documented flow. Configure PAYMENT_GATEWAY with paypalppcp and the individual merchant’s encrypted PayPal account ID, distinct from PayPal’s shared Google gateway ID. Only PAN_ONLY is supported, yielding an FPAN credential. CRYPTOGRAM_3DS is excluded. No tokenization key or SDK version is required. The merchant must Base64-encode the original credential.token string directly without parsing, decrypting or reserializing it, then submit it inline in payment_source.google_pay.token to POST /v2/checkout/orders. The decrypted_token field does not apply. PayPal decodes and decrypts the credential, builds the funding instrument and processes payment without separate payment-source confirmation. CAPTURE creates the order and captures immediately. AUTHORIZE creates the order and authorizes payment for the merchant to capture later. Include Prefer: return=representation for capture details and a unique PayPal-Request-Id reused on retries to prevent duplicate orders. The successful CAPTURE example distinguishes the completed order from its separately identified completed capture.

## Positions 2–8

[Evidence and questions](queries/q02-08/af606fbcf930/input.json) · [Reviewer answers](queries/q02-08/af606fbcf930/answer.json)

### 2. PayPal developer portal · Integrate PayPal REST APIs

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-integration.md) · [December evidence](../../../../raw/paypal-new/api/rest/integration-2026-12-26.md) · Lines 9, 13, 17, 19, 23, 31, 35, 36, 44, 45, 53, 54

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate PayPal REST APIs and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/api/rest/integration, reached through [[paypal-developer-integration]] → [[source-paypal-portal-api-rest-integration]]. It covers server-side REST integration for accepting payments, managing carts and orders, and migrating existing Orders or Payments v1 integrations.

**PASS**  Which REST paths or API versions are contrasted and what must an integrator check before changing integrations?

Choose Commerce Cart API (/api/rest/integration/commerce-cart-api) for agent-initiated checkout to create, update and complete carts. Choose Orders v2 (/api/rest/integration/orders-api) for buyer-initiated checkout to create, update, authorize and capture orders. Existing Orders v1 integrations migrate to Orders v2. Deprecated Payments v1 integrations migrate to both Orders v2 and Payments v2. Check the checkout initiator and existing API before selecting a guide. Exchange client credentials for an OAuth 2.0 access token, keep the secret server-side, test against api-m.sandbox.paypal.com, then switch to live credentials and api-m.paypal.com. Subscribe to webhooks for external events. The linked Payment Method Tokens v3 vault reference is US only. This overview does not provide operation-level migration instructions.

### 7. PayPal developer portal · Orders API v1 → v2 integration upgrade guide

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-integration-orders-api-v1-v2-migration.md) · [December evidence](../../../../raw/paypal-new/api/rest/integration/orders-api/v1-v2-migration-2026-12-26.md) · Lines 9, 13, 15, 17, 19, 24, 25, 26, 31, 32, 33, 34, 38, 39, 94, 95, 96, 97, 98, 99, 100, 101, 122, 139, 146, 154, 227, 274, 356, 396, 398, 579, 580, 604, 628, 631, 635, 639, 640, 641, 645, 670, 671, 680, 738, 739, 761, 770, 771, 772, 773, 774, 781, 789, 796, 797, 809, 810, 848, 870, 876, 910

**PASS**  Which December 26, 2026 PayPal portal route covers Orders API v1 → v2 integration upgrade guide and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/api/rest/integration/orders-api/v1-v2-migration, reached through [[paypal-developer-integration]] → [[source-paypal-portal-api-rest-integration-orders-api-v1-v2-migration]]. It covers migrating an existing server-side Orders REST API v1 integration to Orders v2, including eight mapped operations, request and response restructuring, checkout execution, cancellation, statuses and notifications.

**PASS**  Which REST paths or API versions are contrasted and what must an integrator check before changing integrations?

Audit /v1/checkout/orders callers before moving create and show operations to /v2/checkout/orders. Resolve two structural gaps first. DELETE has no v2 equivalent or CANCELED state and returns 404. Record cancellation locally, withhold capture or authorization and allow expiry. After buyer approval, replace POST /v1/checkout/orders/{id}/pay according to intent. SALE becomes CAPTURE and uses POST /v2/checkout/orders/{id}/capture. AUTHORIZE uses POST /v2/checkout/orders/{id}/authorize, followed by POST /v2/payments/authorizations/{auth_id}/capture using the returned authorization ID. Approval alone does not establish payment completion. SALE fails v2 validation with 400 and the old pay path returns 404. Check the new PATCH, confirm-payment-source and tracking operations. Move redirects and checkout preferences into payment_source.{source}.experience_context, handle approve without payment_source and payer-action with it dynamically, validate amount breakdowns to avoid 422, and update item, address, payer, payments and status parsing. FAILED becomes VOIDED, IN_PROGRESS and PARTIALLY_COMPLETED disappear, and PAYER_ACTION_REQUIRED is introduced. Platform fees and disbursement mode require PayPal Complete Payments Platform approval. Replace partner_fee_details with payment_instruction.platform_fees[]. Set disbursement_mode at creation. The pitfalls section also permits pre-capture PATCH and qualifies the earlier statement that capture-time values are ignored by warning that validation errors are also possible. OAuth 2.0 remains unchanged. Use PayPal-Request-Id for create, capture and authorize retries. Replace notify_url with webhooks because accepting that field produces no IPN. Verify signatures and confirm PAYMENT.CAPTURE.COMPLETED delivery before retiring live IPN listeners. Test with sandbox buyer and seller accounts and sandbox credentials before switching to the live host and separate live credentials.

### 8. PayPal developer portal · Payments API v1 → v2 integration upgrade guide

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-integration-payments-api-v1-v2-migration.md) · [December evidence](../../../../raw/paypal-new/api/rest/integration/payments-api/v1-v2-migration-2026-12-26.md) · Lines 9, 13, 15, 17, 19, 24, 25, 26, 30, 31, 36, 37, 38, 39, 43, 44, 45, 78, 80, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 162, 163, 223, 331, 457, 458, 483, 503, 508, 547, 549, 607, 609, 613, 621, 622, 634, 635, 639, 643, 644, 645, 649, 655, 659, 664, 676, 682, 687, 699, 743, 781, 795, 796, 797, 798, 799, 803, 841, 843, 883, 884, 885, 887, 900, 907, 923, 941, 953, 954, 963, 968, 969, 1053

**PASS**  Which December 26, 2026 PayPal portal route covers Payments API v1 → v2 integration upgrade guide and what is its scope?

The December 26, 2026 route is https://developer.paypal.com/api/rest/integration/payments-api/v1-v2-migration, reached through [[paypal-developer-integration]] → [[source-paypal-portal-api-rest-integration-payments-api-v1-v2-migration]]. It covers 19 mapped operations in the server-side migration from deprecated Payments v1 to Orders v2 for checkout and Payments v2 for subsequent payment processing. It specifies no SDK version.

**PASS**  Which REST paths or API versions are contrasted and what must an integrator check before changing integrations?

Inventory /v1/payments/payment and its related operations. Move creation, individual order retrieval and updates to /v2/checkout/orders. After buyer approval, replace POST /v1/payments/payment/{id}/execute with POST /v2/checkout/orders/{id}/capture for sale → CAPTURE or /authorize for authorize → AUTHORIZE, followed by POST /v2/payments/authorizations/{auth_id}/capture for authorized funds. Remove execution-time payer_id and amount overrides. Adjust amounts through pre-execution PATCH using reference_id selectors. Move sale and capture queries and refunds to /v2/payments/captures, authorization operations to /v2/payments/authorizations and refund queries to /v2/payments/refunds. Resolve three gaps before migration. First, GET /v1/payments/payment has no v2 listing equivalent. Independently migrate to GET /v1/reporting/transactions with its different query, pagination and response model. Second, limited-release AS2 order intent requires explicit Account Manager enablement and PayPal-only buyer checkout. Billing agreements, cards, vaulted methods, multiple sellers and Connected, Managed or Embedded Path partners are excluded. Use AUTHORIZE with ORDER_SAVED_ON_AUTHORIZE or ORDER_SAVED_EXPLICITLY, which requires /save before authorization. Direct AS2 order capture is unavailable. Authorize first, then capture through Payments v2. The order remains SAVED after authorization and reaches COMPLETED only after final_capture is true on capture. Third, order capture, authorization capture, order authorization and capture refunds return minimal data by default. Request Prefer: return=representation for full details. Authorization void defaults to 204 with an optional full representation, while order PATCH always returns 204 and requires GET to read changes. Check the inverted authorization-capture default. V1 effectively finalized capture, whereas v2 defaults final_capture to false, leaving authorization open and potentially holding buyer funds. Explicitly set true on the final capture. Standard OAuth remains unchanged. Partners acting for sellers need PayPal-Auth-Assertion on captures and refunds. Platform fees and disbursement require PayPal Complete Payments Platform approval. Audit PAY- identifiers, which do not map to v2 order IDs, payer and purchase-unit fields, uppercase statuses, parent links and fee parsing. Reauthorization accepts only amount, and full refunds require an explicit empty JSON object. PayPal-Request-Id retention falls from 30 days to six hours by default, extendable to 72 hours by Account Manager agreement. Expired-key retries risk duplicate charges without warning. Replace notify_url with signature-verified webhooks, distinguish order approval from capture completion and retain IPN listeners until webhooks are live and verified. Test with sandbox buyer and seller accounts before switching the host and OAuth credentials to live.

## Positions 3–5

[Evidence and questions](queries/q03-05/aeb3833a336a/input.json) · [Reviewer answers](queries/q03-05/aeb3833a336a/answer.json)

### 3. PayPal developer portal · How the Commerce Cart API supports AI-powered shopping carts

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-integration-commerce-cart-api.md) · [December evidence](../../../../raw/paypal-new/api/rest/integration/commerce-cart-api-2026-12-26.md) · Lines 11, 15, 17, 19, 21, 23, 25, 29, 31, 34, 35, 39, 41, 43, 45, 47, 49, 57, 58, 59, 60, 61, 63, 69, 70, 93, 97

**PASS**  Which December 26, 2026 PayPal portal route covers How the Commerce Cart API supports AI-powered shopping carts and what is its scope?

The December 26, 2026 route is [[paypal-commerce-cart]] → [[source-paypal-portal-api-rest-integration-commerce-cart-api]] → https://developer.paypal.com/api/rest/integration/commerce-cart-api. This REST overview explains agent-initiated, server-to-server shopping cart management and checkout on connected seller storefronts for customers. It distinguishes standard buyer-initiated Orders API checkout and Store Sync's synchronization of existing cart data. The overview does not specify an API version. Access requires an approved scope and regional availability confirmed through a PayPal account representative.

**PASS**  How are cart state, checkout or payment actions distinguished, including any conditions or constraints documented on this route?

The agent creates one cart from seller item IDs and quantities, retrieves calculated prices, taxes and shipping options, and updates items, addresses and preferences. Check status after every response. CREATED allows updates or payment when all required information is present. INCOMPLETE blocks payment until missing fields and validation issues are resolved. PAYER_ACTION_REQUIRED requires presenting the payer-action link for customer authentication and approval. Some flows require customer approval of the cart and payment method, producing APPROVED. Others proceed directly from CREATED. From an eligible CREATED or APPROVED cart, the agent calls Complete a cart payment using the customer's PayPal wallet or guest card checkout, optionally requesting a saved payment method. Only COMPLETED confirms payment processing and order finalization, with the seller order number and confirmation and tracking links. The overview prohibits further operations after completion. It specifies no separate capture operation or processing deadline. Standard merchant fees apply.

### 4. PayPal developer portal · Integrate the Commerce Cart API to build AI-powered shopping carts

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-integration-commerce-cart-api-integrate.md) · [December evidence](../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/integrate-2026-12-26.md) · Lines 11, 15, 17, 23, 25, 26, 31, 40, 41, 47, 104, 109, 110, 112, 120, 121, 122, 123, 124, 137, 146, 154, 341, 352, 532, 533, 534, 535, 546, 570, 573, 792, 796, 798, 800, 807, 822, 826, 831, 832, 833, 835, 837, 1069, 1074, 1075, 1076, 1077, 1089, 1090, 1091, 1092, 1097, 1101, 1105, 1111, 1154, 1157, 1198, 1312, 1409, 1457, 1462, 1482, 1507, 1509, 1513, 1554, 1645, 1646, 1666, 1667, 1668, 1669, 1694, 1721, 1725

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate the Commerce Cart API to build AI-powered shopping carts and what is its scope?

The December 26, 2026 route is [[paypal-commerce-cart]] → [[source-paypal-portal-api-rest-integration-commerce-cart-api-integrate]] → https://developer.paypal.com/api/rest/integration/commerce-cart-api/integrate. This Commerce Cart REST v1 implementation guide covers creating, retrieving and updating carts and completing payments for AI agents and LLM applications. It requires an enabled PayPal partner account, representative-enabled OAuth scopes for standard or first-party operations, client credentials, a connected sandbox seller storefront, HTTPS with TLS 1.2 or higher and secure token management. Access tokens expire after 32,400 seconds. Live use requires live credentials and endpoints, enabled live scopes, an activated linked seller and supported regional availability.

**PASS**  How are cart state, checkout or payment actions distinguished, including any conditions or constraints documented on this route?

Create one cart with seller catalog item IDs and string quantities. Verify seller support before offering multi-item checkout with combined shipping and one payment. GET retrieves current state. Updating items replaces the complete list and removes omitted items. Select shipping through Update, since /complete does not accept selected_shipping_option. Resolve all cart-level and per-item validation issues, including partial failures and extended 422 responses, before payment. INCOMPLETE requires corrections. PAYER_ACTION_REQUIRED requires redirecting the customer through payer-action for authentication and approval. Only CREATED or APPROVED with no unresolved issues permits POST /v1/commerce/carts/{cart_id}/complete. CREATED requires exactly one of paypal or paypal_guest. Neither produces 422 PAYMENT_METHOD_REQUIRED and both produce 422 MULTIPLE_PAYMENT_METHOD. APPROVED permits an empty object using the customer's established wallet, qualifying the general one-source troubleshooting instruction. Guest checkout requires a vaulted card ID, works only at completion and may require additional customer information or a security code. Correct missing addresses through Update and other missing fields through /complete. Invalid card tokens and issuer or network declines can prevent payment. COMPLETED confirms processed payment and seller order creation, prevents edits and returns confirmation and tracking details. A fresh completion attempt on a completed cart returns 422. Optional partner-owned wallet vaulting can be requested at creation or completion using ON_COMPLETION. Failed purchases create no token. A successful purchase can still have vault status FAILED, so verify VAULTED before reuse. After a 500, payment may already have succeeded. Retry with exponential backoff and the original PayPal-Request-Id within 72 hours. The same completion key replays the original response even if the body changes. Without a key, retrieve the cart first and stop if COMPLETED. Correct 4xx failures and use a new key. The guide specifies no separate capture operation. Sandbox payments are simulated and standard merchant fees apply to transactions.

### 5. PayPal developer portal · Build your first cart and payment with the Commerce Cart API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-integration-commerce-cart-api-quick-start.md) · [December evidence](../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/quick-start-2026-12-26.md) · Lines 11, 15, 21, 22, 23, 30, 31, 32, 33, 41, 58, 62, 64, 68, 73, 86, 88, 124, 126, 132, 137, 141, 142, 175, 181, 182, 183, 185, 189, 193, 194, 195, 196, 197, 205, 217, 229, 233, 234, 240, 244, 245, 246, 270

**PASS**  Which December 26, 2026 PayPal portal route covers Build your first cart and payment with the Commerce Cart API and what is its scope?

The December 26, 2026 route is [[paypal-commerce-cart]] → [[source-paypal-portal-api-rest-integration-commerce-cart-api-quick-start]] → https://developer.paypal.com/api/rest/integration/commerce-cart-api/quick-start. This Commerce Cart REST v1 sandbox quick start demonstrates obtaining an OAuth bearer token, creating a seller storefront cart, completing a first test payment and verifying the result. It requires a partner account with Commerce Cart API access, sandbox client credentials, a connected sandbox seller storefront and an HTTP client. Availability is limited to supported regions confirmed through PayPal.

**PASS**  How are cart state, checkout or payment actions distinguished, including any conditions or constraints documented on this route?

Exchange client credentials for a bearer token and observe its expires_in lifetime. Create the cart using PayPal catalog item IDs and quantities. Shipping and billing addresses are optional at creation. Use a unique PayPal-Request-Id per new cart. A new cart returns HTTP 201 and reuse returns HTTP 200 with the existing cart. This quick start specifies no replay window. Save the cart ID. CREATED permits updates or payment. If approval is required, verify APPROVED before calling POST /v1/commerce/carts/{CART-ID}/complete. APPROVED means the customer approved the cart and payment method, with payment still to be completed. For PAYER_ACTION_REQUIRED, redirect the customer to payer-action and wait for authentication and approval. For INCOMPLETE, resolve validation issues and supply missing fields before retrying. The example explicitly supplies PayPal wallet funding. Completion may take time, with no stated deadline or separate capture step. Verify COMPLETED, payment_confirmation.merchant_order_number and the seller's thank-you and tracking links. The guide says GET can check status at any time but also prohibits further operations after COMPLETED, leaving post-completion retrieval ambiguous. HTTP 400 indicates invalid input, 401 authentication failure, 403 insufficient permissions and 422 business validation failures such as invalid catalog items or insufficient inventory.

## Positions 6–6

[Evidence and questions](queries/q06-06/f7cefd0dc9f5/input.json) · [Reviewer answers](queries/q06-06/f7cefd0dc9f5/answer.json)

### 6. PayPal developer portal · Commerce Cart API reference

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-rest-integration-commerce-cart-api-reference.md) · [December evidence](../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/reference-2026-12-26.md) · Lines 11, 15, 24, 30, 31, 42, 45, 53, 59, 60, 61, 262, 265, 287, 442, 445, 466, 483, 484, 505, 514, 902, 905, 907, 921, 925, 931, 932, 933, 934, 940, 947, 953, 964, 1143, 1153, 1154, 1155, 1156, 1157, 1160, 1249, 1302, 1306, 1318, 1320, 1333, 1337, 1356, 1397, 1398, 1399, 1400, 1401, 1434, 1435, 1436, 1444, 1445, 1493, 1559, 1596, 1611, 1615, 1625

**PASS**  Which December 26, 2026 PayPal portal route covers Commerce Cart API reference and what is its scope?

[[paypal-index]] → [[paypal-commerce-cart]] → [[source-paypal-portal-api-rest-integration-commerce-cart-api-reference]] → https://developer.paypal.com/api/rest/integration/commerce-cart-api/reference. The December 26, 2026 capture documents Commerce Cart API v1, with documentation revision 1.3. It covers creating, retrieving, updating and completing seller-storefront carts under `/v1/commerce/carts`, including request and response fields, validation, errors, PayPal wallet payments, vaulted-card guest checkout and optional wallet vaulting. Every request requires an OAuth 2.0 bearer token with the applicable standard or first-party scope. Availability is limited to supported regions, which the PayPal account representative must confirm. Standard PayPal merchant fees apply.

**PASS**  How are cart state, checkout or payment actions distinguished, including any conditions or constraints documented on this route?

Creation groups the seller's catalog items into one cart for a single payment and combined shipping. GET retrieves current state without processing payment. Updates recalculate pricing and replace the entire item list when `items` is supplied, removing omitted items. Select shipping through `/update` using an available option ID. Despite the generic object description mentioning completion, `/complete` explicitly rejects `selected_shipping_option`. Generic `PICKUP` is deprecated in favor of `PICKUP_IN_STORE` or `PICKUP_FROM_PERSON`. `CREATED` permits updates or payment and requires exactly one source at completion, either `paypal` or `paypal_guest`. Both produce 422 `MULTIPLE_PAYMENT_METHOD`, and neither produces 422 `PAYMENT_METHOD_REQUIRED`. `APPROVED` means the customer approved the cart and established a wallet method, so `{}` can complete payment. `PAYER_ACTION_REQUIRED` requires redirecting the customer to `payer-action` and waiting for authentication and approval. `INCOMPLETE` requires resolving missing information or validation issues before checkout, including all affected items even when other items succeeded. Guest checkout requires no PayPal account but requires a valid vaulted card token from the Card Vaulting API. It applies only to `/complete` and is ignored on creation or update. Network or risk checks may require a security code or additional customer details. Resolve missing addresses through `/update` before retrying completion and supply other missing fields under `paypal_guest`. Invalid or expired tokens and issuer or network declines are separate 422 failures. Successful POST `/complete` processes payment, finalizes the seller's order and makes the cart `COMPLETED` and unmodifiable. No separate capture operation or capture delay is documented. Reusing the optional `PayPal-Request-Id` within 72 hours returns HTTP 200 with the existing cart or original completion response without duplicating creation or payment. Use a new ID for each payment. Partners may request wallet vaulting at creation or completion, with only `ON_COMPLETION` supported. Vault creation occurs after completion and can return `FAILED` despite successful payment. Only `VAULTED` supplies the payment token ID and management links. The billing agreement ID is restricted to approved legacy partners.

## Positions 9–11

[Evidence and questions](queries/q09-11/b995f2bef57f/input.json) · [Reviewer answers](queries/q09-11/b995f2bef57f/answer.json)

### 9. PayPal developer portal · Low-code buy button

[Source](../../../../wiki/sources/paypal/source-paypal-portal-guides-low-code-buy-button.md) · [December evidence](../../../../raw/paypal-new/guides/low-code-buy-button-2026-12-26.md) · Lines 13, 16, 20, 22, 26, 28, 56, 62, 70, 92, 98, 106, 108, 112, 115, 125, 131, 141, 151, 174, 175, 176, 196, 214, 215, 219, 231, 233, 237

**PASS**  Which December 26, 2026 PayPal portal route covers Low-code buy button and what is its scope?

https://developer.paypal.com/guides/low-code-buy-button via [[paypal-checkout]] → [[source-paypal-portal-guides-low-code-buy-button]]. The December 26, 2026 guide covers dashboard-generated Buy Buttons for PayPal-hosted checkout without a merchant backend or API integration. A PayPal Business account is required. Personal accounts can upgrade for free. The recommended stacked buttons use JavaScript SDK v5, while the single HTML button requires no SDK or script.

**PASS**  How does this example initiate and complete checkout and which parts are specific to this integration?

The merchant configures the product, price, currency and checkout presentation in the dashboard, then embeds the generated button. The buyer clicks it and pays through PayPal-hosted checkout, with a configurable confirmation after payment. The guide documents no merchant-side order creation, approval callback or capture operation, and does not specify capture timing. Stacked buttons require the generated hosted-buttons SDK script once per page, unchanged query parameters and a rendering snippet for each product on that same page. The HTML-only example submits a form to PayPal in a new window. Each product needs a unique hostedButtonId and all buttons on one page must share a currency. Duplicate IDs render only the first instance, and mixed currencies silently prevent subsequent buttons from rendering. Dashboard edits are saved server-side, with fresh embed code needed only after a currency change. PayPal, Pay Later, Venmo, Apple Pay and major cards depend on customer country and eligibility.

The source correctly qualifies the overview's blanket no-SDK statement by distinguishing the v5 stacked integration from the script-free HTML option.

### 10. PayPal developer portal · Build a checkout with Next.js

[Source](../../../../wiki/sources/paypal/source-paypal-portal-guides-nextjs-checkout.md) · [December evidence](../../../../raw/paypal-new/guides/nextjs-checkout-2026-12-26.md) · Lines 14, 18, 20, 24, 30, 34, 48, 49, 55, 57, 58, 60, 95, 96, 97, 98, 127, 181, 185, 193, 197, 201, 202, 211, 213, 215, 216, 217, 221, 230, 234, 250, 257, 277, 284, 287, 290, 292, 293, 294, 305, 307, 310, 312, 360, 404, 416, 424, 428, 436

**PASS**  Which December 26, 2026 PayPal portal route covers Build a checkout with Next.js and what is its scope?

https://developer.paypal.com/guides/nextjs-checkout via [[paypal-checkout]] → [[source-paypal-portal-guides-nextjs-checkout]]. The December 26, 2026 guide builds a single-item, one-time PayPal Checkout in Next.js 16 App Router using the JavaScript SDK v6 React wrapper, Next.js Server Actions and @paypal/paypal-server-sdk. It specifies Node.js 18+, a PayPal Developer account and Sandbox app credentials. Multi-item carts are outside its scope.

**PASS**  How does this example initiate and complete checkout and which parts are specific to this integration?

The buyer clicks PayPalOneTimePaymentButton inside PayPalProvider. The createOrder Server Action creates a USD order with capture intent and returns its ID, which the React callback supplies as orderId. The buyer approves in a popup or redirect. Only then does onApprove invoke the merchant's captureOrder Server Action to finalize payment. The example displays confirmation when that call resolves without inspecting the returned capture status. Cancellation or closing the popup before approval leaves the order created and uncaptured, with no money moved. The server SDK manages OAuth2. Keep the secret server-side and look up or validate prices on the server. The App Router example uses a client checkout component and Server Actions without API routes. Pages Router requires a traditional API route instead. Share one provider across multiple buttons. Test with Sandbox credentials and test payment methods only, then explicitly select production and supply live credentials. The example loads paypal-payments only. The overview and FAQ disagree about whether Pay Later requires an additional component.

The source identifies both the unchecked capture response in the example and the conflicting Pay Later component guidance.

### 11. PayPal developer portal · PayPal Checkout with Node.js and Express

[Source](../../../../wiki/sources/paypal/source-paypal-portal-guides-node-express.md) · [December evidence](../../../../raw/paypal-new/guides/node-express-2026-12-26.md) · Lines 16, 20, 22, 30, 34, 48, 49, 55, 57, 58, 60, 178, 179, 180, 181, 182, 205, 206, 245, 257, 296, 298, 321, 327, 333, 334, 335, 340, 346, 349, 351, 368, 382, 389, 392, 396, 398, 403, 417, 420, 428, 434, 435, 442, 444, 458, 464, 465, 466, 467, 492, 512, 516, 524

**PASS**  Which December 26, 2026 PayPal portal route covers PayPal Checkout with Node.js and Express and what is its scope?

https://developer.paypal.com/guides/node-express via [[paypal-checkout]] → [[source-paypal-portal-guides-node-express]]. The December 26, 2026 guide builds a one-product, one-time Sandbox checkout with Node.js, Express, TypeScript, plain HTML and JavaScript, the native <paypal-button> web component, JavaScript SDK v6 and @paypal/paypal-server-sdk. It requires a PayPal Developer account, Sandbox app credentials and a basic Node.js/Express application.

**PASS**  How does this example initiate and complete checkout and which parts are specific to this integration?

GET /api/config supplies the public client ID, environment and matching SDK URL. The browser initializes paypal-payments and wires the button before revealing it. A click creates a one-time payment session and calls start with automatic presentation and createOrder(), which must resolve to an object containing orderId. The browser posts an item ID to /api/orders. Express rejects unknown items, looks up the price server-side and creates a capture-intent order through OrdersController. The description says USD, but the executable catalogue specifies GBP. After buyer approval in a popup or redirect, onApprove posts to /api/orders/:orderId/capture and Express captures through the server SDK. Approval alone moves no money. The page reports success only for COMPLETED and otherwise displays the returned status. Cancellation before approval leaves the order uncaptured with no money moved. Keep the secret server-side and exclude .env from version control. Use only Sandbox test methods during testing. Before production, configure live credentials and PAYPAL_ENV=live, handle cancellation and SDK errors, persist order and capture status, improve HTTP errors and refactor the teaching example. The overview and FAQ disagree about whether Pay Later requires an additional component.

The source correctly flags the USD versus GBP discrepancy and conflicting Pay Later guidance, and accurately distinguishes buyer approval from capture and confirmed completion.

## Positions 12–12

[Evidence and questions](queries/q12-12/50416ec2ae77/input.json) · [Reviewer answers](queries/q12-12/50416ec2ae77/answer.json)

### 12. PayPal developer portal · PayPal Checkout with Node.js and Hono

[Source](../../../../wiki/sources/paypal/source-paypal-portal-guides-node-hono.md) · [December evidence](../../../../raw/paypal-new/guides/node-hono-2026-12-26.md) · Lines 16, 20, 22, 30, 34, 48, 49, 55, 57, 58, 178, 179, 180, 181, 182, 205, 244, 246, 247, 248, 292, 294, 317, 323, 329, 330, 331, 336, 342, 345, 347, 363, 365, 371, 383, 386, 390, 392, 397, 414, 422, 428, 429, 435, 444, 448, 452, 454, 455, 456, 482, 502, 506, 510, 514

**PASS**  Which December 26, 2026 PayPal portal route covers PayPal Checkout with Node.js and Hono and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-checkout]] → [[source-paypal-portal-guides-node-hono]] → https://developer.paypal.com/guides/node-hono. It teaches one-time PayPal Checkout in Sandbox using a Node.js/Hono TypeScript server, @paypal/paypal-server-sdk and JavaScript SDK v6 on a plain HTML page. It covers server-side pricing, order creation, buyer approval and capture. It is a teaching demo, not a production-ready integration or a payment-method eligibility reference.

**PASS**  How does this example initiate and complete checkout and which parts are specific to this integration?

A Sandbox app supplies the public Client ID and server-only secret. GET /api/config provides the browser with the Client ID, environment and matching SDK URL. The browser initializes paypal-payments and reveals the wired <paypal-button>. Clicking it creates a createPayPalOneTimePaymentSession and calls start with automatic presentation and createOrder(), which must resolve to {orderId}. The browser posts only the demo item ID to /api/orders. Hono rejects unknown items with HTTP 400, looks up the price server-side and uses OrdersController to create a capture-intent order. The buyer approves through a popup or redirect. Approval alone moves no money. After approval, onApprove posts to /api/orders/:orderId/capture, where the server calls captureOrder. The page reports success only when the capture response status is COMPLETED. Cancellation or popup closure before approval leaves the order created and uncaptured, with no money moved. The Hono endpoints, in-memory catalogue and hardcoded product are example-specific. The overview says USD 9.99 but the executable catalogue specifies GBP 9.99. The overview describes Pay Later as available out of the box, while the FAQ calls it an additional component. Only paypal-payments is initialized, so the example establishes no additional method eligibility. Use Sandbox buyer credentials or test cards only. Production requires matching live credentials and environment, cancellation and error handling, persistent order and capture tracking, and meaningful API errors.

## Positions 13–15

[Evidence and questions](queries/q13-15/6e9733c49f2f/input.json) · [Reviewer answers](queries/q13-15/6e9733c49f2f/answer.json)

### 13. PayPal developer portal · Save cards with the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-save-with-purchase-cards.md) · [December evidence](../../../../raw/paypal-new/sdk/js/save-with-purchase/cards-2026-12-26.md) · Lines 10, 16, 20, 26, 30, 34, 62, 67, 74, 75, 76, 81, 102, 110, 111, 115, 139, 155, 157, 160, 162, 196, 208, 210, 243, 245, 358, 362, 364, 372, 374, 378, 399, 401, 429, 445, 447, 474, 475, 488, 490, 496, 555, 556, 560, 562, 594, 596, 598, 676, 678, 682, 684, 701, 703, 767, 793, 797, 844, 849, 915, 950, 968, 970, 1013, 1014

**PASS**  Which December 26, 2026 PayPal portal route covers Save cards with the JavaScript SDK and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-sdk-js-save-with-purchase-cards]] → https://developer.paypal.com/sdk/js/save-with-purchase/cards. The December 26, 2026 guide covers opt-in credit or debit card saving during a one-time purchase using JavaScript SDK v6 Card Fields and Orders v2. It addresses merchants without SAQ A compliance in the listed markets. Merchants need a PayPal Developer account, an existing card integration, PayPal approval for advanced card processing, REST credentials and sandbox Accept payments and Vault settings enabled. Live processing requires production onboarding and production credentials and endpoints.

**PASS**  How does this SDK save a payment method at purchase and how should the merchant handle approval, capture and token status?

Check advanced_cards eligibility for VAULT_WITH_PAYMENT and create a one-time Card Fields session. Send the payer's save checkbox value to the server. Include payment_source.card.attributes.vault only when the payer opts in. ON_SUCCESS saves after successful authorization or capture and leaves failed transactions unsaved. The authorize/capture instructions also permit ALWAYS according to business policy. For another card, include the existing PayPal-generated payment_source.card.attributes.customer.id. The guide limits 3D Secure to PSD2-mandated countries and supports SCA_ALWAYS or SCA_WHEN_REQUIRED. Pass the created order ID to the SDK. The prose describes onApprove(), while the v6 examples check cardSession.submit() for state succeeded before requesting capture. The server authorizes for AUTHORIZE intent or captures for CAPTURE intent, despite the standalone sandbox HTML calling PayPal directly. Vault details become available only after authorization or capture. For VAULTED, retain vault.id and vault.customer.id. For APPROVED, payment can finish while saving continues without the payer present. Subscribe to VAULT.PAYMENT-TOKEN.CREATED and store resource.id as the vault ID and resource.customer.id as the customer ID. For later checkout, list tokens by customer ID and pass the payer-selected vault ID to Orders v2.

### 14. PayPal developer portal · Save PayPal with the JavaScript SDK

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-save-with-purchase-paypal.md) · [December evidence](../../../../raw/paypal-new/sdk/js/save-with-purchase/paypal-2026-12-26.md) · Lines 10, 14, 18, 19, 20, 26, 27, 35, 41, 42, 43, 47, 55, 56, 57, 58, 59, 60, 110, 112, 128, 129, 131, 134, 137, 139, 141, 144, 149, 150, 152, 177, 211, 259, 276, 285, 287, 288, 289, 357, 365, 366, 403, 428, 429, 450, 451, 456, 460, 461

**PASS**  Which December 26, 2026 PayPal portal route covers Save PayPal with the JavaScript SDK and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-sdk-js-save-with-purchase-paypal]] → https://developer.paypal.com/sdk/js/save-with-purchase/paypal. The December 26, 2026 guide covers JavaScript SDK v6 PayPal Wallet saving during a one-time purchase for later checkout without re-entering credentials or payment details. It requires a Developer Dashboard app with Save payment methods enabled, a client ID and secret, and an HTTPS-capable server. Initialize the browser SDK with clientId and paypal-payments. The server obtains an OAuth access token. The alternate clientToken path is reserved for Fastlane.

**PASS**  How does this SDK save a payment method at purchase and how should the merchant handle approval, capture and token status?

Create a PayPal one-time payment session and call session.start() directly from the button click without awaiting other work first. The server creates an Orders v2 CAPTURE order with payment_source.paypal.attributes.vault containing store_in_vault ON_SUCCESS, usage_type MERCHANT and customer_type CONSUMER. The buyer authenticates and approves in PayPal. The onApprove callback requests server-side capture using the order ID. Handle cancellation and errors separately. Check the capture response for errors before fetching the order, even though the callback example skips that check. Only after successful capture should the server call GET /v2/checkout/orders/:id, extract payment_source.paypal.attributes.vault.id and store it against the customer's account. If the token is missing, verify the complete vault attributes and capture success. This guide establishes neither an authorization-only saving flow nor separate APPROVED and VAULTED status handling or a token-created webhook requirement.

### 15. PayPal developer portal · Save Apple Pay with the JavaScript SDK v5

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-v5-save-with-purchase-apple-pay.md) · [December evidence](../../../../raw/paypal-new/sdk/js/v5/save-with-purchase/apple-pay-2026-12-26.md) · Lines 11, 15, 17, 21, 23, 24, 28, 29, 30, 32, 35, 39, 43, 49, 54, 66, 76, 85, 87, 91, 96, 98, 102, 104, 105, 121, 122, 123, 127, 135, 139, 141, 206, 207, 209, 230, 231, 244, 246, 292, 294, 295, 296, 346, 348, 350, 436, 438, 442, 444, 446, 463, 465, 494, 496, 510, 528, 545, 549, 550, 553, 557, 560, 572, 573, 574, 576, 603, 604, 612, 614, 615

[July comparison](../../../../raw/paypal-new/sdk/js/save-with-purchase/apple-pay-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Save Apple Pay with the JavaScript SDK v5 and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-sdk-js-v5-save-with-purchase-apple-pay]] → https://developer.paypal.com/sdk/js/v5/save-with-purchase/apple-pay. The December 26, 2026 guide explicitly covers JavaScript SDK v5 and Orders v2 for saving Apple Pay with payer consent during checkout for subsequent merchant-initiated recurring payments without the payer present. Merchants need a PayPal-approved business account, an existing Apple Pay integration, sandbox Apple Pay support and REST credentials. Live use requires production onboarding and an Apple Pay business-profile submission. Approval may be instant or subject to review, with Denied, Success or Need more information outcomes.

**PASS**  How does this SDK save a payment method at purchase and how should the merchant handle approval, capture and token status?

Create an Apple Pay payment sheet with recurring payment information. For a consenting first-time payer without Apple Pay already saved for recurring purchases, the server creates an Orders v2 order with apple_pay.stored_credential identifying CUSTOMER and RECURRING and payment_source.apple_pay.attributes.vault.store_in_vault set to ON_SUCCESS. PayPal creates a customer record after the first successful transaction. Retain its ID and include attributes.customer.id when saving another Apple Pay method. Platforms supply the partner BN code in PayPal-Partner-Attribution-Id for tracking and PayPal-Auth-Assertion when the merchant should own the saved method. Pass order.id to the SDK. After payer approval triggers onApprove, the server captures for CAPTURE intent or authorizes for AUTHORIZE intent. Successful authorization or capture triggers saving through Payment Method Tokens v3. For VAULTED, retain vault.id and vault.customer.id. APPROVED means saving is pending without a vault ID and can finish after payment without the payer present. Subscribe to VAULT.PAYMENT-TOKEN.CREATED and retain resource.id and resource.customer.id. The webhook example depicts a card. For subsequent merchant-initiated recurring charges, the example passes apple_pay.vault_id to Create Order with MERCHANT, RECURRING and SUBSEQUENT. Returning-buyer checkout is internally contradictory. The guide cites Apple guidelines prohibiting that use but later instructs merchants to display saved Apple Pay and pass the buyer-selected vault ID to Capture Order, while acknowledging that the SDK lacks direct display support. The guide therefore does not establish reliable permission for buyer-selected reuse.

## Positions 16–16

[Evidence and questions](queries/q16-16/4132a2a21b86/input.json) · [Reviewer answers](queries/q16-16/4132a2a21b86/answer.json)

### 16. PayPal developer portal · Save Venmo with JavaScript SDK v5 at purchase

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-js-v5-save-with-purchase-venmo.md) · [December evidence](../../../../raw/paypal-new/sdk/js/v5/save-with-purchase/venmo-2026-12-26.md) · Lines 1, 2, 10, 14, 18, 22, 24, 28, 31, 32, 34, 42, 43, 44, 56, 57, 64, 65, 72, 74, 77, 80, 97, 108, 113, 123, 152, 154, 161, 171, 180, 182, 186, 188, 192, 194, 195, 196, 210, 219, 220, 221, 223, 227, 230, 246, 250, 264, 265, 266, 267, 277, 279, 284, 300, 302, 306, 308, 309, 311, 333, 335, 337, 344, 372, 374, 376, 378, 402, 404, 458, 460, 477, 479, 481, 551, 555, 561, 562, 563, 564, 565, 566, 567, 571, 572

[July comparison](../../../../raw/paypal-new/sdk/js/save-with-purchase/venmo-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Save Venmo with JavaScript SDK v5 at purchase and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-vault]] → [[source-paypal-portal-sdk-js-v5-save-with-purchase-venmo]] → https://developer.paypal.com/sdk/js/v5/save-with-purchase/venmo. It covers JavaScript SDK v5 saving a payer’s Venmo account during a US-only purchase for faster return checkout or pay-after-use transactions. The merchant needs a PayPal Developer account, must submit its business profile for PayPal eligibility review and enable both Save payment methods and PayPal and Venmo on the live REST app. Review outcomes are Success, Need more information or Denied. Test live because the guide describes sandbox support inconsistently as limited and unavailable.

**PASS**  How does this SDK save a payment method at purchase and how should the merchant handle approval, capture and token status?

The server requests a short-lived OAuth id_token and passes it to the SDK through data-user-id-token with enable-funding=venmo. Store the PayPal-generated customer ID and supply it as target_customer_id for returning payers, never the merchant’s internal identifier. Create an Orders v2 order with payment_source.venmo.attributes.vault.store_in_vault set to ON_SUCCESS and usage_type set to MERCHANT. Collect required risk data using FraudNet and Magnes for all customer-initiated PayPal and Venmo token payments or declines are likely. Venmo vaulting is incompatible with onShippingAddressChange, onShippingChange and onShippingOptionsChange. Check the order status and return the order ID for required payer approval. The payer consents in Venmo, using a QR code on desktop or when the app is absent. Handle cancellation and errors. After approval, onApprove triggers server-side capture for CAPTURE intent or authorization for AUTHORIZE intent. The client sample also calls actions.order.capture() before requesting server capture, which conflicts with the stated server flow and should not be treated as a requirement to capture twice. Confirm payment only when the capture status is COMPLETED. HTTP success alone is insufficient. Orders v2 works with Payment Method Tokens v3 to save the account. VAULTED includes the vault ID and customer ID under singular attribute in the example. Despite the general statement that successful authorization or capture creates a vault ID, plural attributes.vault.status may be APPROVED without an ID. Saving then continues asynchronously without the payer present. Subscribe to VAULT.PAYMENT-TOKEN.CREATED to obtain resource.id as the vault ID and resource.customer.id as the PayPal-generated customer ID. Verify the live transaction and returning-payer button. Subsequent or recurring orders can omit the vault attributes.

## Positions 17–17

[Evidence and questions](queries/q17-17/e429e77c195d/input.json) · [Reviewer answers](queries/q17-17/e429e77c195d/answer.json)

### 17. PayPal developer portal · Upgrade from JavaScript SDK v4 to latest version

[Source](../../../../wiki/sources/paypal/source-paypal-portal-v4-v6.md) · [December evidence](../../../../raw/paypal-new/v4-v6-2026-12-26.md) · Lines 6, 7, 8, 9, 12, 16, 18, 22, 23, 24, 26, 28, 32, 34, 59, 71, 74, 84, 85, 93, 103, 126, 129, 133, 140, 146, 149, 151, 156, 162, 170, 178, 182, 183, 184, 194, 197, 199, 205, 211, 212, 213, 270, 285, 306, 307, 317, 318, 319, 320, 349, 369, 371, 398, 404, 445, 449, 467, 468, 480, 481, 482, 494, 495

**PASS**  Which December 26, 2026 PayPal portal route covers Upgrade from JavaScript SDK v4 to latest version and what is its scope?

The December 26, 2026 route https://developer.paypal.com/v4-v6, indexed through [[paypal-web-sdk]] → [[source-paypal-portal-v4-v6]], covers migration from deprecated checkout.js (JavaScript SDK v4) and paypal-checkout to PayPal Web SDK v6 for PayPal, card and related payment methods. It covers browser integration, applicable component migrations, server changes, sandbox testing and production rollout. Check country or territory availability first. The capture lists no eligible countries.

**PASS**  Which browser integration and server responsibilities change in this SDK upgrade?

Replace the global paypal.Buttons() integration with the npm v6 loader, createInstance() and explicitly declared components. Changing the script URL alone breaks the integration. After instance creation, call findEligibleMethods({ currencyCode }) and render only eligible methods. Rendering an ineligible method throws an error. This requirement also applies to card fields despite its omission from the example. Replace the button flow with a payment session using session.start(). The order callback must return { orderId }, since a plain string causes a runtime error. The merchant server sets order intent, creates orders and captures payment after buyer approval through onApprove, or performs server-side authorization for authorization flows. Verify COMPLETED separately in the capture response. Payments v1 payment: and onAuthorize: users must migrate their server to Orders v2 before continuing. Where applicable, replace HostedFields with individually rendered card-fields and argument-free submit(), remap funding components, and migrate React to PayPalProvider and PayPalOneTimePaymentButton. Split shipping changes into independent address and option callbacks that patch the order through the server and surface failures through onError. The v4 actions helpers are unavailable. Test in sandbox before switching to production credentials, environment and Orders v2 endpoints.

## Positions 18–18

[Evidence and questions](queries/q18-18/5a41493f6783/input.json) · [Reviewer answers](queries/q18-18/5a41493f6783/answer.json)

### 18. PayPal developer portal · Integrate Card Fields

[Source](../../../../wiki/sources/paypal/source-paypal-portal-v5-expanded-integrate.md) · [December evidence](../../../../raw/paypal-new/v5/expanded/integrate-2026-12-26.md) · Lines 14, 18, 20, 22, 24, 26, 30, 51, 52, 56, 99, 103, 109, 111, 137, 151, 155, 160, 165, 170, 176, 186, 205, 206, 222, 224, 233, 242, 253, 283, 285, 286, 288, 304, 306, 310, 318, 322, 327, 328, 329, 330, 334, 336, 365, 422, 425, 436, 445, 460, 495, 597, 606, 608, 613, 634, 642, 644, 645, 647, 656, 658, 665, 666, 670, 674, 678, 680, 684, 686, 688, 752, 1703, 1714, 1715, 1719, 1720, 1726, 1727, 1728, 1729

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Card Fields and what is its scope?

[[paypal-index]] → [[paypal-expanded-checkout]] → [[source-paypal-portal-v5-expanded-integrate]] → https://developer.paypal.com/v5/expanded/integrate. The December 26, 2026 Integrate Card Fields guide covers troubleshooting existing JavaScript SDK v5 Expanded Checkout CardFields integrations in HTML and React for branded, on-site credit and debit card acceptance. New integrations should use v6. HostedFields has separate integration and 3D Secure instructions.

**PASS**  How are Card Fields set up and how do eligibility, submission and server processing fit together?

Obtain a client ID and secret. Load the SDK with the client ID and buttons,card-fields components through an HTML script or React PayPalScriptProvider. This guide marks buyer-country and currency as sandbox-only. PayPal hosts the card fields and checks payment eligibility. Ineligible payments do not display them. HTML checks cardField.isEligible() before rendering name, number, expiry and CVV fields and wiring cardField.submit(). React uses PayPalCardFieldsProvider with the default form or individual fields. Name is optional, while number, expiry and CVV are required. The React example checks form validity before calling cardFieldsForm.submit({ billingAddress }). Submitted values go to the PayPal iframe communicating with Orders v2. Buttons and CardFields share createOrder and onApprove callbacks. The merchant server uses client credentials for automatic OAuth token retrieval and defaults to sandbox. It calculates purchase units from the cart, creates a CAPTURE-intent order through POST /v2/checkout/orders and returns the order ID. After payer confirmation, onApprove requests server-side POST /v2/checkout/orders/{orderID}/capture to move funds from payer to merchant. Submission or approval alone does not establish successful capture. Handle successful capture, recoverable INSTRUMENT_DECLINED and other failures separately. Both examples mention actions.restart() in comments but throw on returned error details without implementing restart. For 3D Secure, the guide limits support to PSD2-mandated countries and specifies SCA_ALWAYS for every transaction or SCA_WHEN_REQUIRED for regionally mandated authentication in the Create order payload. Supply additional payment indicators where SCA requires them. Before going live, test both payment methods in sandbox and verify receipt in the merchant account activity, accounting for applicable fees.

## Positions 19–21

[Evidence and questions](queries/q19-21/401e5c853419/input.json) · [Reviewer answers](queries/q19-21/401e5c853419/answer.json)

### 19. PayPal developer portal · Android SDK · Accept a card payment

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-add-payment-methods-card.md) · [December evidence](../../../../raw/paypal-new/sdk/android/add-payment-methods/card-2026-12-26.md) · Lines 6, 7, 8, 11, 14, 18, 20, 22, 24, 26, 27, 28, 62, 63, 66, 69, 73, 108, 111, 112, 118, 119, 120, 121, 136, 139, 140, 141, 142, 143, 144, 151, 155, 160, 164, 173, 177, 181, 184, 186, 189, 201, 206, 211, 212, 214, 222, 223, 229, 230, 231, 232, 233

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Accept a card payment and what is its scope?

The December 26, 2026 route is [[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-add-payment-methods-card]] → https://developer.paypal.com/sdk/android/add-payment-methods/card. It covers Android Mobile SDK v3 Advanced Credit and Debit Card (ACDC) checkout, optional 3D Secure authentication, and saving cards with or without a purchase.

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Add `com.paypal.android:card-payments`, initialize `CardClient` with `CoreConfig`, and register the manifest return scheme. The merchant app supplies and validates the card-entry UI, including Luhn checks, brand detection and formatting. Use `CardRequest` without `createPayPalSession()`. The merchant server creates an Orders v2 order and returns only its ID. Direct `approveOrder()` success permits server-side capture. For `AuthorizationRequired`, explicitly call `presentAuthChallenge()` and resolve the return through `finishApproveOrder(intent)` in `onNewIntent`. Launch success alone does not authorize capture. Capture only after successful approval. Cancellation leaves the buyer uncharged, failures require error handling, and unrelated or unmatched returns are ignored. Persist and restore client state if needed across process death. Android opens the returned `payer-action` URL without the PayPal-page validation described for iOS. The test table describes `SCA_ALWAYS` as attempting a challenge on each approval, despite the stronger wording in the code comment. Saving with purchase requires `payment_source.card.attributes.vault` at order creation and server-side token retrieval after capture. Saving without purchase uses a setup token, `CardVaultRequest`, `vault()` and, after a challenge, `finishVault(intent)`. The success example passes the setup token ID to `savePaymentToken()`. Production requires LIVE configuration, live client and merchant IDs, verified return and result handling, and PayPal account-team enablement for ACDC.

### 20. PayPal developer portal · Android SDK · Add and customize PayPal, Pay Later, and PayPal Credit buttons

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-add-payment-methods-payment-buttons.md) · [December evidence](../../../../raw/paypal-new/sdk/android/add-payment-methods/payment-buttons-2026-12-26.md) · Lines 6, 7, 8, 11, 14, 18, 20, 24, 27, 33, 37, 41, 42, 43, 44, 45, 55, 56, 57, 58, 62, 65, 68, 72, 76

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Add and customize PayPal, Pay Later, and PayPal Credit buttons and what is its scope?

The December 26, 2026 route is [[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-add-payment-methods-payment-buttons]] → https://developer.paypal.com/sdk/android/add-payment-methods/payment-buttons. It covers adding, branding, customizing and handling taps on Android Mobile SDK v3 PayPal, Pay Later and PayPal Credit buttons. The full checkout lifecycle belongs to a separate guide.

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Complete installation and setup, then use the `payment-buttons` module and its `PayPalButton`, `PayLaterButton` or `PayPalCreditButton` components. A button renders without an order or session. The guide demonstrates XML and programmatic creation of `PayPalButton`. Its configurable properties include color, label, shape and size, with defaults of GOLD, PAYPAL, ROUNDED or the Material theme shape, and MEDIUM. `customCornerRadius` is code-only and mutually exclusive with `shape`. Use built-in branding options. GOLD is recommended, BLUE is preferred as an alternative, and WHITE has an outline. Pay Later shares `PayPalButtonColor` and exposes `paylater_color`, while PayPal Credit uses its own `PayPalCreditButtonColor` enum. Attach a click listener to initiate session preparation, order creation and `start()`. PayPal and PayPal Credit supply screen-reader descriptions automatically. Developers must provide `android:contentDescription` for Pay Later. The module supplies English strings only, and the layout must provide adequate touch targets and contrast. Rendering a button does not establish buyer eligibility or payment approval.

### 21. PayPal developer portal · Android SDK · Accept a PayPal payment

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-add-payment-methods-paypal-checkout.md) · [December evidence](../../../../raw/paypal-new/sdk/android/add-payment-methods/paypal-checkout-2026-12-26.md) · Lines 6, 7, 8, 11, 14, 18, 20, 24, 26, 28, 30, 63, 69, 75, 79, 84, 107, 111, 126, 133, 138, 149, 159, 166, 175, 177, 181, 185, 192, 219, 221, 233, 239, 243, 254, 256, 270, 277, 288, 290, 291, 292, 296, 298, 300, 311, 312, 323, 331, 332, 333, 334, 335, 343, 344, 345, 346, 347, 351, 355, 357, 358, 359, 360, 371, 372, 373, 377, 378, 379, 380, 381, 382, 383

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Accept a PayPal payment and what is its scope?

The December 26, 2026 route is [[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-add-payment-methods-paypal-checkout]] → https://developer.paypal.com/sdk/android/add-payment-methods/paypal-checkout. It covers Android Mobile SDK v3 PayPal Checkout, buyer approval through App Switch or a Chrome Custom Tab, server-side order capture, saving PayPal accounts with or without purchase, and Pay Later and PayPal Credit funding selection.

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Install `paypal-payments` and `payment-buttons`, then initialize `PayPalClient` with `CoreConfig`. On tap, disable the button and call `createPayPalSession()` with `ORDER_ID` before or alongside server-side order creation. Collect device data before creating the order and send the client metadata ID in the Orders v2 request header. The server returns only the order ID. Call `start()` after initiating the session and obtaining that ID. Calling `start()` or `vault()` before session creation produces `SESSION_NOT_STARTED`. Their callbacks report challenge launch only. Forward the return intent through `onNewIntent` to `finishStart()` or `finishVault()`. For checkout, capture server-side only on approval with a present order ID. Cancellation incurs no charge, failures require error handling, and unrelated or unmatched returns are ignored. Saving with purchase requires PayPal vault attributes and API return and cancel URLs, which may be placeholders because the SDK handles the actual return. Despite line 239's approval wording, the explicit capture instructions require server-side capture, followed by vaulted-token retrieval. Saving without purchase uses a `VAULT_ID` session, `SETUP_NOW` for the setup button, a server-created setup token, `vault()` and `finishVault()`. This guide directs storage of the returned `approvalSessionId` and does not document a payment-token exchange. Pay Later and PayPal Credit support one-time checkout and saving with purchase only. The server sets `payment_source.paypal.experience_context.payment_method_selected` when creating the order. The app maps `PAY_LATER` to `PAYPAL_PAY_LATER` and tracks the other corresponding funding values without passing the enum to `PayPalClient`. Buyer identity is optional for session creation, but App Switch requires an eligible integration, US merchant and buyer, a physical device with PayPal installed, a supplied email matching the signed-in account, extended login and fingerprint enabled. Use the sandbox app for sandbox testing. Otherwise checkout falls back to a Chrome Custom Tab. Production requires LIVE credentials, a verified release-build App Link and hosted `assetlinks.json`, a tested `fallbackSchemeUrl`, complete result handling, device metadata and PayPal account-team enablement for App Switch.

## Positions 22–24

[Evidence and questions](queries/q22-24/3c49d9d17dee/input.json) · [Reviewer answers](queries/q22-24/3c49d9d17dee/answer.json)

### 22. PayPal developer portal · Android SDK · Install and set up

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-install-and-setup.md) · [December evidence](../../../../raw/paypal-new/sdk/android/install-and-setup-2026-12-26.md) · Lines 7, 11, 18, 24, 25, 26, 27, 31, 33, 37, 40, 41, 42, 48, 55, 56, 57, 61, 65, 78, 80, 91, 97, 105, 106, 107, 109

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Install and set up and what is its scope?

[[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-install-and-setup]] → https://developer.paypal.com/sdk/android/install-and-setup. The December 26, 2026 guide covers one-time PayPal Mobile SDK v3 installation, shared CoreConfig initialization and return-link registration for Android PayPal Checkout and Card (ACDC). It specifies no exact v3 release.

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Requires a PayPal developer account, client ID, merchant ID, Android Studio targeting SDK 23+ and a server capable of creating and capturing Orders v2 orders. For vault flows, this guide requires server-side setup and payment token creation through Payment Method Tokens v3. Add fraud-protection and only the needed feature modules, which include CorePayments transitively. Reuse one CoreConfig across PayPalClient and CardClient with the required encrypted merchant account ID, which has no default. Initialization makes no network calls. Use LIVE for production and bnCode only for partners. For PayPal App Switch, at least one of returnAppUrl or fallbackSchemeUrl must be nonblank. Registering both is recommended, with a separate fallback intent filter. Return and cancel links can share a filter when their domain and path prefix match. Configure App Links before verified HTTPS testing and check autoVerify, assetlinks.json with the app fingerprint and the buyer's Open supported links setting. Failed verification allows browser completion. Cards do not require App Links.

### 23. PayPal developer portal · Android SDK · Overview

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-overview.md) · [December evidence](../../../../raw/paypal-new/sdk/android/overview-2026-12-26.md) · Lines 14, 18, 20, 30, 31, 32, 33, 34, 38, 39, 40, 41, 47, 48, 49, 50, 51, 52, 54, 56, 60, 61, 62, 63, 72

[July comparison](../../../../raw/paypal-new/sdk/android-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Overview and what is its scope?

[[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-overview]] → https://developer.paypal.com/sdk/android/overview. The December 26, 2026 overview covers PayPal Mobile SDK v3.0.0 for Android, supported PayPal, Pay Later, PayPal Credit and card payments, checkout responsibilities and integration sequencing. It directs existing v2.x integrations to a separate migration guide.

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Obtain client and merchant IDs and enable payment methods through the Developer Dashboard. The app renders payment controls, builds and validates card fields and registers return links. Render the UI without an order. Create the order on the merchant server only when the buyer initiates payment. For PayPal, call createPayPalSession() before start() or vault(), otherwise the SDK reports a session-not-started error. Cards skip the PayPal session. Pass the order ID to start() or approveOrder() as applicable. The SDK handles buyer approval and required 3D Secure challenges. PayPal determines App Switch eligibility server-side, and the device routes the return. Supply return and cancel URLs through SDK configuration with the registered host and path prefix. Handle success, cancellation and failure separately, returning canceled buyers to checkout. Approval alone does not capture funds. On payment success the merchant server captures through Orders v2. For the setup-token path, this overview directs storage of the setup token without detailing its subsequent exchange.

### 24. PayPal developer portal · Android SDK · Troubleshooting

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-troubleshooting.md) · [December evidence](../../../../raw/paypal-new/sdk/android/troubleshooting-2026-12-26.md) · Lines 7, 14, 18, 20, 29, 35, 41, 48, 51, 56, 57, 66, 67, 72, 73, 74, 78, 79, 80, 88, 89, 94, 95, 96, 104, 105, 106

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Troubleshooting and what is its scope?

[[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-troubleshooting]] → https://developer.paypal.com/sdk/android/troubleshooting. The December 26, 2026 guide diagnoses PayPal Mobile SDK v3.0.0 Android integration problems by symptom, likely cause, corrective action and verification, covering builds, initialization, redirects, checkout results and card 3D Secure recovery.

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Check Maven Central, current v3 modules, Java 17, a recent Android Gradle Plugin, compatible Kotlin, conflicting transitive dependencies and release-build keep rules. Call createPayPalSession() on tap before or alongside order creation and before PayPal start() or vault(). Check the required merchantId, distinct from clientId, and the intended SANDBOX or LIVE environment. Configure at least one of returnAppUrl or fallbackSchemeUrl, preferably both. Verify App Links, fingerprint, supported-link settings and matching return and cancel host and path prefix. The start() callback reports launch success or failure only. Use singleTop and forward the return intent to finishStart(intent) in onNewIntent for Success, Canceled, Failure or NoResult. Handle null separately because it means no matching start() or vault() in the current process. Browser fallback is expected for App Switch ineligibility, an absent PayPal app, a buyer outside the US or an identity email mismatch with the signed-in PayPal account. Return canceled buyers to checkout and investigate frequent unexpected cancellations for redirect problems. For card order approval, call presentAuthChallenge() on AuthorizationRequired, then finishApproveOrder(intent) in onNewIntent. Persist cardClient.instanceState before process death and restore it on activity recreation to resume an in-flight challenge.

## Positions 25–26

[Evidence and questions](queries/q25-26/c8cd50f2aae1/input.json) · [Reviewer answers](queries/q25-26/c8cd50f2aae1/answer.json)

### 25. PayPal developer portal · Android SDK · Update Android SDK from v2 to v3

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-update-android.md) · [December evidence](../../../../raw/paypal-new/sdk/android/update-android-2026-12-26.md) · Lines 17, 32, 33, 34, 35, 36, 37, 38, 40, 44, 45, 49, 53, 54, 55, 66, 68, 73, 74, 75, 76, 81, 87, 89, 92, 99, 103, 105, 106, 107, 108, 116, 120, 122, 126, 127, 128

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Update Android SDK from v2 to v3 and what is its scope?

The December 26, 2026 route https://developer.paypal.com/sdk/android/update-android, indexed through [[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-update-android]], covers migrating an existing PayPal Mobile SDK for Android from v2.x to v3.0.0. It focuses on PayPal Checkout client, session, configuration and server-side return URL changes, with a separate qualification for Card (ACDC).

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Upgrade all PayPal modules to v3.0.0, replace paypal-web-payments with paypal-payments and PayPalWebCheckoutClient with PayPalClient. CoreConfig requires the encrypted merchantId distinct from clientId, renames environment to coreEnvironment and permits an optional bnCode. The late-v2.x toolchain remains Java 17, a recent Android Gradle Plugin and compatible Kotlin. Call createPayPalSession() before start() or vault(). For the documented session-based flow, supply return and cancel URLs through ReturnToAppUrlConfig, remove them from the server's Orders v2 create request and retain the manifest App Link and custom-scheme fallback. The start(activity, orderId, callback) callback reports presentation only. On buyer return, call finishStart(intent) in onNewIntent and handle Success, Canceled, Failure or NoResult. Capture separately after success. For Pay Later and PayPal Credit, the old non-session overload and PayPalWebCheckoutRequest are removed. The server selects PAYPAL (default), PAYPAL_PAY_LATER or PAYPAL_CREDIT through payment_source.paypal.experience_context.payment_method_selected at order creation. Card retains its own client and existing result pattern but requires merchantId. Verify sandbox checkout through capture and ensure SESSION_NOT_STARTED does not fire.

### 26. PayPal developer portal · Android SDK · Update Android SDK from v1 to v2

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-android-update-android-v2.md) · [December evidence](../../../../raw/paypal-new/sdk/android/update-android-v2-2026-12-26.md) · Lines 16, 18, 22, 24, 55, 59, 60, 61, 62, 63, 64, 65, 66, 67, 75, 78, 79, 87, 88, 89, 135, 161, 163, 168, 169, 175, 177, 187, 188, 189, 199, 201, 206, 207, 218, 220, 229, 243, 254, 260, 279, 281, 303, 355, 363, 366, 380, 383, 399, 401, 405, 407, 413, 415, 417, 421, 427, 428, 429, 431, 432, 433, 434, 435, 436, 442, 443, 446, 447, 454, 455, 456, 457, 465, 467, 470, 471, 472

**PASS**  Which December 26, 2026 PayPal portal route covers Android SDK · Update Android SDK from v1 to v2 and what is its scope?

The December 26, 2026 route https://developer.paypal.com/sdk/android/update-android-v2, indexed through [[paypal-android-sdk]] → [[source-paypal-portal-sdk-android-update-android-v2]], covers migrating PayPal Mobile SDK for Android from v1 to v2. It addresses CardClient and PayPalWebCheckoutClient checkout and vaulting, explicit 3D Secure and redirect handling, and replacement of discontinued Native Payments.

**PASS**  Which Android component, setup or migration step is covered and what implementation constraints or caveats apply?

Check country or territory availability before upgrading. The capture supplies no market list. No server changes or additional platform enrollment are required. Existing CoreConfig, environment values, request types, deep-link scheme and backend order and capture calls carry forward. Replace Activity with Context in both client constructors, remove listeners and removeObservers(), and adopt sealed results. Card approveOrder(request) and vault(request) require Success, Failure and AuthorizationRequired handling. Explicitly present required 3D Secure challenges. V1 approval launched them automatically, while its vault example checked manually. The guide requires an Activity and callback for web start() and vault(). Presentation success only confirms the Chrome Custom Tab opened. Dispatch redirects from both onResume() and onNewIntent() to card finishApproveOrder()/finishVault() or web finishStart()/finishVault(). Reassigning the intent alone loses completions. Handle success, failure and cancellation, treating NoResult or an unrelated null return as a no-op. After successful approval, the server captures or authorizes the order. Vault success leads to server-side payment token creation. Before upgrading, affected apps must replace PayPalNativeClient with PayPalWebCheckoutClient and remove PayPalNativePayments from build.gradle. The native dependency was discontinued without a replacement, and retaining it alongside v2 artifacts breaks the build. Test success, challenges, cancellation and resume behavior in sandbox, then verify live credentials in staging, the production intent filter, LIVE configuration and SDK error debug_id logging before release.

## Positions 27–29

[Evidence and questions](queries/q27-29/75fe12b5072e/input.json) · [Reviewer answers](queries/q27-29/75fe12b5072e/answer.json)

### 27. PayPal developer portal · iOS SDK · Accept a card payment

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-add-payment-methods-card.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/add-payment-methods/card-2026-12-26.md) · Lines 6, 7, 8, 11, 14, 18, 20, 22, 24, 53, 54, 57, 60, 64, 96, 102, 105, 108, 124, 128, 135, 144, 148, 155, 157, 160, 172, 176, 177, 178, 180, 186, 187, 189, 194, 195, 196, 197

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Accept a card payment and what is its scope?

The December 26, 2026 route https://developer.paypal.com/sdk/ios/add-payment-methods/card covers Advanced Credit and Debit Card (ACDC) payments and optional card saving with PayPal Mobile SDK v3 for iOS. Wiki navigation is [[paypal-ios-sdk]] → [[source-paypal-portal-sdk-ios-add-payment-methods-card]].

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Complete SDK setup, add CardPayments and initialize CardClient from CoreConfig. The merchant builds the card-entry UI and validates card numbers, expiry and CVV, including Luhn checks, brand detection and formatting. Cardholder name and billing address are optional. No createPayPalSession(), return-URL registration or return-intent forwarding is required. The merchant server creates an Orders v2 order and returns only its ID. The app submits a CardRequest through approveOrder(), then the server captures the approved order to complete payment. Both approveOrder() and vault() automatically handle required 3D Secure challenges in ASWebAuthenticationSession before delivering the result. Use .scaWhenRequired or .scaAlways to attempt a challenge on every approval. iOS validates challenge URLs. Cancellation arrives as .failure identified by CardError.isThreeDSecureCanceled(error), returns the buyer to checkout and causes no charge. Handle other failures separately. Saving with purchase requires server-side vault attributes and token retrieval after capture. Saving without purchase uses CardVaultRequest with a setup token ID and returns that setup token ID for storage. This guide does not establish how to turn it into a chargeable payment token. Production requires .live, live client and merchant IDs, tested result handling and PayPal account-team enablement of ACDC.

### 28. PayPal developer portal · iOS SDK · Add and customize PayPal, Pay Later, and PayPal Credit buttons

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-add-payment-methods-payment-buttons.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/add-payment-methods/payment-buttons-2026-12-26.md) · Lines 6, 7, 8, 11, 14, 18, 20, 24, 29, 30, 37, 38, 43, 47, 48, 49, 50, 51, 55, 56, 57, 58, 62, 66, 72, 76

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Add and customize PayPal, Pay Later, and PayPal Credit buttons and what is its scope?

The December 26, 2026 route https://developer.paypal.com/sdk/ios/add-payment-methods/payment-buttons covers adding and customizing PayPal, Pay Later and PayPal Credit branded buttons with PayPal Mobile SDK v3.0.0 for iOS. Wiki navigation is [[paypal-ios-sdk]] → [[source-paypal-portal-sdk-ios-add-payment-methods-payment-buttons]].

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Complete SDK installation and setup, then use the PaymentButtons product containing PayPalButton, PayPalPayLaterButton and PayPalCreditButton. Rendering requires neither an order nor a session. Start checkout on tap through the SwiftUI Representable trailing closure or UIKit addTarget action, preparing the session, creating the order and calling start(). The PayPalButton initializer controls color, label, edges, size and insets. Defaults are gold, wordmark only, soft edges, collapsed size and nil insets. Gold is recommended, blue is the preferred alternative and white includes a contrast border. Use built-in styling for brand compliance and the dedicated financing buttons for Pay Later and PayPal Credit. VoiceOver uses the combined label and wordmark. Developers must ensure adequate contrast and touch-target size. The guide establishes button presentation and tap handling only. Rendering does not establish financing eligibility, and the detailed checkout and result lifecycle belongs to a separate guide.

### 29. PayPal developer portal · iOS SDK · Accept a PayPal payment

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-add-payment-methods-paypal-checkout.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/add-payment-methods/paypal-checkout-2026-12-26.md) · Lines 6, 7, 8, 11, 14, 18, 20, 24, 26, 28, 30, 62, 68, 74, 78, 83, 98, 100, 111, 115, 116, 124, 128, 129, 130, 135, 140, 154, 159, 163, 165, 169, 173, 180, 190, 192, 204, 210, 214, 225, 227, 246, 248, 250, 261, 263, 264, 265, 269, 273, 275, 276, 277, 278, 289, 290, 291, 295, 296, 297, 298, 299, 300, 301

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Accept a PayPal payment and what is its scope?

The December 26, 2026 route https://developer.paypal.com/sdk/ios/add-payment-methods/paypal-checkout covers PayPal Checkout with PayPal Mobile SDK v3 for iOS, including one-time purchases, saving a PayPal account with or without purchase, App Switch, browser fallback, Pay Later and PayPal Credit. Wiki navigation is [[paypal-ios-sdk]] → [[source-paypal-portal-sdk-ios-add-payment-methods-paypal-checkout]].

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Complete SDK setup, add PayPalPayments and PaymentButtons, and initialize PayPalClient from CoreConfig. The button renders without an order or session. Disable it on tap and show loading to prevent duplicate submissions. Call createPayPalSession() before or alongside server-side order creation and always before start() or vault(), otherwise sessionNotStartedError results. Collect device data before creating the order and send the returned JSON string to the server for the PayPal-Client-Metadata-Id header. The server creates the Orders v2 order and returns only its ID to start(). Buyer identity is optional for session creation. App Switch requires a physical device with the appropriate PayPal app, a US merchant and buyer, an eligible integration, a supplied email matching the signed-in account, extended login and Face ID or Touch ID enabled. Otherwise checkout uses ASWebAuthenticationSession. Forward the Universal Link to handleReturnURL() to deliver the checkout result. Allow resumption if the buyer merely backgrounds the app. After approval the merchant server must capture the order to complete payment. Save with purchase uses the same flow with payment_source.paypal.attributes.vault and required experience_context return and cancel URLs, which may be placeholders because the Universal Link handles the actual return. Approval returns only orderID and payerID. Retrieve the vaulted token server-side after capture. Save without purchase requires a .vaultWithoutPurchase session with .setupNow before server-side setup-token creation and vault(). Store tokenID and approvalSessionID on success. The guide describes later charging but does not document the subsequent payment-token creation procedure. Pay Later and PayPal Credit use dedicated buttons and the normal checkout sequence, show financing offers only to eligible buyers, and support one-time checkout and saving with purchase only. Cancellation is a .failure detected with isCheckoutCanceled or isVaultCanceled, returns the buyer to the appropriate screen and causes no charge. Handle other failures separately. Production requires .live, live client and merchant IDs, verified Universal Link and AASA configuration in a release build, registered fallbackSchemeURL, device-data collection, tested result handling and PayPal account-team enablement for App Switch.

Line 210 describes approval as completing the purchase, but lines 169, 263 and 289 explicitly require server capture, including for saving with purchase. The source flags this discrepancy. Line 290 describes future charging without specifying how the returned approval identifiers become usable payment credentials.

## Positions 30–32

[Evidence and questions](queries/q30-32/f93e86501af7/input.json) · [Reviewer answers](queries/q30-32/f93e86501af7/answer.json)

### 30. PayPal developer portal · iOS SDK · Install and set up

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-install-and-setup.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/install-and-setup-2026-12-26.md) · Lines 11, 14, 18, 24, 25, 26, 27, 31, 35, 36, 39, 40, 41, 44, 48, 55, 56, 57, 61, 65, 67, 83, 89, 93

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Install and set up and what is its scope?

https://developer.paypal.com/sdk/ios/install-and-setup covers one-time PayPal Mobile SDK v3 setup for iOS, including feature dependencies, shared CoreConfig initialization and checkout return links.

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Requires a PayPal developer account, client ID, encrypted merchant ID, Xcode 15+, iOS 16+ and Swift 5.9+. The server must create and capture Orders v2 orders. This guide also requires server-side setup and payment tokens through Payment Method Tokens v3 for vault flows. Install CorePayments, FraudProtection and applicable feature products through CocoaPods or Swift Package Manager. Reuse one CoreConfig across clients, switching from .sandbox to .live for production. Initialization makes no network calls. For PayPal Checkout, configure Universal Links before testing, associate the domain and host the AASA file. One domain can cover return and cancel URLs. Register the custom fallback scheme and declare paypal for app detection. Although fallbackSchemeURL is optional, the guide recommends setting it because failed Universal Links otherwise leave buyers unable to return. Card (ACDC) requires neither Associated Domains nor custom-scheme registration.

### 31. PayPal developer portal · iOS SDK · Overview

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-overview.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/overview-2026-12-26.md) · Lines 11, 14, 18, 28, 29, 30, 31, 32, 36, 37, 38, 39, 45, 46, 47, 48, 49, 50, 52, 56, 57, 58, 59, 68

[July comparison](../../../../raw/paypal-new/sdk/ios-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Overview and what is its scope?

https://developer.paypal.com/sdk/ios/overview explains PayPal Mobile SDK v3 checkout and vaulting responsibilities across the iOS app, merchant server, SDK, PayPal and device. It directs existing v2.x integrations to a separate migration guide.

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Obtain client and merchant IDs and enable payment methods through the Developer Dashboard. Render payment UI without an order. Create the order on the server only when the buyer initiates or approves payment, then pass its ID to start() or approveOrder(). For PayPal, call createPayPalSession() before start() or vault() to prevent a session-not-started error. Cards skip that session. The app builds and validates card fields, while the SDK handles required 3D Secure challenges through ASWebAuthenticationSession. PayPal determines app-switch eligibility server-side. Supply return and cancel URLs through SDK configuration with matching associated-domain host and path prefix. The device handles Universal Links. The SDK reports approval, cancellation or failure. Return canceled buyers to checkout. After approval, the server captures the order through Orders v2. For saving, the overview directs storage of the setup token and assigns token creation to the server, without detailing a payment-token exchange.

### 32. PayPal developer portal · iOS SDK · Troubleshooting

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-troubleshooting.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/troubleshooting-2026-12-26.md) · Lines 7, 14, 18, 20, 28, 29, 30, 36, 38, 39, 40, 44, 45, 46, 54, 55, 56, 60, 61, 62, 66, 67, 68, 76, 77, 78, 82, 83, 84

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Troubleshooting and what is its scope?

https://developer.paypal.com/sdk/ios/troubleshooting covers PayPal Mobile SDK v3.0.0 integration problems on iOS, organized by symptom, likely cause, corrective action and verification.

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Resolve dependency failures by adding CorePayments and the applicable feature products. On PayPalClient, call createPayPalSession() in the button action before start() or vault(), before or alongside order creation. Check CoreConfig credentials, the required merchantID distinct from clientID, and the intended environment. For failed returns, verify Associated Domains, AASA hosting, matching return and cancel domains and the registered fallback scheme. If the buyer returns without a callback, forward the URL through handleReturnURL(url) from the scene handler or SwiftUI onOpenURL. Declare paypal in LSApplicationQueriesSchemes. Browser fallback can be expected for ineligible buyers, an absent PayPal app, buyers outside the US or an identity email mismatch. Both PayPal and Card report cancellation as .failure. Check the applicable isCheckoutCanceled, isVaultCanceled or isThreeDSecureCanceled helper before treating it as an error and return canceled buyers to checkout. Card approveOrder() validates a genuine PayPal Helios flow=3ds page, whereas vault() only checks for helios. For persistent challenge URL errors, verify the PayPal environment and order, capture the URL and contact Technical Support.

## Positions 33–34

[Evidence and questions](queries/q33-34/28dcd8a90b10/input.json) · [Reviewer answers](queries/q33-34/28dcd8a90b10/answer.json)

### 33. PayPal developer portal · iOS SDK · Update iOS SDK from v2 to v3

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-update-ios.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/update-ios-2026-12-26.md) · Lines 6, 7, 13, 17, 25, 31, 32, 33, 34, 35, 36, 37, 39, 43, 44, 45, 49, 53, 54, 67, 71, 72, 80, 86, 88, 90, 92, 104, 110, 112, 116, 117, 118

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Update iOS SDK from v2 to v3 and what is its scope?

[[paypal-ios-sdk]] → [[source-paypal-portal-sdk-ios-update-ios]] → https://developer.paypal.com/sdk/ios/update-ios. The December 26, 2026 guide covers migrating PayPal Mobile SDK for iOS from v2 to v3.0.0, principally PayPal Checkout client replacement, session creation, merchant identification and App Switch return handling.

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Upgrade CorePayments and replace PayPalWebCheckoutClient in PayPalWebPayments with PayPalClient in PayPalPayments. CoreConfig requires the merchant account ID from the Developer Dashboard, distinct from the client ID. bnCode is optional. Pass PayPalURLConfig to createPayPalSession() before start(orderID:completion:) or risk sessionNotStarted. The example obtains the order ID from the merchant server and calls for capture after checkout success. Cancellation returns .failure and requires the appropriate checkout or vault cancellation check. App Switch requires Universal Links, Associated Domains, an AASA file and forwarding returns through handleReturnURL(url). Declare paypal under LSApplicationQueriesSchemes and register the recommended optional fallbackSchemeURL under CFBundleURLTypes. The SDK retains sdk.ios.paypal internally for card 3D Secure and the Checkout browser fallback. Do not register or handle it yourself. Card retains its own client and inline 3D Secure approval but inherits the merchantID requirement. Verify the complete sandbox flow through capture. The December guide specifies Xcode 15+, iOS 16+ and Swift 5.9+ as unchanged. Supplemental version history instead records iOS 14+ at 2.0.1 and 3.0.0, iOS 16+ at 3.1.0, and subsequently marks 3.0.0 unsupported.

The source explicitly qualifies the portal's toolchain statement and distinguishes the migration target from later version-support evidence.

### 34. PayPal developer portal · iOS SDK · Update iOS SDK from v1 to v2

[Source](../../../../wiki/sources/paypal/source-paypal-portal-sdk-ios-update-ios-v2.md) · [December evidence](../../../../raw/paypal-new/sdk/ios/update-ios-v2-2026-12-26.md) · Lines 6, 12, 16, 18, 22, 24, 52, 53, 54, 55, 56, 57, 58, 67, 72, 73, 74, 76, 79, 88, 119, 128, 175, 192, 209, 213, 226, 263, 272, 278, 284, 295, 312, 337, 338, 339, 344, 346, 366, 381, 385, 386, 387, 391, 397, 405, 411, 416, 417, 423, 428, 440, 441

**PASS**  Which December 26, 2026 PayPal portal route covers iOS SDK · Update iOS SDK from v1 to v2 and what is its scope?

[[paypal-ios-sdk]] → [[source-paypal-portal-sdk-ios-update-ios-v2]] → https://developer.paypal.com/sdk/ios/update-ios-v2. The December 26, 2026 guide covers migrating PayPal Mobile SDK for iOS from v1 to v2.0.0 GA for card payments, vaulting and PayPal web checkout, including delegate removal, unified errors and cancellation handling.

**PASS**  Which iOS component, setup or migration step is covered and what implementation constraints or caveats apply?

Check country or territory availability before upgrading. The capture lists no eligible countries. Upgrade through CocoaPods or Swift Package Manager. No additional platform enrollment or server changes are required. Existing CoreConfig, request objects and backend order creation and capture logic carry forward. Remove delegate conformances, assignments and methods, then use completion handlers or async/await. CardClient retains approveOrder and vault. PayPalWebCheckoutClient renames approveOrder(request:) to start(request:completion:). SDK success still leaves capture or authorization to the merchant server, and the card vault example leaves payment-token creation to that server. Check CoreSDKError failures for CardError.threeDSecureCanceledError, PayPalError.isCheckoutCanceled or PayPalError.isVaultCanceled before generic error handling. Cancellation helpers accept Error without casting, while direct static error comparisons require CoreSDKError. Only 2.0.0-beta integrations moving to GA must replace every two-optional completion signature with Result<T, CoreSDKError>. Async/await signatures remain unchanged. Use completion handlers on affected Xcode 16 beta 5 and later builds paired with early iOS 18 betas because intermittent crashes were reported. Mac Catalyst apps built with Xcode 16 on macOS 14 or earlier should upgrade to Xcode 16.2 beta or later. Xcode 16.2+ with stable iOS 18 is listed as fixed. Test success, cancellation and network failures in sandbox, then verify the full checklist with live credentials in pre-production, set Environment.LIVE and log SDK failure details before release.

The source correctly qualifies the capture wording at line 119 using the implementation examples and server-capture test. It also preserves the country-availability evidence gap and beta-only signature change.

## Positions 35–36

[Evidence and questions](queries/q35-36/51666d85de19/input.json) · [Reviewer answers](queries/q35-36/51666d85de19/answer.json)

### 35. PayPal developer portal · Enable Pay Later Messaging on Magento PayPal Express Checkout · United Kingdom

[Source](../../../../wiki/sources/paypal/source-paypal-portal-v5-pay-later-magento-2-paypal-gb.md) · [December evidence](../../../../raw/paypal-new/v5/pay-later/magento-2/paypal-gb-2026-12-26.md) · Lines 1, 2, 9, 13, 15, 17, 22, 23, 24, 25, 27, 47, 48, 49, 50, 54, 55, 56, 57, 58, 59

[July comparison](../../../../raw/paypal-new/v5/platforms/pay-later/magento-2/paypal-gb-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Enable Pay Later Messaging on Magento PayPal Express Checkout · United Kingdom and what is its scope?

The December 26, 2026 UK guide is https://developer.paypal.com/v5/pay-later/magento-2/paypal-gb, reached through [[paypal-pay-later]] → [[source-paypal-portal-v5-pay-later-magento-2-paypal-gb]]. It covers Pay Later Messaging on Magento 2.4.3 or higher with PayPal Express Checkout. UK buyers can use Pay in 3 for £20–£3,000 in three interest-free payments or Pay in 30 Days for £1–£900, payable in full within 30 days without interest or fees. Merchants receive payment up front.

**PASS**  Which market and Magento integration are covered and how is messaging enabled or checked?

Promotion requires a UK-based PayPal merchant with a UK-legal business entity, a UK-facing website, GBP transactions and a one-time payment integration. Vaulted payments and billing agreements are excluded. Messaging is enabled for new merchants. Existing merchants open Magento admin → Stores → Configuration → Sales → Payment Methods → PayPal Express Checkout → Configure. Select Connect with PayPal or Sandbox Credentials for testing, authorize credential sharing, sign back into Magento and set Enable PayPal Pay Later Experience to Yes. Use Advertise PayPal Pay Later to customize placement. Only the US Pay Later button is available. Authorize delays capture, Sale captures immediately and Order is also listed. Merchants must avoid creating additional promotional material. Unauthorized promotions, including those arising from JS SDK use outside the User Agreement, may carry criminal sanctions under section 21 of the Financial Services and Markets Act 2000.

### 36. PayPal developer portal · Enable Pay Later Messaging on Magento PayPal Express Checkout · France

[Source](../../../../wiki/sources/paypal/source-paypal-portal-v5-pay-later-magento-2-paypal-fr.md) · [December evidence](../../../../raw/paypal-new/v5/pay-later/magento-2/paypal/fr-2026-12-26.md) · Lines 1, 2, 9, 13, 15, 17, 22, 23, 25, 29, 31, 35, 45, 46, 47, 48, 52, 53, 54, 55, 57, 58, 59

[July comparison](../../../../raw/paypal-new/v5/platforms/pay-later/magento-2/paypal/fr-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Enable Pay Later Messaging on Magento PayPal Express Checkout · France and what is its scope?

The December 26, 2026 France guide is https://developer.paypal.com/v5/pay-later/magento-2/paypal/fr, reached through [[paypal-pay-later]] → [[source-paypal-portal-v5-pay-later-magento-2-paypal-fr]]. It covers Pay Later Messaging on Magento 2.4.3 or higher with PayPal Express Checkout for eligible French buyers using Pay in 4X or Pay in 6, 12 or 24X. Merchants receive payment up front.

**PASS**  Which market and Magento integration are covered and how is messaging enabled or checked?

Merchants must satisfy all French eligibility criteria referenced by the guide. The December Magento page does not enumerate those criteria or specify purchase ranges. Messaging is enabled for new merchants. Existing merchants open Magento admin → Stores → Configuration → Sales → Payment Methods → PayPal Express Checkout → Configure. Select Connect with PayPal or Sandbox Credentials for testing, authorize credential sharing, sign back into Magento and set Enable PayPal Pay Later Experience to Yes. Use Advertise PayPal Pay Later to customize messaging placement. Authorize delays capture, Sale captures immediately and Order is also listed. The guide provides web and mobile messaging examples and describes activating messaging and buttons, but does not independently confirm availability of a dedicated French Pay Later button.

## Positions 37–39

[Evidence and questions](queries/q37-39/8cc55b81a073/input.json) · [Reviewer answers](queries/q37-39/8cc55b81a073/answer.json)

### 37. PayPal developer portal · Cross-sells

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-cross-sells.md) · [December evidence](../../../../raw/paypal-new/payment-links-buttons/cross-sells-2026-12-26.md) · Lines 15, 19, 23, 24, 25, 26, 30, 31, 32, 33, 39, 40, 41, 42, 46, 94, 211, 223, 254, 256, 312, 314, 318, 359, 363, 404, 408, 410, 411, 415, 416, 417, 418, 419, 420, 421, 422, 423, 424

**PASS**  Which December 26, 2026 PayPal portal route covers Cross-sells and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-cross-sells]], at https://developer.paypal.com/payment-links-buttons/cross-sells. It covers the Payment Links and Buttons v1 REST API for attaching up to five related payment links to a primary link and displaying related products without another API call.

**PASS**  What does the guide let a merchant configure or monitor, and what restrictions or event conditions apply?

Merchants need a PayPal Business account, Payment Links and Buttons enabled in Apps and Credentials, and an OAuth 2.0 access token for each call. POST and PUT accept an ordered cross_sells array of up to five distinct IDs, excluding the primary link itself. Both primary and referenced resources must use LINK mode. References must already exist, be ACTIVE, belong to the same seller, use the same currency and respect partner access boundaries. POST and GET expand references into objects with resource IDs and links, including the buyer-facing payment_link URL. Empty arrays are omitted from responses. Detail GET re-resolves references and silently skips subsequently deleted links. List GET resolves references in a batch per page. PUT replaces the entire resource, so resend all fields and cross-sells to retain. Omitting cross_sells or sending an empty array clears the set. Successful PUT returns 204. Validation failures return 422, with only the first request-level error or potentially multiple indexed reference errors.

### 38. PayPal developer portal · Stacked buttons

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-stacked-buttons.md) · [December evidence](../../../../raw/paypal-new/payment-links-buttons/stacked-buttons-2026-12-26.md) · Lines 15, 19, 23, 24, 25, 31, 32, 33, 34, 35, 39, 46, 53, 70, 110, 113, 114, 115, 118, 119, 120, 124, 126, 134, 146, 172, 174, 204, 210, 211, 212

**PASS**  Which December 26, 2026 PayPal portal route covers Stacked buttons and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-stacked-buttons]], at https://developer.paypal.com/payment-links-buttons/stacked-buttons. It covers the Payment Links and Buttons v1 REST API for creating a PayPal-hosted BUTTON resource displayed vertically with other funding buttons, customizing its label and retrieving HTML and React embed code.

**PASS**  What does the guide let a merchant configure or monitor, and what restrictions or event conditions apply?

Merchants need a PayPal Business account, Payment Links and Buttons enabled in Apps and Credentials, and an OAuth 2.0 access token for each call. POST /v1/checkout/payment-resources uses BUTTON mode. If customization is supplied, customization.stacked.paypal_button.label is required and must be lowercase paypal, checkout, buynow or pay. Customization in LINK mode returns 422 INVALID_PARAMETER_VALUE. A missing, blank or misspelled label field returns 422 MISSING_REQUIRED_FIELD. Unsupported or uppercase labels return 400 INVALID_PARAMETER_VALUE. Successful creation returns 201 with code_snippets.stacked for HTML and React. Place head in the page head and button_placement at the desired display location. The API resolves the client ID, currency and funding parameters. GET regenerates snippets using the current configuration and resolved client ID, although the abbreviated example omits them. PUT fully replaces the resource and omitting customization clears the label. Confirm a bodyless 204 response with GET by button ID. The separate December API guide says only payment links are supported and no button code is returned. This conflicts with the named guide, whose sandbox examples establish neither production availability nor a specific JavaScript SDK version.

### 39. PayPal developer portal · Webhooks

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payment-links-buttons-webhooks.md) · [December evidence](../../../../raw/paypal-new/payment-links-buttons/webhooks-2026-12-26.md) · Lines 15, 19, 25, 26, 27, 28, 29, 35, 39, 40, 41, 45, 109, 149, 189, 208, 218, 228, 239, 240, 243, 275, 283, 293, 320, 337, 339, 345, 366, 370

**PASS**  Which December 26, 2026 PayPal portal route covers Webhooks and what is its scope?

The December 26, 2026 route is [[paypal-index]] → [[paypal-payment-links]] → [[source-paypal-portal-payment-links-buttons-webhooks]], at https://developer.paypal.com/payment-links-buttons/webhooks. It covers Payment Links and Buttons v1 API resource lifecycle and buyer transaction notifications for sellers and partners. The named guide includes both links and buttons, although the separate December API guide describes links-only creation and no returned button code.

**PASS**  What does the guide let a merchant configure or monitor, and what restrictions or event conditions apply?

Sellers and partners can subscribe through the PayPal Developer Dashboard or Webhooks Management API. Under CHECKOUT.PAYMENT-RESOURCE, CREATED, UPDATED and DELETED fire after successful POST, PUT and DELETE operations respectively. Their resource payload reflects the resulting state, ACTIVE for creation and updates or DELETED for deletion. PAYMENT-COMPLETED fires when a buyer completes payment, and PAYMENT-ON-HOLD fires when a payment is held. Dashboard-created resources and resources created before the webhook release are excluded. Refunds, reversals and disputes require separate standard webhook subscriptions. Match transactions to a link or button with payment_resource_id and look up the payment using transaction_id. Held transactions have PENDING status and a hold_reason, with paypal_fee and net_amount omitted because payment remains incomplete. Use Show captured payment details with transaction_id as the capture ID to confirm the hold reason. After release, PayPal sends no subsequent PAYMENT-COMPLETED event for that transaction, so poll that endpoint to confirm completion.

## Positions 40–42

[Evidence and questions](queries/q40-42/bf23e71663c7/input.json) · [Reviewer answers](queries/q40-42/bf23e71663c7/answer.json)

### 40. PayPal developer portal · Choose between subscription solutions

[Source](../../../../wiki/sources/paypal/source-paypal-portal-subscriptions-choose-solution.md) · [December evidence](../../../../raw/paypal-new/subscriptions/choose-solution-2026-12-26.md) · Lines 16, 20, 22, 26, 30, 34, 40, 42, 44, 50, 51, 52, 53, 54, 55

**PASS**  Which December 26, 2026 PayPal portal route covers Choose between subscription solutions and what is its scope?

The December 26, 2026 route [[paypal-subscriptions]] → [[source-paypal-portal-subscriptions-choose-solution]] leads to https://developer.paypal.com/subscriptions/choose-solution. It compares manual PayPal Business dashboard subscriptions with programmatic Subscriptions REST API management and links to the v6 integration guide.

**PASS**  Which subscription setup path or lifecycle operation does this support and what prerequisites or limits apply?

The dashboard supports no-code plan creation, a PayPal-managed checkout button, status tracking, cancellation and pausing billing. Automation is limited to dashboard workflows. The API requires backend development, REST integration and OAuth 2.0 authentication. It supports automated product, plan and subscription creation, billing and reconciliation, lifecycle management through API calls and webhooks, and a JavaScript SDK button in the merchant’s checkout. All subscriptions, including API-created ones, remain accessible in the dashboard. Low-to-moderate volume for the dashboard and higher volume for the API are recommendations, with no numerical eligibility limits specified.

### 41. PayPal developer portal · Add subscriptions to your website

[Source](../../../../wiki/sources/paypal/source-paypal-portal-subscriptions-dashboard-add-subscriptions.md) · [December evidence](../../../../raw/paypal-new/subscriptions/dashboard/add-subscriptions-2026-12-26.md) · Lines 14, 20, 24, 25, 26, 27, 31, 33, 34, 35, 36, 37, 38, 44, 48, 52, 56

**PASS**  Which December 26, 2026 PayPal portal route covers Add subscriptions to your website and what is its scope?

The December 26, 2026 route [[paypal-subscriptions]] → [[source-paypal-portal-subscriptions-dashboard-add-subscriptions]] leads to https://developer.paypal.com/subscriptions/dashboard/add-subscriptions. It covers embedding a customized dashboard subscription button on a merchant website and testing checkout before launch.

**PASS**  Which subscription setup path or lifecycle operation does this support and what prerequisites or limits apply?

First complete Customize and copy the generated button code. Paste it where checkout should appear, make a test purchase and confirm the transaction in the merchant’s PayPal account. Use an enabled sandbox environment and valid sandbox buyer credentials. The tester reviews the price and billing cycle, selects Agree & Subscribe and verifies the auto-return redirect if configured. The merchant checks that the subscription appears active. Optionally cancel the test subscription to verify the cancel-return URL and cancellation flow. Missing subscriptions warrant checking the copied code and account activation. Redirect failures warrant checking the configured URL. The simulated purchase does not establish production checkout success. Manage plans and subscriber activity under Sales > Subscriptions in the PayPal Business account.

### 42. PayPal developer portal · Customize subscription button using your dashboard

[Source](../../../../wiki/sources/paypal/source-paypal-portal-subscriptions-dashboard-customize-subscription-button.md) · [December evidence](../../../../raw/paypal-new/subscriptions/dashboard/customize-subscription-button-2026-12-26.md) · Lines 14, 20, 22, 23, 24, 28, 30, 31, 32, 33, 34, 35, 36, 40

**PASS**  Which December 26, 2026 PayPal portal route covers Customize subscription button using your dashboard and what is its scope?

The December 26, 2026 route [[paypal-subscriptions]] → [[source-paypal-portal-subscriptions-dashboard-customize-subscription-button]] leads to https://developer.paypal.com/subscriptions/dashboard/customize-subscription-button. It covers turning on an existing subscription plan and configuring its dashboard checkout button before website installation.

**PASS**  Which subscription setup path or lifecycle operation does this support and what prerequisites or limits apply?

Sign in to a PayPal business account, navigate to Sales > Subscriptions > Subscription plans, select the plan and choose Turn Plan On. Choose API credentials to link the website to the PayPal account. Only Default App is available by default, and it can be renamed in account settings. Choose vertical or horizontal layout, rectangle or pill shape, gold, blue, silver, white or black color, and PayPal or Subscribe text. Verify the preview and select Copy Code. Website installation and checkout testing follow separately. Turning on the plan does not itself establish an active buyer subscription.

## Positions 43–45

[Evidence and questions](queries/q43-45/1a705cc7536a/input.json) · [Reviewer answers](queries/q43-45/1a705cc7536a/answer.json)

### 43. PayPal developer portal · Create subscriptions using dashboard

[Source](../../../../wiki/sources/paypal/source-paypal-portal-subscriptions-dashboard-use-dashboard.md) · [December evidence](../../../../raw/paypal-new/subscriptions/dashboard/use-dashboard-2026-12-26.md) · Lines 13, 17, 21, 25, 26, 30, 32, 40, 41, 42, 43, 49, 51, 52, 53, 61, 62, 63, 64, 65, 66, 67, 85, 86, 87, 91, 101

**PASS**  Which December 26, 2026 PayPal portal route covers Create subscriptions using dashboard and what is its scope?

https://developer.paypal.com/subscriptions/dashboard/use-dashboard covers no-code subscription plan creation and management in the PayPal Business dashboard for business owners and account admins. The wiki route is [[paypal-subscriptions]] → [[source-paypal-portal-subscriptions-dashboard-use-dashboard]].

**PASS**  Which subscription setup path or lifecycle operation does this support and what prerequisites or limits apply?

A PayPal Business account is required. Sign in and select Sales > Subscriptions > Create plan. Enter product details, choose fixed, volume, quantity or tiered pricing, and configure currency, setup fee or trial, billing frequency, limited or unlimited cycles, tax and the missed-cycle threshold for pausing subscriptions. Automatic billing of outstanding payments, webhook credentials and return URLs are optional. Save Draft leaves the plan unpublished, Turn Plan On publishes it for subscriber signup, and Cancel discards it. Verify the plan under Subscription plans. Website button customization and installation are separate next steps.

### 44. PayPal developer portal · Integrate Subscriptions · v5

[Source](../../../../wiki/sources/paypal/source-paypal-portal-subscriptions-integrate-v5.md) · [December evidence](../../../../raw/paypal-new/subscriptions/integrate/v5-2026-12-26.md) · Lines 11, 14, 18, 20, 26, 27, 28, 29, 30, 33, 34, 35, 75, 102, 111, 117, 120, 178, 179, 188, 190, 191, 202, 239, 244, 245, 246, 249, 250, 260, 275, 277, 279, 286, 291, 297, 307

[July comparison](../../../../raw/paypal-new/subscriptions/integrate-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate Subscriptions · v5 and what is its scope?

https://developer.paypal.com/subscriptions/integrate/v5 covers the JavaScript SDK v5 recurring subscription integration using the Catalog Products API, Subscriptions API and payment buttons. It is exclusively for maintaining or troubleshooting existing integrations. PayPal recommends v6 for new integrations. The wiki route is [[paypal-subscriptions]] → [[source-paypal-portal-subscriptions-integrate-v5]].

**PASS**  Which subscription setup path or lifecycle operation does this support and what prerequisites or limits apply?

Obtain a sandbox client ID, access token and business and personal account credentials. Create a product through the Catalog Products REST API, then use its ID to create a recurring plan through the Subscriptions REST API. Successful plan creation returns a plan ID and places the seller's plan in On status. Each currency requires a separate plan. Load the v5 SDK with vault=true and intent=subscription, then use actions.subscription.create with the plan ID. The buyer approves through Agree & Subscribe, and onApprove receives data.subscriptionID. Verify the subscription in the buyer's active automatic payments and merchant's Subscriptions tab. USD is the configurable SDK default. The v5 guide excludes onShippingChange, onShippingAddressChange and onShippingOptionsChange. Its example trial, fees and payment-failure threshold are configurable examples, not universal limits.

### 45. PayPal developer portal · Integrate subscriptions with PayPal's JavaScript SDK v6 · v6

[Source](../../../../wiki/sources/paypal/source-paypal-portal-subscriptions-integrate-v6.md) · [December evidence](../../../../raw/paypal-new/subscriptions/integrate/v6-2026-12-26.md) · Lines 15, 19, 25, 26, 27, 28, 29, 30, 36, 39, 41, 42, 43, 49, 71, 129, 130, 133, 137, 146, 158, 162, 165, 175, 200, 205, 213, 250, 316, 326, 342, 352, 359, 381, 424, 426, 429, 430, 438, 439, 440, 441, 443, 449, 450, 451, 452, 472

**PASS**  Which December 26, 2026 PayPal portal route covers Integrate subscriptions with PayPal's JavaScript SDK v6 · v6 and what is its scope?

https://developer.paypal.com/subscriptions/integrate/v6 covers server-hosted recurring PayPal payments using JavaScript SDK v6, including eligibility checking, subscription sessions, server-side subscription creation and status verification before fulfillment. The wiki route is [[paypal-subscriptions]] → [[source-paypal-portal-subscriptions-integrate-v6]].

**PASS**  Which subscription setup path or lifecycle operation does this support and what prerequisites or limits apply?

Requires a Subscriptions-enabled PayPal Business account, client ID and secret, an existing plan_id, an API-capable back end and production HTTPS. Initialize with paypal-subscriptions because paypal-billing-agreements is deprecated. Use a server-provided clientId unless the flow includes Fastlane, which requires clientToken. Keep the subscribe button hidden until findEligibleMethods with paymentFlow set to RECURRING_PAYMENT confirms PayPal eligibility for the session. Create the subscription payment session and reveal the button. Optional shipping address and shipping option callbacks are supported. On click, the merchant server uses an access token and plan ID to create the subscription through the Subscriptions API. Pass the promise resolving to { subscriptionId } directly to session.start() without awaiting it first to avoid popup blocking. Buyer approval triggers onApprove with data.subscriptionId and an optional payerId. Authenticate callers, enforce subscription ownership before lookup and verify ACTIVE server-side before fulfillment. Approval alone is insufficient. Cancellation permits retry, errors require recovery, and an invalid plan ID rejects creation. Use an active sandbox plan for testing and production credentials, endpoints and plan ID when going live.

## Positions 46–48

[Evidence and questions](queries/q46-48/ec1aea79ffcd/input.json) · [Reviewer answers](queries/q46-48/ec1aea79ffcd/answer.json)

### 46. PayPal developer portal · Send payouts with the Payouts API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-payouts.md) · [December evidence](../../../../raw/paypal-new/api/payouts-2026-12-26.md) · Lines 11, 15, 17, 27, 29, 33, 37, 43, 44, 45, 53, 57, 61, 69, 70, 71, 72, 73, 99, 105, 107, 116, 133, 137, 138, 148, 149, 169, 192, 221, 241, 277, 279, 290, 298, 300, 301, 302, 312, 314, 323, 328, 437, 438, 439

[July comparison](../../../../raw/paypal-new/api/payouts/standard-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Send payouts with the Payouts API and what is its scope?

[[paypal-payouts]] → [[source-paypal-portal-api-payouts]] → https://developer.paypal.com/api/payouts. The December 26, 2026 guide covers Payouts REST API v1 batch creation, status tracking, error handling, sandbox testing and production activation for multiple PayPal or Venmo recipients. It recommends the Payouts SDK without specifying an SDK version.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

The merchant completes mandatory sandbox setup, establishes and funds a PayPal Business account, then authenticates and submits POST /v1/payments/payouts with a valid access token, sender_batch_id, amounts and recipient identifiers. PayPal is the default wallet. Venmo is US-only and requires explicit wallet selection. The recipient-type row specifies USER_HANDLE, while the wallet row also permits PHONE and EMAIL. The sample's Venmo note does not select that wallet. Recipients without Venmo accounts receive signup and claim instructions. Cross-currency payouts incur conversion fees and country restrictions. HTTP 201 can mean PENDING. The merchant tracks the returned payout_batch_id through authenticated GET requests or webhooks, acknowledges and verifies notifications, and checks individual payout_item_id outcomes. PENDING and PROCESSING require later checks. DENIED and CANCELED require reviewing the reason before any resubmission. Batch SUCCESS can coexist with UNCLAIMED or FAILED items. PayPal notifies recipients, recipients claim funds, and PayPal returns unclaimed funds to the sender after 30 days. Retry server errors with the original sender_batch_id within 30 days. The guide recommends PayPal-Request-Id for idempotency and specifies 400 POST requests per minute, with possible temporary throttling and HTTP 429. Sandbox testing verifies business-to-personal movement for PayPal and business-account outflow for Venmo. Simulated errors create no actual payouts. The merchant sets up the live account and webhooks before going live.

### 47. PayPal developer portal · Customize Payouts API integration

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-payouts-customize.md) · [December evidence](../../../../raw/paypal-new/api/payouts/customize-2026-12-26.md) · Lines 11, 15, 19, 23, 27, 29, 43, 66, 67, 82, 83, 87, 91, 106, 110, 112, 114, 116, 126, 128, 146, 147, 156, 160, 164, 168, 169, 170, 172, 174, 176

[July comparison](../../../../raw/paypal-new/api/payouts/standard/customize-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Customize Payouts API integration and what is its scope?

[[paypal-payouts]] → [[source-paypal-portal-api-payouts-customize]] → https://developer.paypal.com/api/payouts/customize. The December 26, 2026 Payouts REST API v1 customization guide covers local-currency payments, selective batch-detail retrieval, duplicate-batch prevention and request idempotency.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

The sender sets items.amount.currency to a supported currency code. This guide says PayPal automatically converts funds and applies fees even without a balance in that currency, and directs readers to supported countries and features. It does not establish universal currency or country eligibility. The merchant uses the creation response's payout_batch_id and a valid access token with GET /v1/payments/payouts/{ID} to retrieve conversion amounts, exchange rates and item fees. The fields query parameter limits returned details for reporting or reconciliation. The batch_header example also contains an empty items array and links. Successful retrieval returns HTTP 200. The sender assigns each new batch a unique sender_batch_id. PayPal rejects reuse within 30 days and links to the original batch. After HTTP 5xx, retry with the original sender_batch_id to avoid duplicate processing. Separately, generate a unique PayPal-Request-Id per payout request and reuse it after network failures or HTTP 5xx. PayPal returns the current payout state if details already exist. For simultaneous requests sharing that key, PayPal processes the first and rejects the second. The guide does not specify a retention period for PayPal-Request-Id or establish wallet-specific eligibility.

### 48. PayPal developer portal · Test your Payouts API integration and go live

[Source](../../../../wiki/sources/paypal/source-paypal-portal-api-payouts-test-go-live.md) · [December evidence](../../../../raw/paypal-new/api/payouts/test-go-live-2026-12-26.md) · Lines 11, 15, 19, 24, 30, 35, 63, 79, 91, 112, 134, 135, 159, 161, 162, 163, 164, 165, 167, 173, 177, 178, 187, 189, 192, 194, 207, 211, 230, 256, 260, 268, 269, 270, 271, 272, 278, 282, 290, 310, 320, 326, 330, 331, 332, 333, 337, 341, 345, 347, 349, 353, 354, 360, 361, 363, 364, 369

[July comparison](../../../../raw/paypal-new/api/payouts/standard/test-go-live-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Test your Payouts API integration and go live and what is its scope?

[[paypal-payouts]] → [[source-paypal-portal-api-payouts-test-go-live]] → https://developer.paypal.com/api/payouts/test-go-live. The December 26, 2026 guide covers positive and negative Payouts REST API v1 sandbox simulations, failure investigation, rate limiting and production deployment. Its simulation-method links contain v5/standard, but the REST examples use v1. The JavaScript SDK version is unspecified.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

Developers obtain an access token before testing and supply case-sensitive simulation values. Creation uses JSON payload pointers and supports HTTP 201 simulations, including a Venmo receiver, plus errors such as unconfirmed sender email, insufficient funds, missing authorization scope and a missing Venmo note. URI parameters simulate batch and item retrieval, item cancellation and batch processing. Cancellation tests include HTTP 200, invalid IDs, incomplete batches, already-canceled items, failed cancellation and incorrect item status. These are simulated outcomes and do not establish complete live cancellation or recipient eligibility rules. The item lookup table inconsistently uses payouts-item and payouts-items. Batch tests cover SUCCESS, PENDING, PROCESSING and DENIED. ERRPYO015 demonstrates a SUCCESS batch with a FAILED item caused by CLOSED_MARKET. PayPal webhook resources omit error objects, so the merchant must GET the payout object to investigate a failure. This guide gives a POST limit of 400 without a time window. PayPal can temporarily throttle apparently abusive traffic and return HTTP 429. Developers should use webhooks or IPN, cache OAuth tokens and contact Merchant Technical Support if affected. To deploy, switch all REST calls from https://api-m.sandbox.paypal.com to https://api-m.paypal.com, replace sandbox credentials with live credentials, update the JavaScript SDK client ID where applicable and deploy new or changed website pages.

## Positions 49–51

[Evidence and questions](queries/q49-51/617394339887/input.json) · [Reviewer answers](queries/q49-51/617394339887/answer.json)

### 49. PayPal developer portal · Cancel or reverse payouts

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-cancel-reverse-payouts.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/cancel-reverse-payouts-2026-12-26.md) · Lines 11, 15, 19, 23, 27, 28, 30, 33, 35, 36, 40, 41, 55, 74, 93, 97

**PASS**  Which December 26, 2026 PayPal portal route covers Cancel or reverse payouts and what is its scope?

[[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-cancel-reverse-payouts]] → https://developer.paypal.com/payouts/use-payouts/cancel-reverse-payouts. The December 26, 2026 guide covers individual unclaimed payout cancellation through the Business dashboard or Payouts API v1 and explains the limits of payment reversal.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

The payer can cancel only an item whose status is UNCLAIMED. In the Business dashboard, the payer searches transactions by recipient email and date range, opens the unclaimed payment and selects Cancel. Through the API, the payer uses a valid access token and POST /v1/payments/payouts-item/{PAYOUT-ITEM-ID}/cancel with the payout_item_id from Show payout batch details. Success returns 200 OK with JSON item details. RETURNED and RECEIVER_UNREGISTERED appear in the example and are not guaranteed outcomes. Unclaimed payouts expire after 30 days and PayPal returns the money to the payer’s PayPal account. PayPal cannot reverse a payment sent to an incorrect email address or phone number. If it remains UNCLAIMED, the payer can cancel it and create a new payout with corrected recipient details.

### 50. PayPal developer portal · Customize Web UI payouts

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-customize-customize-web-ui.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/customize/customize-web-ui-2026-12-26.md) · Lines 7, 8, 11, 15, 19, 21, 22, 23, 24, 28, 34, 36, 37, 38, 39, 40, 41, 42, 44

[July comparison](../../../../raw/paypal-new/payouts/customize-web-ui-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Customize Web UI payouts and what is its scope?

[[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-customize-customize-web-ui]] → https://developer.paypal.com/payouts/use-payouts/customize/customize-web-ui. The December 26, 2026 guide covers local-currency payouts and payout approval controls in the Web UI. The July transaction-reporting route is a distinct guide.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

The Web UI guide says senders can pay in any supported currency without holding a balance in that currency. It refers readers to country and feature support without enumerating restrictions. The sender groups recipients by currency, creates one single-currency file per currency and uploads files individually. PayPal reviews each file and, if valid, displays automatically calculated conversion fees and exchange details. The sender reviews these before selecting Send Payout. To require approval before money is sent, a Business account user opens Manage Approvals through Manage Users, selects Send payouts, designates approvers and turns on approvals. The Send Payout approvers page identifies authorized users. A creator cannot approve their own payout. File validation does not replace required approval.

### 51. PayPal developer portal · PayPal Payouts overview

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-overview.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/overview-2026-12-26.md) · Lines 11, 15, 17, 21, 23, 24, 26, 30, 34, 40, 41, 45, 47, 48, 49, 50, 54, 60, 66, 67, 68, 72

[July comparison](../../../../raw/paypal-new/payouts/standard/overview-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers PayPal Payouts overview and what is its scope?

[[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-overview]] → https://developer.paypal.com/payouts/use-payouts/overview. The December 26, 2026 PayPal Payouts overview covers immediate multi-recipient sending across 90+ countries and 24 currencies using email, phone number or PayPal ID, recipient claims, regional eligibility, sender prerequisites and funding. The separate July Standard Payouts route does not establish a change in coverage.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

For all payout options, the sender needs a PayPal Business account, Payouts access, confirmed identity and email, a linked bank account and sufficient funds. The sender applies for access and supplies business information. PayPal reviews the application and emails its decision. The sender can set up and test in sandbox during review. The PayPal balance must cover the payout total and fees. Only certain currencies allow payment without a matching currency balance. For others, the sender can transfer the balance into another currency. Existing PayPal or Venmo recipients receive a notification prompting login for payment details. New recipients are prompted to open an account and claim their money. Venmo payouts are US-only and USD-only, and Venmo notifications are mobile-only and require a US mobile number. Some countries restrict payout features. The overview does not establish that a credit card alone satisfies its linked-bank-account prerequisite.

## Positions 52–54

[Evidence and questions](queries/q52-54/19e01d54913b/input.json) · [Reviewer answers](queries/q52-54/19e01d54913b/answer.json)

### 52. PayPal developer portal · Plan your integration

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-plan-your-integration.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/plan-your-integration-2026-12-26.md) · Lines 11, 15, 19, 21, 23, 24, 25, 26, 30

**PASS**  Which December 26, 2026 PayPal portal route covers Plan your integration and what is its scope?

The December 26, 2026 guide [[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-plan-your-integration]] covers https://developer.paypal.com/payouts/use-payouts/plan-your-integration. It helps businesses choose a PayPal Payouts integration pattern and recipient wallet based on volume, frequency, automation needs and technical capabilities.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

Businesses sending infrequent payouts can manually upload files through the PayPal dashboard without technical setup. Businesses preferring large-scale batch processing prepare formatted files and transfer them securely to DropZone through SFTP, which requires technical expertise. PayPal processes both types of uploaded files and sends the payouts. Businesses with frequent, high-volume payouts can integrate the REST Payouts API to automate payments to multiple recipients with real-time processing. Supported destinations are PayPal accounts and Venmo users. The guide gives suitability recommendations without specifying account eligibility requirements, numerical batch limits or payment status procedures.

### 53. PayPal developer portal · Use large-batch file transfer

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-send-money-use-large-batch-file-transfer.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/send-money/use-large-batch-file-transfer-2026-12-26.md) · Lines 11, 15, 17, 23, 24, 25, 33, 35, 37, 38, 39, 49, 50, 51, 52, 53, 68, 69, 70, 72, 74, 75, 81, 84, 91, 92, 93, 123, 131, 135, 136, 137, 139, 161, 162, 165, 180, 182, 184, 185, 196, 198, 207, 208, 214, 215, 216, 219, 223

[July comparison](../../../../raw/paypal-new/payouts/large-batch-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Use large-batch file transfer and what is its scope?

The December 26, 2026 guide [[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-send-money-use-large-batch-file-transfer]] covers https://developer.paypal.com/payouts/use-payouts/send-money/use-large-batch-file-transfer. It explains preparing, uploading, validating and reconciling DropZone SFTP payout files for more than 15,000 PayPal or Venmo recipients at once.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

The sender must complete mandatory SFTP setup and set up and fund a PayPal Business account. Prepare a UTF-8 .csv or .csv.gz file with one currency, one initial PAYOUT_SUMMARY, matching positive totals and payment count, and one row per payment. Use a unique compliant filename with an epoch timestamp in the past or up to seven days ahead. The filename reference permits 63 characters. The sandbox has an unspecified item limit. PayPal recipients use an associated email, phone number or encrypted account number. Venmo recipients use a US mobile number or handle. Venmo privacy defaults to PRIVATE and the Holler URL is deprecated. The guide contains unresolved validation conflicts. The field tables allow 256 subject characters and 30 reference ID characters including underscores and hyphens, while the error table specifies 255 and 63 respectively with alphanumeric IDs. Reference IDs must be unique within the file. The item table permits PAYOUT_VENMO, although INVALID_FIRST_COLUMN specifies PAYOUT only. The sender tests and fixes errors using sandbox credentials before uploading live to Incoming. PayPal validates the file and places reports in Outgoing. ACK means accepted for processing only. NACK requires correction and a differently named file. DUPS indicates a reused filename requiring renaming and reupload. The sender reviews Part reports for progress and Out or Interim reports for all payment statuses and errors, including successful, failed and unclaimed items. PayPal automatically returns funds unclaimed within 30 days to the sender. The Final report covers unclaimed payments 31 days after Interim. December specifies neither an unlimited recipient count nor a numerical processing-part maximum or seven-day duplicate-content rule.

### 54. PayPal developer portal · Use Web UI

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-send-money-use-web-ui.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/send-money/use-web-ui-2026-12-26.md) · Lines 12, 16, 20, 21, 22, 30, 35, 36, 45, 46, 47, 49, 50, 51, 52, 60, 61, 62, 63, 64, 65, 69, 72, 74, 75, 78, 79, 80, 81, 84, 86, 92, 93, 94, 100, 102, 103

[July comparison](../../../../raw/paypal-new/payouts/web/overview-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Use Web UI and what is its scope?

The December 26, 2026 guide [[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-send-money-use-web-ui]] covers https://developer.paypal.com/payouts/use-payouts/send-money/use-web-ui. It explains sending and tracking up to 5,000 payments per CSV file through the PayPal Payouts Web UI, including optional sandbox testing and live submission.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

The sender must complete mandatory Web UI setup and set up and fund a PayPal Business account. Each CSV requires one currency, one row per recipient, consistent column counts and order, and blank placeholders for unused optional fields. Use currency-appropriate decimal separators and quote comma-formatted amounts. PayPal recipients require an associated email or PayerID. Venmo recipients require a US mobile number or handle and a recipient note. Notes are optional for PayPal and limited to 400 characters for either wallet. The wallet defaults to PAYPAL. Venmo privacy defaults to PRIVATE and the Holler URL is deprecated. The first sample conflicts with the stated rules by using a Venmo email and unequal column counts. The sender opens Business Tools → Make Payments → Payouts → Get Started, uploads the file, acknowledges consent and selects Continue. PayPal validates the file and displays it for review. Send Payout submits the file. If an approval flow is configured, PayPal routes it to an approver who must approve it. Reuploading the same file within 30 days triggers a duplicate warning. The sender monitors individual payments on the confirmation page or in Activity and can download reports and logs covering fees, statuses and currency conversion. After successful optional sandbox testing, the sender updates the file with actual payouts and uploads it to the live account. This guide does not specify a balance-hold lifecycle or detailed status transitions.

## Positions 55–57

[Evidence and questions](queries/q55-57/fa734154fe80/input.json) · [Reviewer answers](queries/q55-57/fa734154fe80/answer.json)

### 55. PayPal developer portal · Set up accounts and environment for payouts

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-set-up.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/set-up-2026-12-26.md) · Lines 6, 7, 8, 11, 15, 19, 23, 24, 25, 26, 30, 31, 38, 45, 47, 53, 54, 60, 65, 66, 70, 72, 74, 76, 78, 82, 85, 86, 87, 89, 93, 95, 98, 99, 100

**PASS**  Which December 26, 2026 PayPal portal route covers Set up accounts and environment for payouts and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/payouts/use-payouts/set-up, reached through [[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-set-up]]. It covers sender account and environment setup for Web UI file uploads, large-batch DropZone SFTP transfers and Payouts API sandbox testing, plus live activation and funding.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

Web UI senders request access through PayPal or their account manager and can upload payouts after activation. For SFTP, PayPal enables Payouts, onboards the sender to DropZone and sends encrypted access credentials. Setup can take up to 48 hours. The sender chooses password or SSH authentication, supplies the public key if using SSH and authorizes users. Sandbox and production use separate hosts on port 22. For API testing, PayPal creates default sandbox business and personal accounts. Developers create a Merchant app, configure webhook subscriptions, obtain app and account credentials and prepare their server. They verify transfers from the business sender to the personal PayPal recipient, but for Venmo the guide specifies checking only the business account debit. Live senders must verify their Business account through identity and email verification and link a bank account or credit card, then separately request activation from PayPal support. They must maintain sufficient PayPal balance, with transfers, auto-funding and monitoring described. The 48-hour estimate applies to DropZone setup, not payout delivery or general live activation.

### 56. PayPal developer portal · Use payouts to Venmo

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-venmo.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/venmo-2026-12-26.md) · Lines 6, 7, 8, 9, 12, 16, 26, 27, 28, 32, 34, 36, 42, 46, 56, 57, 58, 59, 60, 61, 74, 88, 89, 90, 92, 98, 100, 101, 102, 106, 108, 109

[July comparison](../../../../raw/paypal-new/payouts/venmo-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers Use payouts to Venmo and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/payouts/use-payouts/venmo, reached through [[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-venmo]]. It covers US-only Venmo payouts, recipient notifications and claiming, and enablement through the Payouts API, Payouts Web and large-batch DropZone transfers.

**FAIL**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

Senders must complete the payout prerequisites for each channel. After API integration, they set recipient_wallet to Venmo, match recipient_type to PHONE, EMAIL or USER_HANDLE, supply the corresponding receiver and include a note. The guide permits US mobile numbers and describes email addresses and Venmo handles. After enabling Payouts Web, senders add a Recipient Wallet column specifying Venmo and include a recipient message. A blank wallet cell defaults to PayPal. Large-batch senders establish a DropZone account and create CSV files with PAYOUT_VENMO items. The example mixes PayPal and Venmo rows and uses mobile numbers for Venmo. Existing recipients receive a phone notification containing the sender's note. Recipients without Venmo receive a text inviting them to create an account and claim the payout. The message appears in their feed under their privacy settings. The guide explicitly limits availability to the US. Its examples use USD, but it does not expressly establish a USD-only restriction, a claim deadline or exhaustive file-channel identifier validation rules.

The installed source summary states an unconditional US-and-USD eligibility restriction. The assigned December guide explicitly establishes US-only availability at line 16, but USD appears only in examples at lines 74 and 106–111. The summary overstates the currency evidence for this route.

### 57. PayPal developer portal · View reports and transaction logs

[Source](../../../../wiki/sources/paypal/source-paypal-portal-payouts-use-payouts-view-transactions.md) · [December evidence](../../../../raw/paypal-new/payouts/use-payouts/view-transactions-2026-12-26.md) · Lines 6, 7, 8, 9, 12, 16, 20, 25, 26, 27, 28, 40, 42, 45, 49, 50, 54, 56, 61, 63, 64, 70, 72, 76, 78, 79, 85, 89, 90, 91, 97, 100, 101, 107, 113, 115, 119, 123, 124, 125, 128, 132, 133, 134, 135, 138, 144, 149, 154, 158, 159, 161, 162, 163, 164, 165, 168, 169

[July comparison](../../../../raw/paypal-new/payouts/view-transactions-2026-07-15.md) · related July path

**PASS**  Which December 26, 2026 PayPal portal route covers View reports and transaction logs and what is its scope?

The December 26, 2026 guide is https://developer.paypal.com/payouts/use-payouts/view-transactions, reached through [[paypal-payouts]] → [[source-paypal-portal-payouts-use-payouts-view-transactions]]. It covers Business account reporting, payout transaction logs, reconciliation, compliance, troubleshooting and large-batch SFTP stage reports.

**PASS**  Which payout actions, eligibility, status or channel-specific limits does this guide explain and who handles them?

Business account holders generate customizable activity reports and receive notification when downloads are ready. PayPal must enable access to each settlements and transaction details report. Settlements covers sent and refunded payouts, while transaction details covers all payout transactions except declines. Both exclude declined payments and support CSV or TSV downloads. Users match the activity report Transaction ID against PayPal Reference ID and inspect transaction event codes. PayPal temporarily holds the payout amount and fees at initiation (T1503), then releases the hold when the batch completes (T1105). Declines can leave a higher final balance than during the hold. Large-batch senders retrieve CSV stage reports from the DropZone SFTP Outgoing folder. Under Activity → All transactions, users filter for Payouts, with a 30-day default and searches covering the previous three years. Individual payout logs download as CSV or TXT and include conversion rates, fees and both currency totals when applicable. Only UNCLAIMED items can be cancelled. Failed cancellation and already-cancelled items have distinct errors. Unregistered recipients receive a signup link, while recipients with unconfirmed contact details must confirm them. In either case, unclaimed funds return to the sender after 30 days. Recipient currency review and regulatory review can leave payments pending. Locked recipient accounts and transaction-limit failures return funds. The error table also identifies sender verification, funding, geographic, account, recipient, currency, risk and compliance restrictions. Senders should correct applicable errors before retrying and follow the specific retry or support instructions.

## Positions 58–58

[Evidence and questions](queries/q58-58/c22ab32317ae/input.json) · [Reviewer answers](queries/q58-58/c22ab32317ae/answer.json)

### 58. PayPal developer portal · Payment Lifecycle

[Source](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-apm-reference-lifecycle.md) · [December evidence](../../../../raw/paypal-new/platforms/checkout/apm/reference/lifecycle-2026-12-26.md) · Lines 1, 2, 9, 13, 15, 17, 18, 20, 22, 36, 38, 42, 43, 47, 51, 52, 56, 60, 64, 66, 70, 71, 75, 79, 80, 84, 86, 90, 91, 99, 101, 105, 109, 113, 114, 118, 122, 123, 127, 131, 135, 139

**PASS**  Which December 26, 2026 PayPal portal route covers Payment Lifecycle and what is its scope?

The December 26, 2026 Payment Lifecycle guide is https://developer.paypal.com/platforms/checkout/apm/reference/lifecycle, reached through [[paypal-apm]] → [[source-paypal-portal-platforms-checkout-apm-reference-lifecycle]]. It covers Platforms alternative payment methods using the JavaScript SDK or Orders API v2 alone, including payer redirects, approval, automatic or manual capture, reversal, fulfillment and refunds. It distinguishes the Order representing the transaction from each individual Capture representing a payment within that Order. The guide specifies no JavaScript SDK version. Evidence is [[raw/paypal-new/platforms/checkout/apm/reference/lifecycle-2026-12-26]].

**PASS**  How are buyer actions, order status, capture results and fulfillment distinguished by the platform APM lifecycle?

Fulfill only when the Capture is COMPLETED and funds are available. Order COMPLETED merely starts the separate Capture lifecycle. Providing payment_source at order creation skips CREATED and returns PAYER_ACTION_REQUIRED. Otherwise, attach the payment source using Confirm Order. At PAYER_ACTION_REQUIRED, the JavaScript SDK redirects the payer to the APM experience, while an Orders API-only integration must redirect using the payer-action HATEOAS link. PENDING_APPROVAL means the payer has finished their action, but PayPal approval remains outstanding. Wait for CHECKOUT.ORDER.APPROVED before confirming approval to the payer, which can take several hours. At APPROVED, tell the payer the payment is processing. PayPal recommends setting processing_instruction to ORDER_COMPLETE_ON_PAYMENT_APPROVAL at creation so PayPal automatically attempts capture on approval. Manual integrations must invoke the Order Capture API. PayPal automatically reverses approved orders left uncaptured for three hours. Only CHECKOUT.PAYMENT-APPROVAL.REVERSED reports REVERSED, and GET returns HTTP 404. Clean up the order and notify the payer of cancellation and reversal, whose timing depends on the payment method. Check Capture status in the Order API response or PAYMENT.CAPTURE.* webhooks. For PENDING, withhold fulfillment, optionally inspect status_details and await PAYMENT.CAPTURE.COMPLETED or PAYMENT.CAPTURE.DENIED. For COMPLETED, fulfill and optionally notify the payer. For DECLINED, do not fulfill, update records and notify the payer. PayPal automatically reverses funds if they already left the payer’s funding source. PARTIALLY_REFUNDED means less than the captured amount was refunded, while REFUNDED means an equal or greater amount was refunded. Notify the payer of the applicable refund and explain that return timing depends on the payment method.

## Positions 59–61

[Evidence and questions](queries/q59-61/df0d572a737b/input.json) · [Reviewer answers](queries/q59-61/df0d572a737b/answer.json)

### 59. PayPal developer portal · Save Venmo for purchase later with JavaScript SDK v5

[Source](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo.md) · [December evidence](../../../../raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-2026-12-26.md) · Lines 6, 11, 15, 19, 25, 31, 33, 39, 40, 41, 42, 43, 45, 49, 52, 53, 62, 68, 77, 79, 83, 100, 101, 106, 148, 153, 165, 182, 186, 223, 226, 227, 232, 255, 270, 305, 307, 308, 309, 313, 315, 319, 355, 358, 359, 390, 461, 480, 492, 493, 540, 594, 595, 596, 600, 607

**PASS**  Which December 26, 2026 PayPal portal route covers Save Venmo for purchase later with JavaScript SDK v5 and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo]] → https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo. The December 26, 2026 guide covers US-only Venmo vaulting without a purchase using JavaScript SDK v5 and Payment Method Tokens v3. It supports future checkout, subscriptions, deferred billing and pay-after-use transactions, including charges without the payer present.

**PASS**  How does this platform integration link the buyer, seller and saved Venmo method for purchase later, and what prerequisites apply?

Uniquely identify each payer, obtain a PayPal Developer account and sandbox credentials, onboard platform sellers, confirm business-account approval for saving Venmo and enable Vault. Sandbox enablement requires separate live vetting. Generate a fresh OAuth id_token whenever payment fields render. For returning buyers, optionally supply the stored PayPal customer ID as target_customer_id to display their Venmo handle. Pass the token through data-user-id-token and include the seller's merchant-id when processing for another merchant. Enable Venmo funding and select FUNDING.VENMO for a Venmo-only button. Platform requests use PayPal-Auth-Assertion and PayPal-Partner-Attribution-Id. The dedicated platform setup example uses usage_type PLATFORM, while the direct merchant example uses MERCHANT. The combined backend example mixes MERCHANT with platform headers, which merchants are instructed to omit. createVaultSetupToken returns the server-created setup token ID. At PAYER_ACTION_REQUIRED, the buyer authorizes only the vault connection through mobile App Switch, desktop QR approval or fallback web login. No purchase amount appears. In onApprove, send vaultSetupToken to the server for exchange through POST /v3/vault/payment-tokens. Associate the returned payment token id and customer.id with the buyer, optionally using merchant_customer_id for mapping. Reference the payment token in subsequent or recurring Orders v2 transactions. PayPal requires FraudNet and Magnes risk data. Send the matching FraudNet CMID in PayPal-Client-Metadata-Id on every customer-initiated saved-token charge and retain and send the device-session CMID for absent payers. Missing risk data makes declines likely. Desktop App Switch, iframe rendering and teen accounts are unsupported. This guide does not specify subsequent-purchase sandbox support or capture verification procedures.

### 60. PayPal developer portal · Save Venmo for purchase later with JavaScript SDK v6

[Source](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6.md) · [December evidence](../../../../raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-v6-2026-12-26.md) · Lines 6, 11, 15, 17, 21, 23, 27, 33, 34, 35, 37, 39, 47, 53, 54, 58, 64, 65, 66, 70, 76, 79, 80, 81, 82, 112, 124, 130, 152, 154, 166, 184, 189, 196, 229, 231, 232, 282, 287, 291, 303, 316, 320, 324, 331, 333, 337, 341, 346, 355

**PASS**  Which December 26, 2026 PayPal portal route covers Save Venmo for purchase later with JavaScript SDK v6 and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6]] → https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later/js-sdk/venmo-v6. The December 26, 2026 guide covers JavaScript SDK v6 for platforms and marketplaces saving US Venmo accounts in a seller-owned vault without a purchase or money movement. The resulting vault ID supports later Orders v2 charges.

**PASS**  How does this platform integration link the buyer, seller and saved Venmo method for purchase later, and what prerequisites apply?

Create a Vault-enabled sandbox app, onboard a sandbox seller, obtain its merchant ID and authorization assertion and the platform BN code, and obtain a non-self-service Venmo sandbox payer account. Live use requires seller onboarding and PayPal vetting. Keep secrets and assertions server-side. Send the seller's PayPal-Auth-Assertion and platform PayPal-Partner-Attribution-Id on every PayPal call. Vault objects resolve only under their creating assertion, and another assertion returns 404. The recommended seller-scoped client token needs no merchantId. Client ID plus seller merchantId supports saving but findEligibleMethods fails with ERR_INIT_FIND_ELIGIBLE_METHODS. The client-token-only eligibility check is optional, informational and unenforced. Create a Venmo save payment session and synchronously call start() on click with an unawaited Promise resolving to {vaultSetupToken}. The server creates the setup token through POST /v3/vault/setup-tokens. This guide's example uses usage_type MERCHANT under the seller assertion. Return and cancel URLs require app_switch_context. Native-app flows use NATIVE_APP and omit buyer_user_agent. start() resolves at setup-token creation. Payer approval arrives through onApprove, whose orderId equals session.vaultSetupToken and whose payload lacks vaultSetupToken. Exchange that approved token server-side through POST /v3/vault/payment-tokens. Store the payment token id as the vault ID and its customer.id for the buyer, discarding the different setup-token customer ID. Sandbox requires sandboxSupport enabled, offers web login without QR or App Switch and cannot test subsequent saved-token purchases. Remove sandboxSupport for live use. Collect required FraudNet and Magnes risk data and send the matching CMID in PayPal-Client-Metadata-Id, retaining the device-session CMID for absent payers. Missing risk data makes declines likely. In production authenticate the payer and retrieve the vault ID and CMID from server records. Create each later order using the same seller assertion and payment_source.venmo.vault_id. Capture APPROVED orders and verify purchase_units[0].payments.captures[0].status is COMPLETED before fulfillment. A COMPLETED order can contain a declined payment. Request the full representation or retrieve the order to inspect capture status.

### 61. PayPal developer portal · Save Venmo for purchase later with the Payment Method Tokens API

[Source](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-payment-tokens-api-venmo.md) · [December evidence](../../../../raw/paypal-new/platforms/checkout/save-payment-methods/purchase-later/payment-tokens-api/venmo-2026-12-26.md) · Lines 6, 12, 16, 19, 26, 32, 33, 34, 35, 39, 45, 46, 47, 48, 50, 52, 56, 58, 59, 60, 61, 62, 75, 80, 81, 84, 85, 87, 89, 91, 96, 99, 100, 105, 135, 157, 185, 195, 199, 200, 202, 208, 209, 211, 231, 235, 275, 339, 343, 354, 362, 376, 377, 378, 384, 385, 386, 388, 392, 393, 394, 395, 396

**PASS**  Which December 26, 2026 PayPal portal route covers Save Venmo for purchase later with the Payment Method Tokens API and what is its scope?

[[paypal-vault]] → [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-payment-tokens-api-venmo]] → https://developer.paypal.com/platforms/checkout/save-payment-methods/purchase-later/payment-tokens-api/venmo. The December 26, 2026 guide covers US-only, server-to-server Venmo vaulting through Payment Method Tokens v3 without rendering the JavaScript SDK. Saving creates no order, capture or initial charge. Orders v2 supports later purchases, recurring billing, subscriptions and deferred charges.

**PASS**  How does this platform integration link the buyer, seller and saved Venmo method for purchase later, and what prerequisites apply?

Uniquely identify each buyer, obtain a Venmo-enabled PayPal Business account and REST credentials, enable Save PayPal and Venmo payment methods, support browser or app redirects and complete live vault vetting. Platforms saving for sellers must consistently use the Platform integration tab. Create a setup token through POST /v3/vault/setup-tokens with usage_type PLATFORM, the platform BN code in PayPal-Partner-Attribution-Id and the seller authorization assertion in PayPal-Auth-Assertion. Direct merchants use their separate MERCHANT example. An optional merchant_customer_id maps the buyer to local records. Use user_action for the payer instruction. Deprecated vault_instruction remains functional. At PAYER_ACTION_REQUIRED, redirect the buyer to the payer-action link for dedicated consent without a purchase amount. NATIVE_APP attempts App Switch when the operating system recognizes the installed Venmo app, otherwise it opens web approval. DESKTOP_WEB and MOBILE_WEB always use web approval. Native returns are automatic after approval or cancellation, while web returns are manual. After return, retrieve the setup token using GET /v3/vault/setup-tokens/{SETUP-TOKEN-ID} and verify approval before exchanging it through POST /v3/vault/payment-tokens. Reuse the original assertion and attribution headers for both requests. Store the permanent payment token id and PayPal customer.id against the buyer. Later, even without the buyer present, create an Orders v2 order with the token in payment_source.venmo.vault_id. PayPal requires FraudNet and Magnes risk data. Retain the matching FraudNet device-session CMID and send it in PayPal-Client-Metadata-Id on Create Order, including every customer-initiated saved-token charge. Missing risk data makes declines likely. Desktop App Switch, iframes and teen accounts are unsupported. Sandbox supports vault-flow testing, including iOS sandbox App Switch, but subsequent saved-token purchases require live testing. Confirm live vault approval, configure live credentials and webhook endpoints, follow Venmo branding requirements and test supported surfaces. The guide illustrates CAPTURE intent for later orders but does not establish separate capture-status verification procedures or an explicit seller-onboarding prerequisite.

## Positions 62–63

[Evidence and questions](queries/q62-63/b7479550df0a/input.json) · [Reviewer answers](queries/q62-63/b7479550df0a/answer.json)

### 62. PayPal developer portal · Submit the card form with your own button

[Source](../../../../wiki/sources/paypal/source-paypal-portal-platforms-checkout-standard-customize-card-form-submit-button.md) · [December evidence](../../../../raw/paypal-new/platforms/checkout/standard/customize/card-form-submit-button-2026-12-26.md) · Lines 14, 18, 22, 23, 25, 29, 30, 31, 39, 41, 42, 48, 54, 66, 67, 68, 69, 99, 103, 105, 106, 108, 112, 114, 115, 116, 117, 118, 126, 130

**PASS**  Which December 26, 2026 PayPal portal route covers Submit the card form with your own button and what is its scope?

[[paypal-platforms]] → [[source-paypal-portal-platforms-checkout-standard-customize-card-form-submit-button]] → https://developer.paypal.com/platforms/checkout/standard/customize/card-form-submit-button. The December 26, 2026 guide covers replacing the standard PayPal Checkout credit or debit card form’s submit button with your own checkout button. It applies globally to existing JavaScript SDK v5 integrations and excludes Advanced Credit and Debit Card Payments.

**PASS**  Which platform actors and integration steps does this guide cover and what prerequisites or limitations are stated?

The checkout developer uses the JavaScript SDK and Orders REST API. Set expandCardForm and hideSubmitButtonForCardForm to true, retain the object returned by paypal.Buttons() before rendering, and have the payer’s button call submitCardForm() on that object. Expansion triggers createOrder when the buttons render. By default, the payer opens the form and PayPal displays its Pay button. With customization, invalid or missing required fields are highlighted for correction and resubmission. The promise resolves without a value. After validation, onApprove signals payment approval and onError handles errors preventing completion. Approval and server capture are separate checks. Test in the sandbox using a generated test card, verify the expanded form and hidden Pay button, and confirm both onApprove and server capture. Real cards do not work in the sandbox.

### 63. PayPal developer portal · PayPal Complete Payments platform overview

[Source](../../../../wiki/sources/paypal/source-paypal-portal-platforms-overview.md) · [December evidence](../../../../raw/paypal-new/platforms/overview-2026-12-26.md) · Lines 12, 16, 20, 21, 22, 23, 24, 26, 32, 34, 49, 51, 52, 53, 54, 55, 63, 69, 81, 84, 85, 86, 87, 88, 89, 93, 95, 96, 97, 98, 99, 100, 104, 105, 109, 111, 119, 121

**PASS**  Which December 26, 2026 PayPal portal route covers PayPal Complete Payments platform overview and what is its scope?

[[paypal-platforms]] → [[source-paypal-portal-platforms-overview]] → https://developer.paypal.com/platforms/overview. The December 26, 2026 PayPal Complete Payments platform overview compares PayPal Checkout and Expanded Checkout for marketplaces and platforms processing multiparty payments and onboarding global sellers under local compliance rules. It also covers partner fees, foreign exchange, payouts, disputes and chargebacks. It specifies no SDK version.

**PASS**  Which platform actors and integration steps does this guide cover and what prerequisites or limitations are stated?

Platforms complete the information form for PayPal to assess their business and recommend a solution. Sellers and small business owners should skip it. Test with a standard developer account in the sandbox, apply for live credentials and obtain platform or marketplace approval before going live. Both packages support client-side and server-side integration, PayPal, Pay Later, US-only Venmo, alternative methods, cards, one-time sales, authorization and capture, voids and refunds. Expanded Checkout adds Advanced Credit and Debit Card Payments, branded card fields, custom user experience and customizable fraud protection. Platforms may charge commissions on transactions facilitated for sellers, who see Partner commissions. First-party integrations cannot charge platform fees. Fees must match the transaction currency, and the payee must link a bank account. PayPal consolidates each day’s completed fee-bearing transactions into one payment and settles it to the linked bank account the next day. A platform receiving fees cannot hold a PayPal balance in its live API caller account and should use another account for selling or collecting directly from buyers. Set the fee through /v2/checkout/orders in PURCHASE_UNITS.PAYMENT_INSTRUCTION.PLATFORM_FEES.AMOUNT. Omitting the corresponding PAYEE directs the fee to the live API caller account. Partner fee refunds require PayPal enablement for the partner account and use /v2/payments/captures/capture_id/refund with PAYMENT_INSTRUCTION.PLATFORM_FEES.AMOUNT. This overview directs readers to a separate integration guide.

## Linked evidence check for position 56

The initial set passed 125 of 126 questions. The assigned Venmo guide states US availability and uses USD in examples. Its linked [Payouts overview](../../../../raw/paypal-new/payouts/use-payouts/overview-2026-12-26.md) states the US-dollar restriction on line 40. The independent recheck kept the installed source and the original questions. It included all four linked December guides. The initial grades remain above.

[Follow-up order](queries/linked-review/q56-56/4127ae5392da/input.json) · [Independent answer](queries/linked-review/q56-56/4127ae5392da/answer.json)

The sender must complete the prerequisites for each channel. The linked PayPal Payouts overview requires a PayPal Business account, Payouts access, confirmed identity and email, a linked bank account and sufficient PayPal balance for payments and fees. PayPal reviews access requests and emails its decision. Sandbox testing is available during review (overview lines 45–50, 60, 66–72). Venmo is US-only and USD-only. Notifications are mobile-only and require a US mobile number, independently of the payout identifier (overview lines 21–26, 40). Existing recipients receive a phone notification containing the sender’s note and can open their Venmo profile. Recipients without Venmo receive a text prompting them to create an account and claim the money. The feed message inherits the recipient’s privacy settings (Venmo lines 16, 32–36). For the API, the sender integrates Payouts, sets recipient_wallet to Venmo, matches PHONE, EMAIL or USER_HANDLE to receiver and supplies note (Venmo lines 46, 56–61). The linked Send payouts with the Payouts API guide inconsistently directs Venmo users to USER_HANDLE in its recipient-type row while permitting all three types in its wallet row. An omitted wallet defaults to PayPal, including in its misleading Venmo-note example (API lines 72–73, 98–107). The merchant server submits an authenticated POST to /v1/payments/payouts, subject to 400 POST requests per minute and possible temporary throttling (API lines 27, 37, 43–53). A 201 response can be PENDING. The merchant tracks the batch by polling or verified webhooks and checks individual items because batch SUCCESS can include UNCLAIMED and FAILED payments. After a server error, retry with the same sender_batch_id within 30 days. PayPal returns unclaimed money after 30 days (API lines 37, 115–116, 133–149, 169–192, 241, 277–280, 290–302). For Web, the sender enables Payouts Web, includes a Recipient Wallet column and a message per Venmo recipient. Blank wallet cells default to PayPal (Venmo lines 88–94). The linked Use Web UI guide specifies VENMO, a US mobile number or handle, and a required note of up to 400 characters. Its email example conflicts with the identifier table. Files allow up to 5,000 rows, one currency and consistent column counts. PayPal validates after consent and Continue. Send Payout submits the file, a configured approval flow requires an approver, and the sender checks Activity. Reuploading the same file within 30 days triggers a warning (Web UI lines 30, 34–37, 45–51, 62–64, 79–86, 92–94). For large batches, the sender sets up DropZone and supplies PAYOUT_VENMO CSV items (Venmo lines 98–111). The linked Use large-batch file transfer guide describes more than 15,000 recipients per file, US mobile numbers or handles, UTF-8 CSV or compressed CSV, one currency, a leading PAYOUT_SUMMARY and scheduling up to seven days ahead. Its INVALID_FIRST_COLUMN rule conflicts with the documented PAYOUT_VENMO item type, leaving validation uncertain. The sandbox item limit is unspecified (large-batch lines 15–25, 33–39, 49–52, 68–71, 180–185, 207, 215–216). The sender tests before live upload to Incoming and checks Outgoing. PayPal’s ACK establishes readiness for processing only. NACK requires correction and a new filename, while DUPS requires renaming. Part and Interim reports show processing results. PayPal returns money unclaimed within 30 days and issues the Final report 31 days after Interim (large-batch lines 81–93, 129–139). The Venmo guide itself does not define batch statuses, processing deadlines or these numerical channel limits.

The indexed concept and source identify the correct December route. The source explicitly flags the API recipient-type conflict, Web email example and large-batch validation discrepancy. The four linked December guides establish the additional eligibility, funding, channel limits and status qualifications. Actual acceptance of conflicting identifier and file-format instructions remains unresolved.
