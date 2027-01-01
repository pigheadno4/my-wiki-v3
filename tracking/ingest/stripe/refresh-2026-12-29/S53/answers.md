# S53 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S3668 · Accept a payment

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payments-accept-a-payment-variant-ddefdc6c31.md` → `raw/stripe-payments-accept-a-payment-variant-ddefdc6c31-2026-12-29.md`.

**For Accept a payment, what is the concrete task and what limits, prerequisites or decision points affect it?**

For native iOS mobile PaymentSheet, create a `PaymentIntent` with amount and currency on the server, return its client secret and the publishable key, then present the sheet in UIKit or SwiftUI. The December 29, 2026 guide describes iOS 13 or later and requires a Stripe account, server endpoints and at least one enabled method supporting the currency and business country. For saved cards, use the same `Customer` on the Intent and `CustomerSession`. Customer-configured Accounts are unsupported. You can omit both customer objects if cards are never saved (lines 17–35, 51–59, 83–118 and 183–195). Ordinary SwiftUI checkout uses `PaymentSheet.PaymentButton`. For separate selection and confirmation with `PaymentSheet.FlowController`, use `PaymentOptionsButton` then `ConfirmButton` (lines 346–402, 822–824 and 871–913). Delayed methods can fail after sheet completion. Use server events, generally fulfilling on `payment_intent.succeeded`. During `payment_intent.processing`, indicate payment is pending. The guide suggests considering early fulfillment for digital goods. Offer another attempt if processing fails (lines 424–426 and 496–508).

PASS · Q1 covers native iOS PaymentSheet with a server-created PaymentIntent. The answer correctly identifies the account, server, SDK compatibility, payment method eligibility and saved-card conditions (December 29, 2026, lines 17–35, 51–59, 83–118 and 183–195). It distinguishes ordinary SwiftUI presentation from separate FlowController selection and confirmation (lines 346–402, 822–824 and 871–913). It preserves delayed payment uncertainty, server-event fulfillment, the digital goods exception during processing and the retry condition after failure (lines 424–426 and 496–508).

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For native iOS mobile PaymentSheet, the November 7, 2026 guide named `PaymentOptionsButton` for confirmation in the optional SwiftUI `PaymentSheet.FlowController` flow while showing `ConfirmButton` in code. The December 29, 2026 guide corrects the instruction to `ConfirmButton`. Both captures use `PaymentOptionsButton` for selection in that flow and `PaymentSheet.PaymentButton` for ordinary SwiftUI presentation (both dates, lines 346–402, 871–894 and 910–913). December adds a private preview route for native Mobile Checkout Elements with Checkout Sessions (November lines 23–27, December lines 21–29). The revised examples remove `@_spi(CustomerSessionBetaAccess)`, move setup onto the main queue and add `@MainActor` to SwiftUI models (both dates, lines 201–240, 275–325 and 349–384). The Customer creation examples drop `Stripe-Account` (November lines 121–125, 153–157 and 948–952, December lines 123–126, 154–157 and 948–951). The CVC example also drops that header from ephemeral key creation and changes its `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (November lines 954–960, December lines 953–958). These example edits establish no general migration requirement. Both captures retain server-side Intent creation, matching Customers for saved cards and server-event handling for delayed outcomes, including possible early fulfillment of digital goods while processing (November lines 93–108, December lines 95–110, both dates lines 426 and 496–508).

PASS · Q2 correctly identifies the SwiftUI FlowController documentation correction. November 7, 2026 named PaymentOptionsButton for confirmation while the code used ConfirmButton. December 29, 2026 aligns the instruction with the unchanged code. Selection and ordinary SwiftUI presentation remain unchanged (both captures, lines 346–402, 891–894 and 910–913). The private preview addition, Swift setup changes, removal of Stripe-Account from examples and ephemeral key version update are supported by November lines 23–27, 121–125, 153–157, 201–240, 275–325, 349–384 and 948–960 and December lines 21–29, 123–126, 154–157, 201–240, 275–325, 349–384 and 948–958. Server-created Intents, matching Customers and delayed fulfillment guidance remain consistent (November lines 93–108, December lines 95–110 and both captures at lines 426 and 496–508).

## S1181 · Build a subscriptions integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions.md` → `raw/stripe-billing-subscriptions-build-subscriptions-variant-4a413a7044-2026-12-29.md`.

**For Build a subscriptions integration, what is the concrete task and what limits, prerequisites or decision points affect it?**

For Stripe’s December 29, 2026 web integration with Elements and Checkout Sessions, create a Product and recurring Price per plan. Save a Customers v1 Customer ID or a customer-configured Accounts v2 Account ID. The guide lists Accounts v2 as generally available for Connect and Global Payouts and in public preview for others, who need a preview API version. For sales tax, VAT or GST collection, set `automatic_tax[enabled]=true` and check for an active registration in the customer’s jurisdiction or the calculation returns zero. Managed Payments requires a Product `tax_code` (lines 79–126, 242–257 and 318–326). Create a Session with `ui_mode=elements`, `mode=subscription`, the corresponding `customer` or `customer_account`, the Price and `return_url`. Return `client_secret` to the browser. Collect payment details with the Payment Element and submit with `actions.confirm()` in JavaScript or `checkoutState.checkout.confirm()` in React. Use HTTPS for live payments (lines 328–417, 423–462, 513–523 and 580–652). Verify webhook signatures. The example handler leaves Invoice and Subscription event actions as placeholders. Track subscription creation, updates and deletion for access, revoking access on deletion without repeating completed API cancellation work. A canceled subscription cannot be reactivated (lines 654–668, 708–720, 738–748 and 797–801). Stripe’s December 29, 2026 *Using webhooks with subscriptions* guide qualifies the integration guide’s event table. After `invoice.payment_failed`, inspect the `PaymentIntent` status before requesting new card details. Collect a payment method for `requires_payment_method` or have the customer complete authentication for `requires_action`. After `invoice.paid`, retrieve the associated subscription and confirm it is `active` before extending access (webhook guide lines 82 and 132). Anchor configuration supports monthly or yearly intervals only. A direct timestamp must be in the future within the first billing period. Neither anchor option permits a trial. Disabling prorations gives a free initial period with `no_payment_required` and excludes one-time Prices. Default `create_prorations` excludes `amount_off` coupons (integration guide lines 1111–1124, 1139–1143 and 1174–1182). The integrating business must disclose Stripe’s use of Elements interaction data, including cookies and IP addresses, and obtain all necessary rights and consents (lines 1184–1186).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Stripe’s web Elements with Checkout Sessions variant, November 7, 2026 listed only Connect for Accounts v2 general availability. December 29, 2026 also lists Global Payouts, retaining public preview and preview version requirements for other users (November lines 280–284 and December lines 246–250). December adds Product `tax_code` guidance for Managed Payments and a Session tax step for businesses collecting sales tax, VAT or GST, including the zero-tax result without an active local registration (November lines 147–160, 350–357 and December lines 110–126, 318–326). Both Ruby Session examples move from `2026-10-28.endive` and `clientSecret` to `2026-12-16.endive` and `client_secret`, resolving the mismatch with both browser examples (November lines 373–436, 457–486 and December lines 349–412, 434–462). Both guides require signature verification. December removes the Ruby unsigned fallback, adds an event table while leaving handler actions as placeholders, and shows local snapshot forwarding with `--all-snapshot` requiring Stripe CLI v1.51.0 or later (November lines 680–755 and December lines 656–731). Stripe’s December 29, 2026 *Using webhooks with subscriptions* guide qualifies the table’s advice. After `invoice.payment_failed`, inspect the `PaymentIntent` status before requesting new details. Collect a payment method for `requires_payment_method` or have the customer authenticate for `requires_action`. After `invoice.paid`, retrieve the associated subscription and confirm it is `active` before extending access (webhook guide lines 82 and 132). Both integration captures retain recurring Prices, Payment Element collection, JavaScript `actions.confirm()` and React `checkoutState.checkout.confirm()`, the anchor restrictions and the free initial period without a zero-value invoice when prorations are disabled. Both require the integrating business to disclose Stripe’s use of Elements interaction data and obtain the necessary rights and consents (November lines 121–123, 537–547, 604–676, 1148–1210 and December lines 83–85, 513–523, 580–652, 1124–1186).

Approved in the independent source review.

## S3667 · Accept a payment

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payments-accept-a-payment-variant-28eac89300.md` → `raw/stripe-payments-accept-a-payment-variant-28eac89300-2026-12-29.md`.

**For Accept a payment, what is the concrete task and what limits, prerequisites or decision points affect it?**

For Android mobile `PaymentSheet`, create a `PaymentIntent` on your server before collecting payment details. The 2026-12-29 guide requires a Stripe account, server endpoints and at least one enabled payment method. Each method must support the currency and business country (lines 29–35, 76–78, 205). Without reuse, set amount and currency server-side, keep the secret API key there, return the Intent client secret and publishable key, and omit customer configuration in the app. Enable checkout only after loading the configuration successfully (lines 82–109, 207–217). For saved methods, use the same `Customer` on the Intent and `CustomerSession` and pass the customer ID and session client secret to the app. Customer-configured Accounts are unsupported (lines 21–23, 119–132, 347–377). For delayed methods, `Completed` can precede failure. Confirm pending status on `payment_intent.processing`, fulfill on `payment_intent.succeeded` and offer another attempt if processing fails. The event table separately suggests considering early fulfillment for digital goods (lines 568–582).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 Android mobile `PaymentSheet` guide already allowed omitting `Customer` and `CustomerSession` when never saving cards (lines 88–101). The 2026-12-29 guide adds explicit server and Compose or Views instructions for checkout without saving or reusing methods, including which parameters to omit and when to enable checkout (lines 82–109, 207–317). The optional `FlowController` example changes from an ephemeral key to a `CustomerSession` client secret (2026-11-07 lines 725–737 and 2026-12-29 lines 866–878). The CVC example still uses an ephemeral key, now with `Stripe-Version` set to `2026-12-16.endive` and no `Stripe-Account` header, replacing November’s ambiguous use of `2026-10-28.endive` in both headers (2026-11-07 lines 818–839 and 2026-12-29 lines 959–978). Both captures retain server-side outcome tracking, the risk of delayed failure after sheet completion and the suggestion to consider early delivery of digital goods during processing (2026-11-07 lines 427–441 and 2026-12-29 lines 568–582).

Approved in the independent source review.

## S5009 · Receive Stripe events in your webhook endpoint

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-webhooks.md` → `wiki/sources/source-stripe-webhooks.md` → `raw/stripe-webhooks-2026-12-29.md`.

**For Receive Stripe events in your webhook endpoint, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to receive Stripe events at a public HTTPS webhook endpoint, verify them and acknowledge delivery before complex processing. Register up to 16 destinations, select only needed event types and use a separate endpoint for thin events, recommended for most new integrations. Choose snapshots and an API version for full Event payloads or `previous_attributes` without another call. Local HTTP testing can precede registration. The listener instructions specify Stripe CLI v1.51.0 or later and require a terminal for `--forward-to`. L19–22, L43–47, L85, L114–154, L172–176, L610.

Connect platforms choose `@self` for platform resources or `@accounts` for connected-account resources. For Accounts v2 objects representing connected accounts, `@accounts` receives only snapshots and thin events may require `@self`. Organizations choose member accounts or their connected accounts. Use a member-account endpoint for `issuing_authorization.request`, embedded or hosted Checkout redirect control through `checkout.session.completed`, or influencing automatic invoice finalization under automatic collection through `invoice.created`. The organization Ruby snapshot example verifies before using `event.context` to select an account key. For organization thin events with Clover+, identify the account through `EventNotification.context` and set `Stripe-Context` manually on API calls except `.fetchRelatedObject()` and `.fetchEvent()`, which set it automatically. L359–380, L400–422, L443–489, L517–535.

Allowlist Stripe IPs and verify the raw body, `Stripe-Signature` and endpoint secret before acting. For manual verification accept unknown entries and variable order, ignore unsigned debug fields and sandbox `v0`, and compare HMAC-SHA256 over `t`, a period and the unmodified body against every `v1` in constant time. Reject if none matches or the signing timestamp falls outside tolerance. Libraries default to five minutes and zero disables the recency check. Rotation permits immediate expiry or up to 7 days of overlap. Return `2xx` promptly and queue complex work. A `200` confirms delivery only. Expect retries, duplicates and unordered events. Track processed event IDs. L160–166, L555, L570–592, L602–616, L651–683, L757–814, L818.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe documented up to 24 hours of signing-secret overlap. On December 29, 2026, it documented up to 7 days. Immediate expiration and one signature per active secret remained options and behavior respectively. Both captures described raw-body HMAC-SHA256 verification, constant-time comparison and timestamp tolerance. December explicitly requires accepting unknown entries without assuming count or order, keeping `t` and every `v1`, ignoring unsigned `secret`, `destination` and `payload` metadata, and rejecting requests with no match or an out-of-tolerance timestamp. November L650, L680–682, L743–790. December L651, L681–683, L744–812.

November’s first Ruby snapshot example set `400` on signature failure but could continue to `200`, while its dedicated verification example returned immediately. Its organization snapshot example parsed JSON before reading `event.context` without showing signature verification. December’s two snapshot handlers verify first and return on failure. The organization example still selects an account key by context and now passes it as the third retrieval argument after `{}`. In both captures, organization Clover+ thin handlers use `EventNotification.context` and must set `Stripe-Context` manually except on `.fetchRelatedObject()` and `.fetchEvent()`, which supply it automatically. November L194–235, L448–500, L516–534, L703–718. December L196–226, L443–501, L517–535, L705–719.

The own-account snapshot and thin registration examples changed from `2026-10-28.preview` to `2026-12-16.preview`. December adds a CLI v1.51.0 minimum to local listener instructions and `--all-snapshot` to own-account and connected-account snapshot forwarding examples. Thin forwarding commands stayed the same. The organization Checkout event spelling changed from `checkout_sessions.completed` to `checkout.session.completed`. Both captures direct embedded or hosted redirect control to a member-account endpoint. These example and wording changes do not establish a rollout. November L53–94, L124–150, L398–406, L430. December L51–92, L122–150, L389–397, L421.

Approved in the independent source review.

## S2789 · Create subscriptions with Stripe Billing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-connect-subscriptions.md` → `raw/stripe-connect-subscriptions-2026-12-29.md`.

**For Create subscriptions with Stripe Billing, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose who pays whom. A customer can subscribe directly to the platform without a connected account, or pay a connected business through direct or destination charges. Direct charges use connected-account authentication, customer and Price. The Accounts v2 direct example omits the header shown in the fee example, so it does not establish an exception. Destination charges use platform customer and Price plus `transfer_data[destination]`. Accounts v2 destinations need `recipient` with active `stripe_balance.stripe_transfers`. The platform is merchant of record unless `on_behalf_of` names the connected account, which requires a payments capability and, for Accounts v2, `merchant`. Recipient service agreement accounts cannot use it (December 29, 2026 lines 63–118, 146–165, 215–243, 373–385). To bill a connected business for platform access, set up pricing and the intended payment method. Pass one Accounts v2 Account per business with `customer` and `merchant` configurations via `customer_account`, or one Customers v1 platform Customer per business via `customer` (lines 249–285). Only full-Dashboard connected accounts can manage their customers’ subscriptions themselves. Platforms cannot change or cancel another platform’s subscriptions. Disconnecting does not cancel subscriptions, and direct-charge percentage fees can continue while destination invoices cannot finalize (lines 33–40, 532–552).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the platform-access recipe required a separate Customer per connected business and `customer`. On December 29, 2026, that remains the Customers v1 path, while Accounts v2 can use one Account per business with both `customer` and `merchant` configurations via `customer_account` (November lines 216–228 and December lines 267–285). Both captures use `customer.subscription` events for either customer representation and allow provisioning on `invoice.paid` with an `active` subscription. December distinguishes Accounts v2 closure via `v2.core.account.closed` from Accounts v1 disconnection including closure via `account.application.deauthorized`, and adds Global Payouts alongside Connect to the Accounts v2 general-availability note, with other Stripe users in public preview (November lines 238–252, 275 and December lines 295–323, 339). November’s `invoice.payment_failed` row specified PaymentIntent `requires_action` and limited continued subscription `incomplete` status to the first invoice. December refers readers elsewhere for those statuses. Its `invoice.updated` row retains invoice `paid` or `open` status but drops the boolean `paid` description (November lines 277–284 and December lines 341–343). December explicitly tells readers to replace the trial example with a future Unix timestamp. Both retain `trial_period_days` as an alternative and allow trial creation without a payment method (November lines 389–402 and December lines 476–502).

Approved in the independent source review.

## S3669 · Accept a payment

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payments-accept-a-payment-variant-bd83b80120.md` → `raw/stripe-payments-accept-a-payment-variant-bd83b80120-2026-12-29.md`.

**For Accept a payment, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept a payment with React Native mobile PaymentSheet, set up a Stripe account, server endpoints, the SDK and a publishable key. Enable at least one payment method and check currency and business-country support. Create the `PaymentIntent` on the server, then call `initPaymentSheet` and `presentPaymentSheet`. For separate confirmation, set `customFlow` to true and call `confirmPaymentSheetPayment` after selection (December 29, 2026, lines 27–33, 49–72, 104–139, 204–248, 283–314, 723–755). Future reuse requires a `Customer`, and customer-configured Accounts are unsupported. On iOS, methods requiring a return URL need a custom scheme and SDK callback handling (lines 19–21, 119–131, 316–339, 376–383). For delayed payments, use server webhooks to establish success before fulfillment. The guide separately suggests possible early delivery of digital goods while payment is pending. Offer another attempt if a processing payment fails (lines 314, 388–400, 770).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the React Native mobile PaymentSheet endpoint supplied a CustomerSession secret while the standard and custom flows used `customerEphemeralKeySecret` (lines 127–129, 229–248, 739–743). On December 29, 2026, both examples use `customerSessionClientSecret` consistently with the endpoint (lines 129–131, 229–248, 739–743). December adds a private-preview mobile Checkout Sessions alternative (lines 23–25). The recurring Apple Pay prose now matches the sample’s `cartItems`, and the public-preview Android scanner example changes from `23.25.1` to `24.2.0` (November 7 and December 29, lines 448–457, 570–597). Both captures retain server creation before presentation, optional separate confirmation and the same delayed-payment fulfillment guidance, including possible early delivery of digital goods while processing (November 7, lines 112–129 and December 29, lines 114–131, plus lines 283–314, 398–400, 723–770 in both).

Approved in the independent source review.

## S3753 · Build two-step confirmation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-two-step-confirmation.md` → `raw/stripe-payments-build-a-two-step-confirmation-2026-12-29.md`.

**For Build two-step confirmation, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use this web checkout flow to review an order, validate payment details or calculate tax before confirmation. Enable at least one payment method, use HTTPS for live checkout and match supplied Elements options to the corresponding Intent parameters. ACSS pre-authorized debits are excluded. Client-created deferred Intents cannot use `customer_balance` with dynamic payment methods, so create the Intent on the server with a customer-configured `Account` or `Customer` and return its `client_secret` (2026-12-29 lines 35–37, 47–55, 380–382). Call `elements.submit()`, handle errors, create a `ConfirmationToken` and send its ID to the server for review. Optional Stripe Tax requires enablement and the full billing address. Create the `PaymentIntent` on the server with amount and currency, then use its client secret and the token ID with `stripe.confirmPayment` on the client. For business logic immediately before confirmation, use the separate server-finalization route (lines 183–186, 405, 432–459, 548–584, 589–596, 649–657, 741–747, 783–798).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe excluded BLIK and ACSS pre-authorized debits from this web flow. On 2026-12-29, only the ACSS exclusion remains explicit. The omission does not establish BLIK availability. The server-side `customer_balance` workaround remains unchanged. December adds Global Payouts alongside Connect to the Accounts v2 general availability statement, retaining the preview-version requirement for other Stripe users in public preview (both captures, lines 35 and 257–259). The December summary example adds a JSON request header and awaits the helper. Its asynchronous tax example resolves November’s billing-address ambiguity by replacing `paymentMethodPreview.billingDetails.address` and `shipping` with `payment_method_preview.billing_details.address` and `billing` (2026-11-07 lines 556–557, 579–583, 600–625, 2026-12-29 lines 551–552, 574–579, 596–621). Both guides still use a client-created `ConfirmationToken` for review, server-side `PaymentIntent` creation and client-side confirmation (2026-11-07 lines 410, 653–661, 745–751, 2026-12-29 lines 405, 649–657, 741–747).

Approved in the independent source review.

## S4941 · Set up invoice automation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite-payments.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-setup-invoice-automation.md` → `raw/stripe-use-stripe-apps-netsuite-setup-invoice-automation-2026-12-29.md`.

**For Set up invoice automation, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure Stripe Connector for NetSuite to create NetSuite accounting records from Stripe Billing and Invoicing. Install and connect the app, map required accounts including invoice income, save the appropriate field mapping template and map custom mandatory fields before enabling the connector and automatic sync. Concurrent Payment Linker use requires denylist timing controls. Invoice sync starts at finalization and skips zero-dollar trial invoices by default. Only customer invoice balance credits synchronize when applied to an invoice, excluding billing credit grants and customer cash balances. (December 29, 2026, L13–L19, L33–L49, L126–L134, L165–L170, L216)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 SCN Invoice Automation guide (L216) did not define customer credit balance. The December 29, 2026 guide (L216) specifies the customer invoice balance and excludes billing credit grants and customer cash balances. Both describe automatic sync only upon application to an invoice, with a full invoice, a payment for any amount charged and a credit memo for the applied credit. For amounts under 0.50 USD or negative totals, both describe a 0 USD invoice with offsetting records and accounting for the amount when applied to the next chargeable invoice. The change clarifies scope without documenting a change in processing.

Approved in the independent source review.

## S5011 · Set up and deploy a webhook

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-webhooks.md` → `wiki/sources/source-stripe-webhooks-quickstart.md` → `raw/stripe-webhooks-quickstart-2026-12-29.md`.

**For Set up and deploy a webhook, what is the concrete task and what limits, prerequisites or decision points affect it?**

Register a publicly accessible POST route that accepts unauthenticated requests. For API v2 notifications, create a destination with `event_payload` set to `thin`. API v1 resource event types use `v1.`. Verify each raw body and `Stripe-Signature` with the correct signing secret before acting on the event type (2026-12-29 L259–269, L383–401). Fetch the latest object or optionally the full event when needed, using a restricted key with read access to Payment Intents, Payment Methods and Events in sandbox and live mode. Queue slow work and acknowledge receipt promptly with HTTP 200 (L271–281). Test first in a sandbox. Log the CLI into the server key’s Stripe account, forward all thin events with `--all-thin` or select types with `--events`, export the listener’s `STRIPE_WEBHOOK_SECRET` and restart before triggering an event. Keep keys and signing secrets out of code and never send personal information with the public sample key (L13, L339–381, L407–421).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For local sandbox testing, the 2026-11-07 guide used `--forward-thin-to` for the URL and `--thin-events` for selection, with `"*"` for all thin events (L331–353). The 2026-12-29 guide uses `--forward-to` for the URL, `--all-thin` for all thin events and `--events` for selected types (L347–369). Both require the CLI login to match the server’s restricted sandbox key account and instruct developers to export the listener secret and restart before triggering the API v1 event that produces the matching `v1.` thin notification (2026-11-07 L323–365, 2026-12-29 L339–381). The sample Stripe dependencies also changed from Node `^23.0.0` and `23.0.0`, Python `16.0.0` and Go `v87.0.0` to Node `^23.4.0` and `23.4.0`, Python `17.2.0` and Go `v87.3.0` (2026-11-07 L472, L485, L630, L813, 2026-12-29 L488, L501, L646, L829). These examples establish no minimum SDK version or removal of older CLI flags.

Approved in the independent source review.

## S1285 · Using webhooks with subscriptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-webhooks.md` → `raw/stripe-billing-subscriptions-webhooks-2026-12-29.md`.

**For Using webhooks with subscriptions, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure a destination for asynchronous Stripe subscription events. For an app webhook, register the endpoint in Workbench, verify incoming events and test delivery. Stripe also describes Amazon EventBridge and Azure Event Grid destinations. Use `customer.subscription` events for both Customer and Accounts v2 representations (2026-12-29, lines 9–18, 28–30). On `invoice.payment_failed`, inspect the PaymentIntent. Collect a payment method for `requires_payment_method` or notify the customer to authenticate for `requires_action`. With `charge_automatically`, first-invoice failure leaves the subscription `incomplete` and renewal failure makes it `past_due`. With `send_invoice`, `past_due` applies when the invoice remains unpaid by its due date. Another retry is not guaranteed (lines 82–86, 152). After `invoice.paid`, retrieve the subscription and confirm `active` before extending access because all-invoices resolution can leave other invoices outstanding (lines 126–132). A failed `invoice.created` acknowledgment can delay finalization of all automatic-collection invoices for up to 72 hours. Account and connected-platform endpoints count, organization endpoints are excluded, and custom scheduled finalization and synchronous payment attempts are exceptions. Handle `invoice.finalization_failed` because access can continue while collection is blocked (lines 163–166, 193–197).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, `invoice.payment_failed` rows disagreed between `requires_action` and `requires_payment_method` and applied `incomplete` inconsistently (lines 55, 94, 112). On 2026-12-29, Stripe directs readers to inspect the PaymentIntent, collect a payment method for `requires_payment_method` or prompt authentication for `requires_action`. Automatic collection distinguishes first-invoice `incomplete` from renewal `past_due`, while `send_invoice` becomes `past_due` when unpaid by the due date (lines 48, 82, 91). The November finalization section used `subscription` without qualification (line 219). December tells webhook handlers to inspect the Invoice in `data.object` using the endpoint’s API version. From `2025-03-31.basil`, check for a non-null `parent` with `parent.type=subscription_details` and read `parent.subscription_details.subscription`. Earlier versions use a non-null `subscription` (lines 182–185). Both captures already distinguished API versions for risk-event lookup and required confirming `active` after `invoice.paid` before extending access (November lines 128–142, 158 and December lines 102–116, 132). Both use `customer.subscription` events for either customer representation. December adds Global Payouts alongside Connect to the Accounts v2 general availability statement and retains public preview for other Stripe users (both captures, lines 28–30).

Approved in the independent source review.

## S3710 · Alma payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-alma.md` → `raw/stripe-payments-alma-2026-12-29.md`.

**For Alma payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To offer Alma through Stripe, check domestic B2C eligibility in BE, ES, FR, IT, LU or NL, the EUR 50–5,000 range and business and MCC restrictions. Alma can vary available options and ranges. Customers authenticate with Alma and choose 2, 3 or 4 interest-free installments for a single purchase (December 29, 2026, lines 11–21, 23–41, 635–702, 786). Add the required sales terms and enable Alma in payment method settings for Stripe front-end products. Connect platforms and online marketplaces must request onboarding in the Dashboard. Immediate activation remains subject to review (lines 14, 819–832, 862–866).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s account table included platforms, but its Alma Connect instructions excluded platforms that onboard businesses to accept payments directly and required online marketplaces to request access (lines 19–22, 827–837). On December 29, 2026, Stripe omits that table row and exclusion, explicitly includes platforms and requires both platforms and marketplaces to request Dashboard onboarding. The same four Connect charge options remain listed (lines 19–22, 828–838). December describes immediate activation subject to review where November described instant provisional access. Both list single use, immediate payment confirmation and settlement within 3 business days (T+3) (both captures, lines 13–16). These descriptions do not establish approval for any particular platform.

Approved in the independent source review.

## S2866 · Fiat-to-crypto onramp

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-crypto-onramp.md` → `wiki/sources/source-stripe-crypto-onramp-embedded-quickstart.md` → `raw/stripe-crypto-onramp-embedded-quickstart-2026-12-29.md`.

**For Fiat-to-crypto onramp, what is the concrete task and what limits, prerequisites or decision points affect it?**

To embed Stripe’s fiat-to-crypto onramp in a test web page, allowlist the hosting domains, install the pinned private-preview server SDK and use a restricted server key with `Crypto Onramp Sessions` write permission. Upgrade beta integrations first because the beta rejects the samples’ top-level destination fields with `parameter_unknown`. Create an `OnrampSession` on the server and return its client secret so the browser can mount the iframe using a publishable key. Choose React packages or load the direct scripts from Stripe’s domains without bundling or self-hosting them. Never submit personal information with the public sample test key (December 29, 2026, lines 9–32, 661–669, 767–825).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s embedded web quickstart showed a custom Node resource and nested `transaction_details.destination_exchange_amount`. Its blanket statement about missing SDK support conflicted with Java and .NET examples (lines 14–36, 139–166, 848–852). On December 29, 2026, Stripe explicitly limits session creation through server SDKs to private-preview releases, pins Node `23.2.0-alpha.3`, specifies a restricted key with `Crypto Onramp Sessions` write permission and shows top-level `destination_amount`. Beta integrations must upgrade before using these samples or the top-level parameters trigger `parameter_unknown` (lines 15–32, 661–669, 767–775). Both captures retain test keys, domain allowlisting and a server-created session whose client secret lets a React or direct-script client mount the iframe (November lines 9, 850–902, December lines 9, 769–825).

Approved in the independent source review.

## S4374 · Create claimable sandboxes for your app-building platform's users

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-sandboxes-claimable-sandboxes.md` → `raw/stripe-sandboxes-claimable-sandboxes-2026-12-29.md`.

**For Create claimable sandboxes for your app-building platform's users, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs app-building platforms to create a sandbox with `POST /v2/core/claimable_sandboxes` and send the user a hosted link to claim it into a new or existing live account. For your own integration, use `stripe sandboxes create` instead. The platform needs an activated non-Connect live account capable of publishing a public Stripe App, Stripe CLI v1.52.0 or later, Apps CLI plugin v1.19.0 or later and secure server-side storage. Upload from the live account, use the managed app sandbox’s secret key for creation, select a listed `prefill.country` and save plaintext tokens at creation. The example uses `2026-11-18.endive` (L9–11, L23–31, L41–44, L68–85, L122–153, L228–293). Default creation limits are 2 per minute and 5 per hour for `testing`, 4 per minute and 50 per hour for `public`, plus 5,000 per platform per rolling 30 days. Testing allows at most 25 live mode installations. Submit even a previously approved app repurposed for this feature, publish after approval and switch to `channel: public` before launch (L112–118, L447–485). Stripe permanently deletes unclaimed sandboxes after 60 days. Renew seven-day links only while `unclaimed` or `claimed` and redirect the user to the replacement (L149, L305, L319–323). A new account requires application submission before live installation. An existing account with the app already installed can reach `live` on claim. `live` records lifecycle completion. On `apps.install.deleted`, identify the affected connection by installation ID, mark it inactive, stop calls and expected resource events, and prompt for reinstallation or reauthorization before further action (L327–335, L382–404, L542–553).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide described a private preview closed to new users and told platforms to wait for Stripe’s access grant. Its `2026-04-22.preview` create example used `app_channel` and returned flat key strings (L11, L83, L95–119, L143–149). On December 29, 2026, the guide describes automatic enablement and email confirmation after upload, without establishing live eligibility. Its `2026-11-18.endive` example uses `channel` and nested token fields. It specifies a required public `refresh_url` for expired or invalid links and an optional public `return_url` after claim (L77, L125–153, L177–209). December adds default testing and public creation limits of 2 and 4 per minute respectively and 5 and 50 per hour respectively, with 5,000 creations per platform per rolling 30 days. Retry rate-limit `429` responses later, stop on quota `400` until capacity returns and remove unused testing installations for a testing installation-limit `400` (L469–487). December also distinguishes thin lifecycle events on the creating managed app sandbox’s `Your account` destination from mostly snapshot resource events on separate `Connected accounts` destinations in each environment. Verify webhook signatures, retrieve the related sandbox when current state is needed and track installation events under `Your account` in both environments. A completed lifecycle cannot confirm continuing authorization (L489–516, L520–553). Both guides retain the same creation countries, permanent deletion after 60 days unclaimed, seven-day onboarding links, prelaunch review and publication, and the 25-live-installation testing cap (November L155–224, L378–392, December L118, L228–289, L305, L319–323, L461–465).

Approved in the independent source review.

## S3600 · API keys

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-keys.md` → `wiki/sources/source-stripe-keys.md` → `raw/stripe-keys-2026-12-29.md`.

**For API keys, what is the concrete task and what limits, prerequisites or decision points affect it?**

To authenticate Stripe requests, use a public `pk_` key on the client and a confidential secret key on the server. Pass the server key with each request or once when initializing the Stripe SDK. Choose the minimum permissions per service. Account-level secret keys use `rk_` for limited access and `sk_` for full access (API keys, December 29, 2026, lines 15–24, 36–38, 57–63, 149–151). Organization keys use `sk_org` at every selectable permission level (Organization API keys, December 29, 2026, lines 19 and 26). Full-access keys cannot be narrowed, and changing an organization or account scope requires a new key. Save a newly created live secret immediately because it cannot be revealed again. Dashboard rotation allows up to seven days of overlap, but choosing **Now** deletes the old key immediately (API keys, December 29, 2026, lines 69–89, 189–193, 233–243).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe distinguished restricted keys from unrestricted secret keys and instructed readers to reveal and copy live server keys (lines 28–31, 203–209). On December 29, 2026, it calls both secret keys and directs readers to create a live key using a permission template, custom permissions, full access excluding sensitive permissions or full access. Full access cannot be narrowed later (lines 15–18, 57–63, 80–89, 270–277). Compared with November 7, 2026 (lines 242–256), the December 29, 2026 policy creation instructions add two distinct choices. Selecting **Default policy for new keys** automatically applies the policy to future keys and replaces any existing default policy (line 318). Selecting existing keys during policy creation replaces any IP allowlist on those keys (line 324). Both guides keep sandbox and live objects separate and allow up to seven days of Dashboard rotation overlap unless the old key is deleted immediately with **Now** (November 7 lines 43, 163–171 and December 29 lines 155, 233–241).

Approved in the independent source review.

## S4785 · Connected account financial accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-account-management-connected-accounts.md` → `raw/stripe-treasury-connect-account-management-connected-accounts-2026-12-29.md`.

**For Connected account financial accounts, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 Stripe Treasury for platforms guide, a Connect platform starts in a Treasury-enabled sandbox and creates or updates an eligible connected account using Accounts v2. The examples use `2026-12-16.preview`. The account must have no Stripe-hosted dashboard, be in a supported region, have a representative in the same country and supply a valid public URL or a product description of at least 10 characters. Stripe recommends more than 30 characters (L9–L19, L21–L51, L253–L260). Set `requested` to `true` for the needed `money_manager` capabilities. The platform handles collection, and Stripe must verify the requirements before activation. Missed verification deadlines or volume thresholds can lead to suspended functionality or stopped Stripe balance payouts (L286–L288, L308–L336). Check capability status in the Dashboard or API. For direct onboarding updates use the platform key and account ID in `/v2/core/accounts/{id}` without `Stripe-Context`, or offer hosted onboarding. Recipient payout method requests instead use the connected account ID and recipient ID separated by a slash in `Stripe-Context` (L338–L369, L383–L402).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe’s November 7, 2026 Accounts v2 examples used `2026-10-28.preview`. The December 29, 2026 examples use `2026-12-16.preview`. Both request inbound and outbound USD storage and retain Stripe verification before activation (both L51, L268–L288). November explicitly required both directions per currency and listed `stripe_balance` and `stripe_transfers` separately. December describes inbound holding and receiving and outbound holding and sending separately, without settling whether one direction suffices, and lists recipient transfers as `stripe_balance.stripe_transfers` (both L296–L304). November associated `restricted` with `rejected.unsupported_business` and an incomplete website with HTTP 404. December directs readers to `status_details.code`, gives `unsupported_business` as an example and identifies missing website information as the incomplete-site issue. Both retain the product-description fallback for unresolved URL errors (both L369–L381). December specifies the platform key and omission of `Stripe-Context` for direct account onboarding updates. The two-ID recipient payout method context remains unchanged (both L389–L402). November went directly from the setup intent example to listing payout methods (L549–L553). December adds simulated UK and Australian Confirmation of Payee checks with exact name capitalization and spacing. For UK failure-test accounts such as `22222227` and `33333335`, acknowledge the unavailable result before payout and avoid internal-error account `55555559`. Australian payout-failure account numbers do not affect the check (L551–L589).

Approved in the independent source review.

## S1305 · Marketing your Capital program

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital-marketing.md` → `raw/stripe-capital-marketing-2026-12-29.md`.

**For Marketing your Capital program, what is the concrete task and what limits, prerequisites or decision points affect it?**

Platforms must obtain Stripe and its financial partners’ approval separately for each market before using Capital marketing, resubmit even minor edits and unchanged Stripe templates, and retain records. Live embedded components require compliance review using a `delivered` sandbox offer preview. Notify every eligible connected account of available offers. The guide allows email or embedded presentation generally and mentions in-app API notices, yet specifically requires API platforms to deploy their own email campaign. For platform offer emails sent through the Capital API or custom banners, select disclosures using `disclaimer_variant` and include both Canadian clauses for `fundbox_ca_financing` (December 29, 2026, lines 11–23, 29–46, 63–69, 95–111, 137–145).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s no-code offer and payment-progress email description listed US and Australian connected accounts. The introductory partner list omitted Fundbox, although the Australian and Canadian disclosures already named it (lines 75, 137–145). On December 29, 2026, the email description adds Canadian connected accounts and the introduction explicitly maps financing partners to countries, including Fundbox for Australia and Canada (lines 75, 137–151). Both captures require separate market approval and both Canadian disclosures for `fundbox_ca_financing` (lines 40–44, 139–145 in each). The captures establish a documentation change without dating a service rollout.

Approved in the independent source review.

## S4135 · PayTo payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-payto.md` → `raw/stripe-payments-payto-2026-12-29.md`.

**For PayTo payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept domestic Australian PayTo payments in AUD, obtain approval, check the prohibited MCCs and business categories, and complete additional identity verification. The minimum is AUD 0.50 and the default account limit is AUD 10,000 per transaction, rising to at most AUD 100,000 with approval, subject to the customer’s bank limits (December 29, 2026 lines 27–67, 77–91). Stripe sets up one-off mandates automatically. For recurring payments, specify the least permissive `payment_method_options[payto][mandate_options]` and set an amount limit. The customer authorizes the mandate through their bank. Wait for the final payment status, typically reported within 60 seconds after authorization (lines 146–158, 269–281). For insufficient funds, enable up to 4 automatic retries per failed payment within 30 calendar days of the original attempt for recurring subscription invoices, one-off invoices or both. Off-session payments remain marked unsupported with a private preview label (lines 192–213).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the PayTo guide named merchants and Connect platforms or marketplaces, listed seven prohibited MCCs and marked off-session payments unsupported. It listed Billing without retry instructions (lines 27–51, 176–191). On December 29, 2026, it omitted the account-type row while retaining Connect support, added 15 prohibited terms-of-service categories alongside the same seven MCCs, explicitly listed Subscriptions and qualified the unsupported off-session entry with a private preview label (lines 27–67, 192–208). Readers can now find instructions to enable insufficient-funds retries for recurring subscription invoices, one-off invoices or both, capped at 4 retries per failed payment within 30 calendar days of the original attempt (lines 209–213). Both captures require identity verification and customer mandate authorization for domestic Australian AUD payments, with a minimum of AUD 0.50, a default account limit of AUD 10,000 per transaction and up to AUD 100,000 with approval, subject to bank limits (November lines 34–36, 61–75, 130–142 and December lines 33–35, 77–91, 146–158).

Approved in the independent source review.

## S4169 · SeQura payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-sequra.md` → `raw/stripe-payments-sequra-2026-12-29.md`.

**For SeQura payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 Stripe guide covers single-use B2B and B2C installment payments between Spanish businesses and customers for €29–€3,000. Check category restrictions and possible post-activation review. MCC 5262 Marketplaces is prohibited, and accepting connected accounts need `sequra_payments` enabled (lines 9–39, 97, 246–272, 400–406). Enable SeQura in payment method settings for Stripe frontend products. Stripe recommends Checkout Sessions. Invoices require `send_invoice` and one-off payment on the Hosted invoice page. Subscriptions are unsupported (lines 372–391, 430–434). The buyer must authorize on SeQura’s page within 60 minutes or the PaymentIntent returns to `requires_payment_method`. Stripe immediately reports the outcome after purchase completion. Standard payout timing applies (lines 9–14, 416–424).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 Stripe listed Billing and Invoicing, required `send_invoice` and excluded recurring payments. On 2026-12-29 it explicitly describes one-off Hosted invoice page payments and rules out subscriptions (November lines 273, 365–384, December lines 272, 379–391). December adds signature verification for `refund.updated` and `refund.failed`. Both captures direct you to refund another way if the Refund status is `failed` (November line 312, December lines 311–316). For disputes, December replaces November’s `evidence_due_by` with `evidence_details.due_by` and explicitly puts uploaded file IDs in the dispute update’s `evidence` parameter. The single submission and 15-calendar-day deadline from dispute creation remain unchanged (November lines 331–353, December lines 335–360).

Approved in the independent source review.

## S2852 · Crypto onramp error codes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-crypto-onramp.md` → `wiki/sources/source-stripe-crypto-onramp-embedded-components-error-codes.md` → `raw/stripe-crypto-onramp-embedded-components-error-codes-2026-12-29.md`.

**For Crypto onramp error codes, what is the concrete task and what limits, prerequisites or decision points affect it?**

Match the Stripe crypto onramp API error code, when present, to its message. For invalid parameters, check hosted-only and IPv4 or IPv6 CIDR requirements, omit ECI for Mastercard network tokens and include it for Visa network tokens. Don’t retry unchanged. Remove `enable_ledger_live_sdk` from session creation if Stripe returns `crypto_onramp_ledger_live_sdk_disabled`. For `crypto_onramp_unsupported`, create a new `PaymentMethod` and onramp session and retry checkout with a fresh cryptogram only when the message says the existing `PaymentMethod` can no longer be used for this purchase. Stop if Stripe doesn’t support the customer’s country or region (December 29, 2026, lines 9, 35, 42, 61).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Compared with November 7, 2026 (lines 40–54, 68–70, 100–108), December 29, 2026 (lines 35, 42–43, 61) adds hosted-only parameter and CIDR validation messages, tells integrations to omit ECI for Mastercard network tokens and require it for Visa network tokens, and directs them to remove `enable_ledger_live_sdk` from session creation. The December catalog also specifies a new `PaymentMethod`, a new onramp session and a fresh cryptogram for checkout when the existing `PaymentMethod` can no longer be used for that purchase. Both captures advise against retrying unchanged invalid requests or transactions in unsupported customer countries or regions.

Approved in the independent source review.

## S4787 · Build an integration with Treasury for platforms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-build-an-integration.md` → `raw/stripe-treasury-connect-build-an-integration-2026-12-29.md`.

**For Build an integration with Treasury for platforms, what is the concrete task and what limits, prerequisites or decision points affect it?**

In Stripe’s December 29, 2026 v2 preview guide, a Connect platform needs a Treasury-enabled sandbox, responsibility for requirements collection and a connected account without a Stripe-hosted dashboard. A v1 Account can also be specified in a v2 endpoint. The example requests `money_manager` capabilities that initially show `restricted` because requirements are past due (L13–22, L110–130). Use the platform API key and put the direct connected account ID in `/v2/core/accounts/{id}` without `Stripe-Context`, or send an onboarding link (L229–237). Create the financial account in connected account context, match the address type to its country and wait for `active` before retrieving and sharing bank details, even though the UK and EU samples show credentials while `pending`. Simulate an ACH credit and retrieve the financial account to verify receipt (L241–254, L307–317, L345–395, L397–434). Create a separate recipient with local bank capability requested. For recipient updates use the platform key, the recipient ID in the path and the owning connected account ID in `Stripe-Context`. For recipient Account Links use that same context and set `account` to the recipient ID (L476–513, L546–550). Use both IDs in connected account/recipient order for payout method setup and listing, then only the connected account ID for payment from its financial account to the recipient’s bank. The example description conflicts with this route and its USD debit and credit values differ. The sandbox example shows `posted` with a pending trace ID (L554–560, L593–625, L642–677).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s Treasury for platforms sandbox guide told platforms to update the connected account and onboard recipients similarly, leaving the update contexts unspecified (L229–237, L547–549). On December 29, 2026, it explicitly used the platform API key and the updated account’s ID in `/v2/core/accounts/{id}`. Direct connected account updates omit `Stripe-Context`. Recipient creation and updates use the owning connected account ID as context, as do recipient Account Links with the recipient ID in `account` (L229–237, L546–550). The connected account creation and payout method listing examples changed from `2026-10-28.preview` to `2026-12-16.preview` (November L27, L599, December L27, L600). Both captures use connected account/recipient context for payout method setup and listing, then connected account context alone for outbound payment. Setup and payment creation examples still use `2026-06-24.preview` (November L553–559, L594–609, December L554–560, L595–610). These are documentation and example changes, with no stated change to runtime behavior.

Approved in the independent source review.

## S4988 · Stripe Subscriptions for Shopify

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-app-integrations.md` → `wiki/sources/source-stripe-use-stripe-apps-shopify-subscriptions.md` → `raw/stripe-use-stripe-apps-shopify-subscriptions-2026-12-29.md`.

**For Stripe Subscriptions for Shopify, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to install Stripe Subscriptions for Shopify, authorize Stripe, create pay-as-you-go plans for products or variants and display them through the product widget. Merchants need an app-supporting Shopify plan, a Stripe account and at least one product. Billing can be daily, weekly, monthly or yearly (L11–L33, L40–L52, L56–L103). Shopify processing requires a provider that supports subscriptions. For testing, use Shopify Payments in test mode or a supported provider because subscription payments through the Bogus Gateway fail (L26, L49–L54). Shopify-managed methods are the default. Moving a subscription to a Stripe-managed method through migration or a payment method update in Stripe leaves it visible in Shopify but stops Shopify order and payment record creation, which can disrupt fulfillment (L465–L474).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Shopify guide listed `subscription_metadata`, `customer_metadata`, `product_metadata` and `price_metadata` for Sigma (L296–L310). The December 29, 2026 guide lists `subscriptions_metadata`, `customers_metadata`, `products_metadata` and `prices_metadata` (L296–L310). Readers adapting the SQL examples will find revised subscription, product and customer joins (both dates L320, L339–L342, L356, L396, L415–L418, L435). Both captures use `subscription_items_metadata`, restrict the monthly revenue example to active subscriptions with monthly prices and warn that direct Stripe processing stops Shopify order and payment record creation (both dates L375–L383, L399–L401, L465–L474). The captures do not establish a live database migration.

Approved in the independent source review.

## S5010 · Migrate from snapshot events to thin events

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-webhooks.md` → `wiki/sources/source-stripe-webhooks-migrate-snapshot-to-thin-events.md` → `raw/stripe-webhooks-migrate-snapshot-to-thin-events-2026-12-29.md`.

**For Migrate from snapshot events to thin events, what is the concrete task and what limits, prerequisites or decision points affect it?**

Complete the Stripe snapshot-to-thin webhook migration in a sandbox before live mode. You need endpoint code access, destination creation permission, a restricted API key with `Write` access to event destinations and `Read` access to relevant resources, monitoring, signature verification and a server accepting only Stripe IP addresses (2026-12-29 L95–105). Create a disabled thin webhook destination mirroring the snapshot subscriptions with `v1.` prefixes. Deploy the separate route with its own signing secret before enabling delivery. Verify the raw body before parsing JSON and initially return HTTP 200 for valid notifications (L119–121, L185–246, L466–470). Fetch the complete event for optional `changes` and `snapshot_event`. The related object gives the latest resource state. Compare shadow logs against snapshot behavior without thin writes for at least 24–48 hours and fix discrepancies (L15–23, L87–93, L248–250, L366–377). During overlapping writes, use the snapshot ID in both handlers when available, otherwise use the thin event ID for the thin handler. Save the key before processing and delete it on failure before returning an error. Limit overlap to a few hours to one day at most and disable thin writes if problems arise (L379–435). Once thin processing is reliable, disable snapshot delivery. Keep its handler through one successful cycle of the slowest event, then delete the destination, code and secret if stable and update runbooks (L437–456).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 Stripe described creating a thin webhook destination without a separate activation step. Its example fetched the complete event and saved a deduplication key before processing without showing failure cleanup. Retirement depended on stability and the guide recommended completing migration within a few weeks (L155–196, L313–325, L426–457, L475–494, L524–526). On 2026-12-29 Stripe directs readers to create the destination disabled and enable it after deploying the route with its signing secret. It clarifies that the notification omits `snapshot_event` and only the retrieved complete event with a snapshot counterpart carries it. Delete the saved key on processing failure before returning an error so retries can proceed (L15–23, L187–246, L387–422). Disable snapshot delivery once thin processing is reliable and retain snapshot code for one successful cycle of the slowest event, such as one monthly billing cycle. The guide drops the overall few-weeks target and adds rate-limit risk (L437–456, L489–491). Both captures retain sandbox-first migration, matching `v1.` subscriptions, at least 24–48 hours of shadow validation and overlapping writes for a few hours to one day at most (2026-11-07 L97, L164–168, L292–301, L462–473 and 2026-12-29 L105, L196–200, L366–375, L424–435).

Approved in the independent source review.

## S4846 · Prebuilt embedded finance

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-prebuilt-embedded-finance.md` → `raw/stripe-treasury-connect-prebuilt-embedded-finance-2026-12-29.md`.

**For Prebuilt embedded finance, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 US private preview guide shows Connect platforms how to embed financial accounts, transaction history, bills, recipients and Issuing cards. Request preview access, use Accounts v2 with API version `2026-06-24.preview` or later and use a limited-permission secret key for live platform and connected account requests. Grant Money Management Financial Accounts read access and Payout Methods and Outbound Payments write access (L5–23, L33–39, L412–424). Choose the Stripe-enabled card program, update the connected account and collect Stripe’s verification requirements. The Issuing table requires active `money_manager` capabilities before requesting `card_creator`, although both update examples request them together without stating prior activation (L37, L57–86, L132–144, L147–161, L207–219). Align shared features within each server-created Account Session and render each component only after its prerequisites are met. Check activation after onboarding exits. You can show standard balances while onboarding is pending (L29–39, L249–251, L291–301, L347–349, L397–410).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Stripe’s US Connect private preview, November 7, 2026 showed account creation with `2026-10-28.preview` and inline `collectionOptions.only` (L90–103, L166–178, L251–260, L405–413). December 29, 2026 shows updates by connected account ID with `2026-12-16.preview`, adds `requirements` to `include`, routes creation to a separate guide and uses `setCollectionOptions` with `currently_due` and `requirements.only` (L70–85, L147–160, L233–244, L397–409). The finance Account Session example expands feature settings and switches Issuing’s `disable_stripe_user_authentication` from `true` to `false` (November L265–295, December L249–289). These example changes leave the Accounts v2 requirement, `2026-06-24.preview` minimum, live key permissions and shared-feature alignment unchanged (both L13–31). Both captures require capability activation before rendering and leave the Issuing request order unresolved because the table requires prior `money_manager` activation while the examples request both configurations’ capabilities together (November L47–52, L90–105, L151–179, L225–238, L353–355, December L37, L70–86, L132–161, L207–219, L347–349).

Approved in the independent source review.

## S4791 · Cross-border payouts and automatic transfer rules

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules.md` → `raw/stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules-2026-12-29.md`.

**For Cross-border payouts and automatic transfer rules, what is the concrete task and what limits, prerequisites or decision points affect it?**

In Stripe’s 2026-12-29 `2026-12-16.preview` example, a Connect platform uses a Treasury for platforms sandbox and its test keys for every request to onboard a UK property manager with `merchant` and `money_manager` configurations, confirm capability activation and create a GBP storage account (L9–L29, L113–L138). Automatic transfers require scheduled payouts. The example transfers all GBP daily, checks `v2.money_management.received_credit.succeeded` for Stripe’s receipt and `v2.money_management.received_credit.available` for financial account availability, then verifies balances (L180–L203). The platform onboards the Norwegian landlord under the manager, confirms active recipient capabilities and adds a bank payout method through an `OutboundSetupIntent` (L239–L241, L313–L321, L357–L374). `OutboundPayments` from UK businesses require a quote when they are cross-border or involve currency conversion. The platform uses the quote and payout method for the GBP-to-NOK request. The sandbox response shows `processing` with no posting timestamp and does not establish delivery or live eligibility (L395–L418, L463–L488, L513–L526).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe’s `2026-10-28.preview` sandbox guide used US/USD setup examples for a UK manager, watched `v2.money_management.received_credit.created` for movement starting and described quotes as required for cross-border `OutboundPayments` generally (L9, L29–L37, L86, L127–L159, L197, L236, L397). On 2026-12-29, the `2026-12-16.preview` examples use GB/GBP consistently for setup and direct the platform to `v2.money_management.received_credit.succeeded` for Stripe’s receipt and `v2.money_management.received_credit.available` for financial account availability. The guide now specifies that `OutboundPayments` from UK businesses require a quote when they are cross-border or involve currency conversion (L29–L37, L86, L127–L159, L197, L236, L397). Both captures require scheduled payouts, illustrate daily `transfer_all` for GBP, verify balances and use the Norwegian recipient’s payout method and quote. Both payment responses show `processing` with `posted_at` null (2026-11-07 and 2026-12-29, L182–L203, L463–L488, L513–L518).

Approved in the independent source review.

## S2763 · Best practices for risk management

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-connect-risk-management-best-practices.md` → `raw/stripe-connect-risk-management-best-practices-2026-12-29.md`.

**For Best practices for risk management, what is the concrete task and what limits, prerequisites or decision points affect it?**

Before onboarding, decide who bears connected-account losses. Stripe advises new platforms to leave negative-balance liability with Stripe unless they can manage merchant risk. Under either model, listen for the v1 `account.updated` event when Stripe rejects a connected account, including for Accounts v2, and inspect the v1 `Account` payload for the reason (December 29, 2026, lines 11–15, 31–51). Platforms bearing liability can defer manual payouts in creation logic or extend automatic schedules per account. Automatic external debits apply in Australia, Canada, Europe (SEPA, including the UK), New Zealand and the US. New Zealand requires Stripe to collect updated information when requirements come due or change. Debits default to false where the platform handles collection (lines 119–128, 142–149). Permanent v2 closure or v1 deletion is a last resort. For v2 closure, pass all current configurations in `applied_configurations` (line 171).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the platform-liability guide gave only `settings.payouts.schedule` for automatic payout timing and `settings.payouts.debit_negative_balances` for external debits. It described permanent v2 closure or v1 deletion as a last resort (lines 121–129, 143–151, 173). On December 29, 2026, it identifies those fields as Accounts v1, adds `payments.payouts.schedule` and `payments.debit_negative_balances` for Accounts v2 Balance Settings, and requires all current configurations in `applied_configurations` for v2 closure. Manual payout deferral, debit eligibility and defaults, and the permanent last-resort warning remain unchanged (lines 121–128, 142–149, 171). Both captures still direct Accounts v2 users to the v1 `account.updated` event and its v1 `Account` payload for Stripe rejections (lines 31–51 in both).

Approved in the independent source review.

## S2890 · Provide a customer portal to your customers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-customer-management.md` → `raw/stripe-customer-management-2026-12-29.md`.

**For Provide a customer portal to your customers, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard for no-code setup or the API for custom integration and configurations. When using Connect, configure the customer portal for the platform account. Customers can manage billing details, payment methods, invoices and eligible subscriptions. New sessions expire after 5 minutes unless used within that window, then expire within 1 hour of the most recent activity (2026-12-29, lines 9–21 and 41–49). Multiple products, usage-based billing, Trial Offers API offers, invoices sent for collection and unsupported payment methods allow cancellation only. Legacy free trials permit updates. When customers modify a `trialing` subscription in the portal, the trial ends and an invoice is created for immediate payment by default unless `features.subscription_update.trial_update_behavior` is set to `continue_trial`. Scheduled updates block subscription updates and must be removed before cancellation if they disable it. Customers can remove a scheduled update in the portal if the configuration allows end-of-period updates (lines 57–66). In the redesigned portal, customers who can pay an outstanding invoice in the portal cannot cancel, update or reactivate a `past_due` or `unpaid` subscription from its details page. Cancellation remains possible if the portal cannot offer a payment method or through a `subscription_cancel` deep link without payment. You cannot configure this behavior and can cancel for the customer through the Dashboard or API (line 64). Each configuration allows up to 10 plan-switching products and cannot offer multiple Prices sharing `product` and `recurring.interval` together. Iframes are prohibited (lines 67–72). Check method-specific access, including the WeChat Pay recurring payments private preview (lines 76 and 116).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe listed trial offers as cancel-only despite describing customer modifications to `trialing` subscriptions, barred cancellation and updates with a scheduled update and said Prices with matching products and intervals could not be defined (lines 72–86). On 2026-12-29, only Trial Offers API offers carry that trial restriction. Legacy free trials permit updates. Scheduled updates still block subscription updates, but removal before cancellation is required if the scheduled update disables cancellation. Customers can remove it in the portal if the configuration allows end-of-period updates (lines 57–63). December adds a fixed restriction on details-page cancellation, updates and reactivation for `past_due` or `unpaid` subscriptions while customers can pay the outstanding invoice in the redesigned portal. Customers can still cancel if the portal cannot offer a payment method or through a `subscription_cancel` deep link without paying. The Dashboard and API allow cancellation on their behalf (line 64). December scopes the 10-product ceiling to one configuration and permits creating Prices with matching `product` and `recurring.interval` values in Stripe while barring their joint offer in one configuration. It drops November’s statement about payment-method section visibility with an unsupported default method without establishing the opposite behavior (November lines 81–87, December lines 67–72). December explicitly requires WeChat Pay recurring payments private preview access (November lines 149–152, December lines 76 and 116). Both captures retain Dashboard and API setup, portal configuration for the Connect platform account, session expiry, immediate versus end-of-period change handling and the `continue_trial` option for customer modifications in the portal (November lines 17–21, 63–64 and 79–80, December lines 17–21, 48–49 and 65–66).

Approved in the independent source review.

## S2894 · Integrate the customer portal with the API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-customer-management-integrate-customer-portal.md` → `raw/stripe-customer-management-integrate-customer-portal-2026-12-29.md`.

**For Integrate the customer portal with the API, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 Stripe guide directs you to configure customer self-service on the platform for Connect, with a product catalog for plan or quantity changes but none required for invoicing alone. Test in a sandbox with Dashboard edit permissions and configure live mode and its webhooks separately (lines 11–31, 45–55, 144–154). Authenticate the customer before posting to `/v1/billing_portal/sessions` with `customer_account` for a customer-configured Accounts v2 Account or `customer` for a Customers v1 Customer, then redirect to the temporary URL. Accounts v2 preview users must specify a preview version (lines 74–114). Optional browser binding defaults to off and affects only new sessions using the updated configuration. A browser switch may require a fresh session (lines 57–72). Use `customer.subscription.updated` to adjust access for price or quantity changes. A portal upgrade or downgrade ends a trial on the price switch by default unless `features.subscription_update.trial_update_behavior` is `continue_trial`. Revoke access on `customer.subscription.deleted`, suspend on actual `customer.subscription.paused` and restore on `customer.subscription.resumed`. Never use the billing email as a login credential (lines 128–136).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide required `return_url` when no Dashboard default existed and described immediate trial termination on a portal upgrade or downgrade to a new price (lines 69, 111–113). The 2026-12-29 guide describes `return_url` as an override and leaves the no-default case unspecified. It clarifies that immediate trial termination is the default and documents `features.subscription_update.trial_update_behavior=continue_trial` to keep the trial active (lines 86, 128). It also adds recommended, opt-in browser binding for new sessions using the updated configuration, with `2026-12-16.endive` in the example (lines 57–72). Accounts v2 general availability expands in the wording from Connect to Connect and Global Payouts. Both captures describe other users as in public preview and require preview participants to specify a preview version (2026-11-07 line 75 and 2026-12-29 line 92). Both retain authentication before session creation, temporary redirects and separate live and sandbox configurations (2026-11-07 lines 59–71, 141 and 2026-12-29 lines 76–88, 154).

Approved in the independent source review.

## S2657 · Design an advanced Connect integration using the Accounts v1 API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-transfers.md` → `wiki/sources/source-stripe-connect-design-an-integration.md` → `raw/stripe-connect-design-an-integration-2026-12-29.md`.

**For Design an advanced Connect integration using the Accounts v1 API, what is the concrete task and what limits, prerequisites or decision points affect it?**

Existing Accounts v1 Connect platforms use the guide to plan onboarding, Dashboard access, charges, fees, payouts and loss responsibility. New Connect users are directed to Accounts v2. Before starting in a sandbox, create a Stripe account or sign in and onboard the platform to Connect. Selections only change the displayed steps, and prompt generation supports only Stripe-hosted Dashboard and hosted onboarding (December 29, 2026, lines 9–19 and 296–300). Changing Dashboard type requires a new `Account`. Destination charges require the same region unless the platform qualifies for Connect cross-border payouts or sets the connected account as settlement merchant with `on_behalf_of`. Separate charges and transfers retain only the eligibility exception and require enough available platform funds. Disallowed transfers error. Stripe liability requires embedded onboarding, account management and the notification banner (lines 124–128, 152–164 and 282–286).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Accounts v1 destination charges, November 7, 2026 listed only Connect cross-border payout eligibility as an exception to the same-region rule. December 29, 2026 also permits setting the connected account as settlement merchant with `on_behalf_of`. Both captures retain only the eligibility exception for separate charges and transfers and warn that disallowed transfers return an error (both dates, lines 154 and 164). November 7 required `2026-10-28.preview` in the SDK when creating connected accounts with Express Dashboard access and Stripe negative balance liability, including overriding the generated generally available version (lines 282–286). December 29 omits that warning without establishing a new version or release status. Both still require embedded onboarding, account management and the notification banner when Stripe bears liability (November 7, lines 294–298, December 29, lines 280–286).

Approved in the independent source review.

## S2802 · Capital promotion component

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-capital-financing-promotion.md` → `raw/stripe-connect-supported-embedded-components-capital-financing-promotion-2026-12-29.md`.

**For Capital promotion component, what is the concrete task and what limits, prerequisites or decision points affect it?**

Embed `capital-financing-promotion` so eligible connected accounts can review an offer and apply within the platform. Stripe’s December 29, 2026 guide lists the US, GB, FR, DE, AU and CA for display. Before activation, the platform must enable automatic offers and submit its integration to Stripe for review (lines 7–21). Use beta server SDKs and preview client libraries. Both Account Sessions v1 and v2 require enabling `capital_financing_promotion` for the connected account. For v2, also request private-preview access (lines 24–58, 60–103). After submission or during review the promotion is blank. Use the financing component for status. Active financing without a refill returns `null`, while a refill displays an offer (lines 138–146). For a custom dialog, enable both promotion and application, disable nesting and attach submission and step callbacks to the standalone application. Use step changes only for analytics (lines 148–150, 189–191, 228–234). Submit a capture of a `delivered` sandbox offer in the platform UI. Live use requires Stripe and its financial partners to approve all customer-facing Capital content (lines 240–246).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 Stripe showed `/v1/account_sessions` with `2026-10-28.preview` and `embedded_connect_beta=v2` (lines 60–70). On December 29, 2026 the v1 example retains that flag and moves to `2026-12-16.preview`. Stripe also documents a private-preview v2 option requiring an access request. Its `/v2/core/account_sessions` JSON example uses `2026-12-16.preview`, although the linked API reference selects `2026-11-18.preview`. Both examples enable `capital_financing_promotion` for the connected account (lines 60–92). The step example changes from `business_type` to the already listed `business_details`. Step changes remain analytics-only, and live use still requires approval of customer-facing Capital content by Stripe and its financial partners (November lines 177–188, 206–224 and December lines 199–210, 228–246).

Approved in the independent source review.

## S4208 · Card payments without bank authentication

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payments-without-auth.md` → `raw/stripe-payments-without-card-authentication-2026-12-29.md`.

**For Card payments without bank authentication, what is the concrete task and what limits, prerequisites or decision points affect it?**

For businesses accepting only US and Canadian cards, collect card details with Elements over HTTPS and send the PaymentMethod ID to the server. Decide the amount there and create the PaymentIntent with `allowed_payment_method_types[]=card`, `confirm=true` and `error_on_requires_action=true`. The flag cannot be used with Dashboard-managed payment methods. Check for `succeeded` before fulfillment. If the bank requires authentication, the payment fails and the customer needs to provide another payment method. Choose Stripe’s global integration to handle authentication requests (December 29, 2026, lines 9–31, 61–67, 93, 160–164, 197, 290–320 and 335–354).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the confirmation example omitted a payment method restriction (lines 303–321). On December 29, 2026, Stripe explicitly instructs readers to set `allowed_payment_method_types[]=card` because `error_on_requires_action` cannot be used with Dashboard-managed payment methods (lines 303–316). The success example now shows `latest_charge` in place of a `charges` list. Both captures limit the flow to US and Canadian cards, identify success by `succeeded` and show an authentication-required decline leaving the PaymentIntent in `requires_payment_method` (November lines 9–15, 325–348 and 351–366, December lines 9–15, 320–332 and 335–350).

Approved in the independent source review.

## S4202 · Wallets

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-wallets.md` → `raw/stripe-payments-wallets-2026-12-29.md`.

**For Wallets, what is the concrete task and what limits, prerequisites or decision points affect it?**

Before enabling a Stripe wallet, check country, device, online or in-person use, refund and dispute handling, and the product and API tables. For subscriptions, verify token or billing agreement creation, merchant-initiated charges where applicable, continuity after card changes, retries and dunning. The December 29, 2026 waitlist accepts requests for one-time GCash payments in the Philippines and one-time or recurring MoMo payments in Vietnam. GCash requires a redirect and excludes Checkout subscription and setup modes, SetupIntents, manual capture and `setup_future_usage`. Vipps Invoicing requires `send_invoice`. WeChat Pay in the Mobile Payment Element requires a private preview request through Stripe Support and covers only one-time Android mobile web payments (lines 16–35, 37–52, 84–90, 103–106, 112–118).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 grouped GCash and MoMo under one invitation for one-time and recurring payments. December 29, 2026 specifies one-time GCash payments in the Philippines and one-time and recurring MoMo payments in Vietnam, retains the email request process and adds private preview GCash rows. December also directs readers to request preview access on the TrueMoney page for Thailand and the Touch 'n Go page for Malaysia. US businesses seeking PromptPay for customers in Thailand should contact their Stripe representative (November lines 16–30, 79–100, 106–127, December lines 16–35, 90, 118). Vipps Invoicing moved from unsupported to `send_invoice` only, while Subscriptions remain unsupported. WeChat Pay in the Mobile Payment Element moved from unsupported to private preview for one-time Android mobile web payments through a Stripe Support request. The Terminal row loses its Japan exclusion, which leaves Japanese availability unverified. Both wallets retain their prior API capabilities (November lines 97–100, 124–125, December lines 103–106, 131–132).

Approved in the independent source review.

## S4209 · Zip payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-zip.md` → `raw/stripe-payments-zip-2026-12-29.md`.

**For Zip payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a single-use domestic Zip purchase in Australia or the US, check the business country's category restrictions and the applicable AUD or USD plan. Activation is immediate subject to review. Australian Zip Pay has conflicting minimums of AUD 0.50 and AUD 1 and a maximum of AUD 1,000. Zip Money spans AUD 1,000–50,000 subject to approval and retailer availability. Credit limits above AUD 5,000 or interest-free periods longer than three months require retailer qualification. US Pay in 4 spans USD 35–1,500 (December 29, 2026 lines 9–27, 123–144). Stripe recommends Checkout Sessions. Subscription and setup modes, manual capture and off-session payments are unsupported (lines 155–169, 240–257). You must use and display Zip’s branding according to the applicable country's guidance (December 29, 2026 lines 259–264). Enable Zip in Stripe's payment method settings for Stripe front-end products or list it manually if required. After the customer authorizes a plan on Zip and returns, display the result Stripe reports (lines 268–282, 288–292).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 called Zip access provisional and explicitly listed merchant and Connect platform or marketplace accounts (lines 11–21). December 29, 2026 calls activation immediate subject to review and drops the account-type row (lines 11–20). Domestic coverage and plan ranges are unchanged, including the unresolved AUD 0.50 versus AUD 1 Zip Pay minimum (November lines 124–145, December lines 123–144). Both guides list Connect as supported, exclude off-session payments and Checkout subscription and setup modes, and require country-specific Zip branding. December adds a private preview label to the unsupported off-session entry and names subscriptions under Billing (November lines 241–263, December lines 240–264).

Approved in the independent source review.

## S4204 · WeChat Pay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-wechat-pay.md` → `raw/stripe-payments-wechat-pay-2026-12-29.md`.

**For WeChat Pay payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept single-use WeChat Pay payments, check that your B2C business is in one of Stripe’s 22 listed account countries, serves customers in CN and uses a currency mapped to the account country. The minimum is USD 0.50 and customers see CNY. Activation is immediate subject to review. Provide an accessible, accurate website that meets both providers’ business rules and Stripe’s activation requirements. Standard online goods generally need a cart or checkout, while sales requiring a quote, consultation, customization, eligibility review, contract or invoice can use a working purchase inquiry with a clear route to payment. Social media sites need meaningful offering details and a working payment link (December 29, 2026 lines 9–94, 96–131). Enable the method in Stripe’s payment method settings for Stripe front-end products or configure it manually. The Mobile Payment Element requires Android and mobile web private-preview access through Stripe Support. Checkout excludes subscription and setup modes. Desktop QR authorization expires two hours after request creation and requires a new attempt on expiry. For custom or native integrations, wait for server confirmation that the `PaymentIntent` succeeded before showing success (lines 183–199, 235–262, 268–288, 310–322).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 required prices and working checkout on an operational website and said a social profile alone was insufficient (lines 18–30). December 29, 2026 generally recommends a cart or checkout for standard online goods, permits a functional inquiry-to-purchase path for offerings requiring a quote or similar preliminary step, and allows social media sites only with clear, meaningful offering details and a working payment link (lines 21–90). December adds the H5 browser-to-WeChat private preview and directs Android Mobile Payment Element users to request access through Stripe Support. November explicitly excluded Terminal in Japan, while December omits that qualification without establishing availability there (November lines 118–181, December lines 183–266). Both retain the 22 account countries, CN customer location, USD 0.50 minimum, country-specific currencies, off-session-only recurring private preview, Checkout setup and subscription exclusions, and two-hour desktop QR authorization window from request creation (November lines 36–71, 118–133, 171–177, 201–203, December lines 96–131, 201–217, 245–262, 286–288).

Approved in the independent source review.

## S3740 · Billie payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-billie.md` → `raw/stripe-payments-billie-2026-12-29.md`.

**For Billie payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To offer Billie for a domestic B2B purchase, check the merchant and customer countries, business category and currency. Prohibited MCCs are ineligible and restricted categories require additional information at account creation. The minimum is 0.01 EUR and maximums are 25,000 EUR or GBP and 250,000 NOK, DKK or SEK. No CHF maximum is stated. Activation is immediate subject to review (2026-12-29 lines 13–27, 45–68). Enable Billie in Stripe payment method settings for Stripe front ends or configure it explicitly for a manual list. Connect requires active `billie_payments` on the platform and each participating connected account. Billing subscriptions require `send_invoice`, and recurring payments and Checkout subscription or setup mode are unsupported. Wait for Stripe’s success or failure notification after the customer returns (lines 70–71, 155–187, 215–229).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe called access instant provisional, left maximums dependent on country and currency, and listed Billing and Invoicing with an unassigned `send_invoice` footnote (lines 13–16, 54–67, 154–176). On 2026-12-29, it describes immediate activation subject to review, specifies maximums of 25,000 EUR or GBP and 250,000 NOK, DKK or SEK, and explicitly limits Billing subscriptions to `send_invoice`. CHF remains listed without a numeric maximum. Off-session payments gained a private preview label but remain unsupported (lines 13–16, 53–68, 155–179). Both captures retain the 0.01 EUR minimum, domestic-only B2B scope and exclusions for recurring payments and Checkout subscription and setup modes (2026-11-07 lines 21–23, 54–70, 175–176 and 2026-12-29 lines 21–22, 53–71, 178–179).

Approved in the independent source review.

## S4157 · Satispay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-satispay.md` → `raw/stripe-payments-satispay-2026-12-29.md`.

**For Satispay payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept Satispay through Stripe front ends, enable it in payment method settings. For integrations that manually list methods, configure Satispay as accepted. Check the 37 listed business locations and prohibited MCCs. Activation is immediate subject to review, and eligibility is B2C only for customers in Italy paying EUR 0.50 to EUR 999,999.99. The customer follows a redirect and approves payment in the Satispay app. Saving the method requires customer authorization, and off-session payments are private preview (December 29, 2026 lines 12, 18–61, 75–83, 163–181, 193–203, 210–230 and 240–244).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 listed Billing and off-session payments without a preview qualifier. December 29 explicitly lists Subscriptions under Billing and marks off-session payments private preview. Both list recurring payments, Invoicing and Customer Portal (November lines 84, 194–208, December lines 83, 193–209). December replaces instant provisional access with immediate activation subject to review and omits November’s explicit account-type and domestic coverage entries. Both retain the same business locations, B2C restriction, Italian customer market, EUR 0.50 to EUR 999,999.99 range and cross-border support. The omissions do not establish withdrawal of support (November lines 12, 19–21, 76–82, December lines 12, 19–20, 75–81).

Approved in the independent source review.

## S4133 · PayPay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-paypay.md` → `raw/stripe-payments-paypay-2026-12-29.md`.

**For PayPay payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept single-use PayPay payments from customers in Japan, a Japan-based B2C business needs approval. B2B and cross-border payments are excluded. The amount must be 50 to 1,000,000 JPY. Check PayPay’s prohibitions and website requirements, including a complete Specified Commercial Transactions Act disclosure. PayPay reviews every business and may decline it (December 29, 2026 lines 11–14, 18–52, 62–68). Enable PayPay in Stripe’s Dashboard for front-end products or configure it manually. Recurring payments, manual capture and Connect are marked unsupported. The customer authorizes each payment with PayPay, and Stripe immediately confirms success or failure. PayPay authorization expires five minutes after redirect, while Stripe expires the attempt one hour after creation (lines 69–87, 135–152, 164–172, 180–184).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 Stripe listed instant provisional access for Japanese B2B and B2C merchants and required a complete Specific Conditions of Transaction Acceptance page (lines 11–12, 18–29). On December 29, 2026 it requires approval, excludes B2B, specifies a complete Specified Commercial Transactions Act disclosure and adds PayPay’s prohibited categories and discretionary review of every business (lines 11–12, 18–41). Both captures retain domestic payments of 50 to 1,000,000 JPY, five minutes from redirect for PayPay authorization and one hour from attempt creation for Stripe expiry (November lines 50–59, December lines 62–71). December omits the account-type row but still excludes Connect. Off-session payments remain marked unsupported with a new private-preview label (November lines 18–21, 125–132, December lines 18–22, 135–152).

Approved in the independent source review.

## S4795 · Manage fraud

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-fraud-guide.md` → `raw/stripe-treasury-connect-fraud-guide-2026-12-29.md`.

**For Manage fraud, what is the concrete task and what limits, prerequisites or decision points affect it?**

Platforms responsible for connected account fraud risk and Treasury and Issuing losses must operate their own prevention programs. Stripe’s automatic controls require no rules and leave loss liability unchanged. Stripe can block or hold a risky inbound transfer and restrict `inbound_transfers`, with additional capability restrictions possible in rare cases of serious suspected fraud (December 29, 2026, L9–L19, L25–L31). Consider limiting outflows until return risk is acceptable because a bank return after funds are spent or withdrawn can leave a negative balance and expose the platform to loss (L47–L64). With optional paid Radar for platforms under private preview, use review for uncertain signals or pause outflows across all connected account balances for stronger evidence of loss risk (L110–L132).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described blocking a risky inbound transfer. On December 29, 2026, it explicitly described blocking or holding it. Both captures retained the `inbound_transfers` restriction and the possibility of further capability restrictions in rare cases of serious suspected fraud (both L31). Four private-preview Radar example headings now refer to inbound transactions, while the rule expressions and thresholds stayed the same, including more than five unauthorized returns in a day and an amount above USD 10,000 on an account less than two days old (both L110–L125, L136–L171). The wording changes do not establish a rollout or expanded rule coverage.

Approved in the independent source review.

## S4891 · Stripe Tax for BigCommerce

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-app-integrations.md` → `wiki/sources/source-stripe-use-stripe-apps-bigcommerce.md` → `raw/stripe-use-stripe-apps-bigcommerce-2026-12-29.md`.

**For Stripe Tax for BigCommerce, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to configure Stripe Tax to calculate and collect sales tax, VAT and GST in BigCommerce while keeping the existing payment processor. Only admins can install the app. Prepare the Stripe account for Stripe Apps and click **Connect Stripe** within 10 minutes of installation (L9, L19–L23). Configure registrations, test the connection and target only supported countries where you’re registered and want to collect tax. Handle unsupported jurisdictions separately without using fallback tax as a substitute (L27–L34, L42–L56). Enable order submission if you rely on BigCommerce to report completed orders, including orders created through the `BigCommerce Orders V2 API`. Leave it off if an ERP already reports the same orders to Stripe Tax. Stripe Tax can still calculate tax with submission off. Enabling submission doesn’t assign Stripe as the tax provider or automatically submit earlier orders, and BigCommerce doesn’t submit orders without a provider (L60–L70). Remove third-party tax providers from the Stripe account and don’t run another tax provider on the same store (L174).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Stripe Tax for BigCommerce guide told merchants to enable order submission and described testing before switching to live (L52–L54, L129–L148). On December 29, 2026, it explicitly allowed merchants to keep their payment processor, explained that Stripe Tax can still calculate tax without BigCommerce submitting orders for recording and advised leaving submission off when an ERP already reports the same orders to Stripe Tax (L9, L60–L62). It also clarified that zero-tax orders can be recorded, switching modes changes the store’s single Stripe connection, and monitoring and threshold notifications require live mode (L72–L74, L159–L170). Both captures required admin installation and clicking **Connect Stripe** within 10 minutes of installation, and limited targeting to supported countries where merchants want to collect tax and are registered (November 7 L15–L19, L46–L50, December 29 L19–L23, L52–L56).

Approved in the independent source review.

## S4192 · UPI payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-upi.md` → `raw/stripe-payments-upi-2026-12-29.md`.

**For UPI payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept UPI from customers in India, check Stripe’s 35 listed business locations and the merchant category table. Prohibited codes are ineligible and restricted codes require extra information at account creation. Enable UPI in Dashboard payment method settings for Stripe front ends or follow the manual integration guide. The December 29, 2026 guide lists INR 1–100,000 per payment and excludes manual capture (lines 24–31, 33–278, 420–424). Customers scan a desktop QR code or switch apps on mobile and have 5 minutes to approve by PIN. Expiry triggers `payment_intent.payment_failed` (lines 392–408). One-time and customer-present saved-method payments confirm immediately. Off-session payments are in private preview and, like recurring payments, confirm asynchronously. AutoPay requires buyer authorization in the app, caps each automatic charge at INR 15,000 within mandate terms and requires Stripe or its partner to send notice and wait at least 24 hours before attempting a subsequent charge. Detaching the PaymentMethod does not revoke the mandate. The buyer can cancel it in the app (lines 13–20, 345–363, 375–380).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe said that once a bank or payment service provider accepted a UPI return request, the business could not contest it and Stripe immediately removed funds (lines 118–120). On December 29, 2026, Stripe describes full disputes only. Customers have 90 calendar days from purchase to file through their bank. Stripe withholds funds at opening. The business can accept the loss or submit evidence once within 7 calendar days of dispute creation, without later additions. The bank decides within 30 calendar days of creation. Stripe returns funds if the business wins and makes the debit permanent if the customer wins (lines 286–289, 309–343). December also specifies asynchronous off-session and recurring confirmation, private preview for off-session payments and a wait of at least 24 hours after pre-debit notice before a subsequent AutoPay attempt (November lines 13, 25–27, December lines 20, 355, 375–380). Both captures retain India customer location, INR 1–100,000 payments, the INR 15,000 recurring limit, app authorization and no manual capture. December specifies the recurring limit per automatic charge (November lines 9–23, 53–55, 122–124, December lines 9–13, 255–262, 274–278).

Approved in the independent source review.

## S1114 · How to incorporate your company

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas-signup.md` → `raw/stripe-atlas-signup-2026-12-29.md`.

**For How to incorporate your company, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 Stripe Atlas guide covers forming a Delaware C corporation, C corporation subsidiary or LLC. Submit company, founder, ownership and officer details, including the existing parent’s legal name, country and tax ID for a subsidiary. Review documents before execution and consider counsel if you want to exclude company-related prior inventions. Atlas applies signatures in sequence and estimates 1–2 business days for Delaware formation. A subsidiary must issue shares to its parent after incorporation (lines 15–25, 35–43, 51–65). Stripe Payments requires separate review and a US phone number. Before the EIN, the guide lists cards, Apple Pay, Google Pay and Link, with payouts up to 100,000 USD after the first payout waiting period (lines 47, 69–73). The EIN section estimates 5–7 business days after incorporation if the submitting founder has a US SSN, US address and US phone number, or 10–45 business days if that founder lacks an SSN. The payments section separately describes IRS processing using a US company address, US company phone number and US SSN (lines 75–81).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the Stripe Atlas guide described assigning relevant prior inventions and accepting only US cards before the EIN. On 2026-12-29, it clarified that unrelated IP stays outside the assignment and listed cards, Apple Pay, Google Pay and Link before the EIN. Both captures require a US phone number for activation and limit pre-EIN payouts to 100,000 USD after the first payout waiting period, with separate Stripe product review (2026-11-07 lines 22, 62, 84–88, 2026-12-29 lines 22, 47, 69–73). The EIN estimate after incorporation rose from 1–3 to 5–7 business days for a submitting founder with a US SSN, US address and US phone number, and from 5–35 to 10–45 business days for one without an SSN. Both payments sections give the corresponding shorter IRS processing estimate for applicants providing a US company address, US company phone number and US SSN. They describe the longer range as possible “if you don’t submit any of these three pieces of information” (2026-11-07 lines 90, 96, 2026-12-29 lines 75, 81).

Approved in the independent source review.

## S4793 · Create a multi-currency Financial Account

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion.md` → `raw/stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion-2026-12-29.md`.

**For Create a multi-currency Financial Account, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the 2026-12-29 Stripe Treasury for platforms example, a Connect platform uses a Treasury-enabled sandbox, its test keys and `2026-06-24.preview` to set up a US wholesaler’s account. The guide lists EUR, GBP and USD for Australia, the UK, the US and Eurozone countries, plus AUD for Australia. The connected account can hold only currencies the platform also holds (L9–43). The platform creates the connected account with `merchant` and `money_manager` configurations and requests their associated capabilities (L36–38, L54–106). After onboarding, it checks `v2.core.account[configuration.money_manager].capability_status_updated` to confirm that the `money_manager` capabilities are active, then creates v2 storage using the wholesaler’s account ID in `Stripe-Context` (L125–169). It simulates GBP funding through a financial address. `v2.money_management.received_credit.succeeded` signals that Stripe received the funds and `v2.money_management.received_credit.available` signals that the funds are available in the financial account (L205–216, L236–254). The v1 quote locks no rate. The v2 conversion prices GBP to EUR independently at execution. Stripe charges the platform’s financial account for FX fees, which the platform can recover by `OutboundPayment` from the wholesaler. The platform checks available EUR before following the separate supplier payout guide (L258–267, L296–316, L342–368, L414–424).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 Stripe Treasury for platforms sandbox guide listed Australia, the UK and the US and used `v2.money_management.received_credit.created` to identify the start of money movement (L11–19, L235–253). The 2026-12-29 guide added Eurozone countries for EUR, GBP and USD. It directs platforms to `v2.money_management.received_credit.succeeded` to learn when Stripe has received the funds and `v2.money_management.received_credit.available` to learn when the funds are available in the financial account (L11–20, L236–254). Both captures used `2026-06-24.preview`, limited connected accounts to currencies the platform holds and showed an unlocked indicative FX quote with a potentially different conversion rate at execution. December clarified that the conversion does not reference the quote (2026-11-07 L29–42, L257–266, L295–315, 2026-12-29 L30–43, L258–267, L296–316).

Approved in the independent source review.

## S4178 · Swish payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-swish.md` → `raw/stripe-payments-swish-2026-12-29.md`.

**For Swish payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a single-use Swish payment, check your business location, category and account eligibility in Dashboard. Prohibited MCCs cannot use Swish, and restricted MCCs require additional information at account creation. Stripe describes immediate activation subject to review and retains an email access request. The customer must be in Sweden, the payment must be B2C and the amount must be 3.00–150,000.00 SEK (2026-12-29 lines 9–31, 36–109). Enable Swish in payment method settings for Stripe front-end products or configure it manually if you list methods yourself. Recurring payments and manual capture are unsupported. The customer authorizes with Swedish BankID through a mobile redirect or desktop QR code within three minutes. Check for `succeeded` on the PaymentIntent. Expiry returns it to `requires_payment_method` (lines 111–125, 209–235, 253–257).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe called access provisional and explicitly listed merchant and Connect accounts and domestic and cross-border payments. On 2026-12-29, it describes immediate activation subject to review, omits the account-type row and names cross-border support. Both retain the email request, Connect, Swedish B2C customers and the 3.00–150,000.00 SEK limits (November lines 14–39, 80–94, 185–193, December lines 14–38, 79–93, 193–201). December adds instructions to verify refund webhook signatures and optionally allowlist Stripe IP addresses. Both describe `refund.updated` or `refund.failed` as final-status notifications and require another refund method if the Refund object's `status` is `failed` (November lines 141–149, December lines 140–153). December explicitly excludes Payment Method Messaging Element, off-session payments labeled private preview and Billing subscriptions. Both exclude Checkout subscription and setup modes and retain the three-minute authorization window (November lines 159–183, 227, December lines 159–191, 235).

Approved in the independent source review.

## S4840 · Money movement timelines

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-money-movement.md` → `wiki/sources/source-stripe-treasury-connect-money-movement-timelines.md` → `raw/stripe-treasury-connect-money-movement-timelines-2026-12-29.md`.

**For Money movement timelines, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 Treasury for platforms guide to estimate arrival by transaction type, network and cutoff. For a manual payout to a financial account, wait for settlement in `available`, then use `POST /v1/payouts` with `payout_method` set to the financial account ID. The guide describes immediate arrival and excludes `method=instant` (L143–L147). Outbound `sepa_instant` requests up to 100,000 EUR processed before cutoff reach the bank within seconds (L11–L18). Direct FedACH requires separate private-preview access, and its tracking times can precede Federal Reserve settlement (L38–L39, L67–L77, L89–L91). Use standard ACH above 1,000,000 USD per transaction because Stripe rejects larger same-day requests and operators move suspected evasion to next-day settlement (L155–L161).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe documented T+1 standard manual payouts to financial accounts from settled `available` funds and instant manual payouts within an hour from `instant_available` for platforms granted faster payouts (L139–L143). On December 29, 2026, it retained the settlement requirement for manual payouts, described immediate arrival using `POST /v1/payouts` with the financial account ID in `payout_method`, and explicitly excluded `method=instant` for that destination (L143–L147). December also added pre-cutoff outbound `sepa_instant` timing for amounts up to 100,000 EUR, listed UK FPS and Eurozone SEPA separately, and replaced US `bank_accounts.wire` with `bank_accounts.fedwire` while retaining the typical one-business-day wire estimate (November L15–L17, L23–L28, December L15–L18, L24–L32). Automatic payouts remained T+2 for cards and slower for ACH, with T+1 from transaction time across payment types for connected accounts after platform risk approval (November L133–L137, December L137–L141).

Approved in the independent source review.

## S4122 · PayNow payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-paynow.md` → `raw/stripe-payments-paynow-2026-12-29.md`.

**For PayNow payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For domestic Singapore PayNow payments of SGD 0.50 to SGD 200,000.00, enable PayNow in Stripe’s payment method settings or configure it manually. Activation is immediate subject to review. Check Stripe’s category restrictions and PayNow’s prohibited MCCs 5172, 5541, 5542 and 5983 (December 29, 2026 lines 11–14, 24–61, 219–223). Customers must authorize the single-use QR in a participating app within 1 hour. After expiry, use a webhook to return them to the payment page for a new session, `PaymentIntent` and QR (lines 173–209). Billing invoices and subscriptions require `send_invoice` and customer authorization each time. Checkout excludes subscription and setup modes. Terminal requires manual listing and is in public preview (lines 141–161).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe excluded Radar for PayNow and said Connect charge type determined which merchant name appeared in the app (lines 120, 161, 203–207). On December 29, 2026, Stripe lists Radar with features depending on the plan. Charge type still determines the merchant of record, but the bank or app may display neither the platform’s nor the connected account’s name. The guide describes Stripe’s Singapore name as the default and says `PaymentIntent.statement_descriptor` cannot customize the individual payment’s payee name (lines 137–142, 171, 213–217). Both captures exclude Checkout subscription and setup modes and require `send_invoice` for Billing invoices and subscriptions. December makes explicit that customers authorize each invoice themselves (November lines 131–145, December lines 141–155).

Approved in the independent source review.

## S4084 · Pay by Bank payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-pay-by-bank.md` → `raw/stripe-payments-pay-by-bank-2026-12-29.md`.

**For Pay by Bank payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To offer Stripe Pay by Bank, check that your Stripe account is in a listed business location and the customer’s bank supports the account in the country where it is held. Enable Pay by Bank in Dashboard Payment methods for Stripe’s front-end products. UK accounts pay in GBP and Finnish and Irish accounts in EUR. Belgian, French and German accounts require private-preview access and pay in EUR. The default range is £0.50–£10,000 for GBP payments. Contact Stripe support above that amount. Manual capture is unsupported. Bank authorization can still end in `payment_method_provider_timeout` if funds miss the settlement window. For recurring payments, sign in to request the separate preview pairing an initial Pay by Bank payment with a Bacs Direct Debit mandate. Its Checkout listing does not explicitly override the general Checkout subscription-mode exclusion (2026-12-29 lines 9–27, 53–55, 63–119, 133–135, 241–248, 262–281).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe listed 35 business locations and described Pay by Bank Recurring for Elements and the `Payment Intents API` (lines 65–103, 266–277). On 2026-12-29, Stripe added Hong Kong and Japan as business locations and also listed Checkout, Invoicing, Subscriptions, Payment Links and the `Setup Intents API` for the recurring private preview (lines 65–105, 268–281). Both guides require a preview access request and pair the initial payment with a Bacs Direct Debit mandate for later payments. The customer bank countries, GBP and EUR rules, £0.50–£10,000 default GBP range and general exclusions for Checkout subscription mode and Express Checkout Element stayed unchanged (2026-11-07 lines 13–27, 105–117, 266–277 and 2026-12-29 lines 13–27, 107–119, 268–281). The December preview lists Checkout and Subscriptions separately without explicitly enabling Checkout subscription mode.

Approved in the independent source review.

## S2715 · Handle refunds and disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-transfers.md` → `wiki/sources/source-stripe-connect-marketplace-tasks-refunds-disputes.md` → `raw/stripe-connect-marketplace-tasks-refunds-disputes-2026-12-29.md`.

**For Handle refunds and disputes, what is the concrete task and what limits, prerequisites or decision points affect it?**

For destination charges and separate charges and transfers, the platform bears refunds, disputed amounts and fees regardless of `on_behalf_of`. If platform funds are insufficient, card refunds go `pending` and reach `succeeded` after funding and processing. Other refunds fail. If a dispute or refund makes a connected account’s balance negative, Stripe holds a reserve on the platform’s available balance and automatically attempts to debit the connected account’s external account when `payments.debit_negative_balances=true` and that external account is in a supported country (2026-12-29, lines 22–24, 119). Listen for `charge.dispute.created` and meet evidence deadlines. The platform can reverse the transfer immediately if it accepts the dispute. If it challenges the dispute, wait for the outcome and reverse only on a loss. Early reversal risks repayment failure after a win (lines 38, 63–82). For destination refunds, request `reverse_transfer=true` for full or proportional reversal. For separate charges, reverse transfers separately or reduce later transfers. Application fees are retained by default and can be refunded proportionally with `refund_application_fee=true` (lines 94–107, 125–135).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe’s marketplace guide left reserve ownership unclear, named US or Canadian accounts for negative-balance debit attempts, pointed evidence collection to Issuing Dispute Create and described insufficient platform funds as making refunds `pending` then `successful` (lines 24, 63, 119). On 2026-12-29, Stripe specifies a reserve on the platform’s available balance when a refund or dispute makes a connected account’s balance negative. With `payments.debit_negative_balances=true`, Stripe automatically attempts to debit the connected account’s external account if it is in a supported country. The guide now points to the payments Disputes API’s update `evidence` parameter. For destination charges and separate charges and transfers, insufficient platform funds leave card refunds `pending` until processed as `succeeded`, while non-card refunds fail (lines 24, 63, 119). Both captures retain platform liability, immediate reversal as an option on acceptance and instructions to wait for the outcome and reverse only on a loss when challenging (lines 22, 30, 74–82).

Approved in the independent source review.

## S3605 · Restricted API keys

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-keys.md` → `wiki/sources/source-stripe-keys-restricted-api-keys.md` → `raw/stripe-keys-restricted-api-keys-2026-12-29.md`.

**For Restricted API keys, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s **Create secret key** flow and choose a template or custom permissions to limit a server-side key to the resources its service needs. Full access creates an unrestricted key. Review template or cloned permissions. If using Connect, you can also select permissions for connected-account access. Complete two-factor verification and save the unrecoverable key value. Isolate elevated-risk access and check whether identity-data permissions require an IP allowlist and an exclusive key (December 29, 2026, lines 17–23, 39–50, 120–132, 171–173). For migration, start with custom permissions set to **None** in a sandbox, review existing calls, test and adjust access. Accounts v2 errors may omit the missing permission, so assign read or write access per configuration used. Deploy a separate live key with the tested permissions, verify live operation and check that the old key’s logs show no further use before expiring it (lines 58–74, 84–114).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed readers to **Create restricted key**, described insufficient access as an invalid request error naming missing permissions and advised rotating or expiring the old key after sandbox confidence, with an optional delay of up to 7 days (lines 9, 35–45, 92, 104). On December 29, 2026, Stripe explains the secret-key terminology for new users, directs readers to **Create secret key** with template or custom permissions, and limits the all-**None** default to a zero-permission start. It warns that permission errors may omit specifics, adds Accounts v2 configuration and elevated-risk guidance, and calls for live verification and old-key inactivity before expiration. The revised retirement step gives no delay window (lines 9–13, 39–50, 98–102, 114, 120–132). Both captures retain sandbox testing, a separate live key with matching permissions and least privilege per service (November lines 53–59, 90, 94–100, 147–149 and December lines 58–65, 96, 104–110, 171–173).

Approved in the independent source review.

## S4794 · Multiple financial accounts and external funding

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-examples-multi-financial-accounts.md` → `raw/stripe-treasury-connect-examples-multi-financial-accounts-2026-12-29.md`.

**For Multiple financial accounts and external funding, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use a Treasury for platforms sandbox and its test keys for every request. In Stripe’s December 29, 2026 `2026-06-24.preview` example, the Connect platform creates a US restaurant’s connected account with the `merchant` and `money_manager` configurations and requests their associated capabilities, including `outbound_transfers.financial_accounts` under `money_manager` (L18–38, L40–84). The platform completes API or Stripe-hosted onboarding and listens for `v2.core.account[configuration.money_manager].capability_status_updated` to confirm activation of the connected account’s `money_manager` capabilities (L105–138). Using the restaurant’s `Stripe-Context`, it creates operations and tips USD storage accounts, creates a US bank financial address for operations and simulates an ACH credit of USD value `5000` (L140–158, L184–202, L228–239, L266–289). It initiates a same-owner transfer of USD value `1000` from operations to tips. The response is `processing` with no posting timestamp, and the listed balances do not establish final posting (L292–338, L347–385).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s Connect account creation example requested only `bank_accounts` under `configuration.money_manager.capabilities.outbound_transfers` (L40–75). On December 29, 2026, it also sets `financial_accounts.requested` to `true` under that path (L40–78). The revised context and account ID placeholders make the examples easier to follow across requests and responses. Both captures use `2026-06-24.preview` in a Treasury for platforms sandbox and show the same restaurant-owned operations-to-tips transfer of USD value `1000` using `from.financial_account` and `to.payout_method`, with status `processing` and `posted_at` null (November 7 L18–29, L139–145, L291–334, L357–374 and December 29 L18–29, L142–148, L294–337, L360–377). The example change does not establish a new API requirement or live availability.

Approved in the independent source review.

## S2945 · Query transactional data

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-transfers.md` → `wiki/sources/source-stripe-data-query-transactions.md` → `raw/stripe-data-query-transactions-2026-12-29.md`.

**For Query transactional data, what is the concrete task and what limits, prerequisites or decision points affect it?**

Build Stripe balance reports from `balance_transactions`, joining specialized tables for transaction details. Authorization creates no ledger row until capture. With `2025-03-31.basil` or later, partial capture records only the captured amount and releases the remainder without a refund. Earlier capture versions record the full authorized amount plus a refund for the remainder. Exclude `partial_capture` from customer refund counts while preserving null reasons. Only automatic bank payouts support attribution to specific ledger rows through `balance_transactions.automatic_transfer_id = transfers.id` (December 29, 2026, lines 9–20, 45–50, 159–175, 178–200).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described a full balance transaction at authorization and a refund for every partial capture. December 29, 2026 places the ledger entry at capture and limits that full-amount entry plus `partial_capture` refund to capture API versions before `2025-03-31.basil`. From that version, only the captured amount is recorded and the remainder is released without a refund. The revised refund filter also keeps null reasons (both captures, lines 159–175). December uses singular transaction types and corrects the example descriptions. Both captures show a refund query without a date cutoff, a charges-only payout query and attribution limited to automatic bank payouts (November 7, lines 13–18, 135–148, 178–203 and December 29, lines 13–18, 135–148, 178–202).

Approved in the independent source review.

## S4164 · Scalapay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-scalapay.md` → `raw/stripe-payments-scalapay-2026-12-29.md`.

**For Scalapay payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept a single-use Scalapay B2C payment, check the business location and restrictions, then enable Scalapay in Stripe payment method settings for Stripe front-end products or configure it manually. Activation is subject to review, and connected accounts need `scalapay_payments` enabled. The December 29, 2026 guide lists customers in ES, FR, IT, NL and PT and specifies EUR 5.00–4,999.99 despite the EUR 5,000 plan-table endpoint (lines 11–12, 18–61, 64–98, 209–211, 235–239). Stripe recommends full-page Checkout and Checkout Sessions and excludes recurring payments and Checkout subscription or setup modes. The customer chooses three or four installments and authorizes on Scalapay’s hosted page. Check Stripe’s immediate success or failure notification before fulfillment (lines 100–101, 177–207, 213–229).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide listed AU and SG for APAC Stripe accounts and AT, BE, DE, ES, FI, FR, IT, NL and PT for customers. The December 29, 2026 guide adds HK and JP for accounts and lists only ES, FR, IT, NL and PT for customers. It describes activation as immediate subject to review where November said “Instant provisional access.” These are documented eligibility and wording changes. Both guides retain single-use B2C payments, EUR presentment, cross-border support, three or four installments and an explicit EUR 5.00–4,999.99 transaction range despite plan tables ending at EUR 5,000 (November lines 9–12, 19–21, 43–62, 65–127 and December lines 9–12, 19–20, 42–61, 64–98). Both require `scalapay_payments` enabled for connected accounts (November line 238 and December line 211).

Approved in the independent source review.

## S3601 · Best practices for managing secret API keys

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-keys.md` → `wiki/sources/source-stripe-keys-best-practices.md` → `raw/stripe-keys-best-practices-2026-12-29.md`.

**For Best practices for managing secret API keys, what is the concrete task and what limits, prerequisites or decision points affect it?**

Protect Stripe secret API keys by keeping them on the server, storing them in a vault or using environment variables if no vault is available, and granting only the permissions each component needs. Services with stable source IP addresses can restrict secret keys to those addresses. Rotate an exposed or compromised secret key immediately even if nobody is known to have seen it. Stripe does not guarantee detection. For suspected managed-key exposure or compromise, rotate through the Dashboard or server platform and generally redeploy affected server applications unless the platform does so automatically (December 29, 2026, lines 9, 17–28, 73–83, 89–102, 112–114).

PASS · Q1 covers protecting Stripe server-side secret API keys. Use a secrets vault or environment variables when no vault is available, grant only the permissions each component needs and restrict source IP addresses when stable. Rotate exposed or compromised secret keys immediately without waiting for confirmed misuse. Stripe does not guarantee detection. For suspected managed-key exposure or compromise, rotate through the Dashboard or server platform. Stripe automatically synchronizes Dashboard rotations and expiry following detected compromise. Generally redeploy affected server applications unless the platform does so automatically. December 29, 2026, lines 9, 17–28, 34–42, 53–73, 75–85, 89–102 and 104–114 support these instructions.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed readers to create restricted API keys and explicitly included restricted and secret keys in storage, IP restriction and incident instructions (lines 28, 34, 75–79, 83, 89–100). On December 29, 2026, it directed readers to customize secret key permissions and named only secret keys in those instructions (lines 28, 34, 75–79, 83, 89–100). This does not establish retirement of restricted keys. Both captures advised least privilege and immediate rotation of an exposed or compromised secret key even if nobody is known to have seen it. Both said managed key changes generally require redeployment of affected server applications unless the platform redeploys them automatically (November 7 and December 29, 2026, lines 23, 89, 112–114).

PASS · Q2 covers changes to secret API key permissions and protection guidance. November 7, 2026, lines 28, 34, 75–79, 83 and 89–100 recommend restricted keys and explicitly include restricted and secret keys in storage, IP restriction and incident guidance. December 29, 2026, at the same lines recommends assigning permissions to individual secret keys and removes the explicit restricted-key references. This does not establish that restricted keys were discontinued. Both captures retain least privilege, immediate rotation after exposure or compromise even without confirmed observation, and the managed-key synchronization and conditional redeployment guidance at lines 23, 89 and 112–114.

## S3082 · Statement descriptors

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-get-started-account-statement-descriptors.md` → `raw/stripe-get-started-account-statement-descriptors-2026-12-29.md`.

**For Statement descriptors, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose a recognizable account descriptor in the Dashboard or add transaction details to a card prefix. A complete Latin descriptor must reflect the DBA name, contain 5–22 characters and include at least one letter overall and in each component when using a prefix and suffix (December 29, 2026 lines 19–34). For one-time cards use `PaymentIntent.statement_descriptor_suffix` or `CheckoutSession.payment_intent_data.statement_descriptor_suffix`. A suffix over 22 characters fails. If the suffix is 22 characters or fewer but the combined text exceeds 22 characters, Stripe accepts the request and truncates the complete descriptor. Allow for the 2–10-character prefix and `* ` separator. A suffix of 10 characters or fewer always fits any valid Latin prefix. Check `Charge.calculated_statement_descriptor` only after payment. The issuer controls display (lines 28–30, 50–89). Use `PaymentIntent.statement_descriptor` for one-time non-card overrides. For subscriptions, set `statement_descriptor` on the `Product` or `Invoice`. Finalized subscription invoices generally cannot be edited. For a custom subscription invoice descriptor, set `Subscription.collection_method` to `send_invoice`. You might also need to set `Invoice.auto_advance` to `false` (lines 93–114). Japanese scripts have separate limits and require a Japan-issued Visa or Mastercard and processing by or on behalf of a Japanese business (lines 137–160).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe instructed readers to keep the complete Latin card descriptor within 22 characters including `* ` and allowed up to 13 suffix characters for the seven-character prefix `RUNCLUB` (lines 52–54). On December 29, 2026, the same example shows a 13-character suffix fitting and a 14-character suffix triggering truncation. Stripe now explains that a suffix over 22 characters fails, while a suffix of 22 characters or fewer succeeds with truncation if the complete descriptor exceeds 22 characters. Actual suffix space can be smaller than the calculated allowance, though 10 characters always fit any valid Latin prefix. Readers can check `Charge.calculated_statement_descriptor` only after payment, and the issuer controls display (lines 30, 71–89). Both captures direct one-time card overrides to `statement_descriptor_suffix`, non-card overrides to `statement_descriptor` and subscription overrides to the `Product` or `Invoice`. Both direct readers customizing a subscription invoice to use `send_invoice` and warn that `Invoice.auto_advance` might also need to be `false` because finalized subscription invoices generally cannot be edited (November lines 69–92, December lines 91–114). The new explanation does not establish a change in API behavior.

Approved in the independent source review.

## S1303 · Import non-Stripe data into Capital underwriting

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital-import-non-stripe-data.md` → `raw/stripe-capital-import-non-stripe-data-2026-12-29.md`.

**For Import non-Stripe data into Capital underwriting, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide limits non-Stripe Capital underwriting imports to US connected accounts. Connect platforms must request access, then share 24 months of CSV history including Stripe transactions for validation. Stripe does not verify the full span, but less history may yield fewer or smaller offers (lines 9–17, 23–31 and 49–53). After preliminary analysis, automate daily imports. The Dashboard and daily imports each allow up to 20 files at a time. Combine excess daily files. S3 connector files are limited to 1 GB each. For non-S3 uploads, contact Stripe about Files API setup (lines 55–79). Stripe describes increased eligibility within five business days of starting daily sharing, without guaranteeing individual approval. Platforms sending their own Capital API offer emails must update them for fixed-term loans (lines 26–27, 95 and 122).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the introduction gave no geographic restriction (lines 5–11). On December 29, 2026, Stripe explicitly limited this import workflow to US connected accounts (lines 9–17). This establishes a documentation change, without establishing when the restriction took effect. The revised `processor_id` example makes `other` explicit, but both guides already prescribed `other` for cash and checks (November 7, lines 35–38 and December 29, line 39). Access by request, 24 months of history, the five-business-day eligibility window from the start of daily sharing, the 20-file upload limit and the 1 GB S3 connector limit stayed the same (November 7, lines 15–19, 76 and 92–96 and December 29, lines 23–27, 57 and 73–77).

Approved in the independent source review.

## S1108 · Business taxes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas-business-taxes.md` → `raw/stripe-atlas-business-taxes-2026-12-29.md`.

**For Business taxes, what is the concrete task and what limits, prerequisites or decision points affect it?**

To file Delaware taxes, use the seven-digit Delaware Business Entity File Number from the state’s entity search or page 2 of the corporation’s Filed Certificate of Incorporation or the LLC’s Approved Certificate of Formation. Delaware C corporations must pay franchise tax by March 1 each year and file an annual report even if they had no revenue. LLCs formed or registered in Delaware owe 300 USD by June 1 each year with no annual report. Late submission costs 200 USD plus 1.5% monthly interest on the original tax for corporations or on the original tax and penalty for LLCs (December 29, 2026, lines 63–69, 73–87, 91–107).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe Atlas tied Delaware late charges to March 1, 2026 for C corporations and June 1, 2025 for LLCs, and directed LLCs to page 2 of the Filed Certificate of Incorporation for their file number (lines 69, 95, 104). On December 29, 2026, it specifies March 1 and June 1 of each year respectively and directs LLCs to page 2 of the Approved Certificate of Formation (lines 69, 95, 104). Both captures retain the 200 USD late charge and 1.5% monthly interest on the original corporate franchise tax or on the LLC tax and penalty. Both calendars still list June 1, 2026 for the Delaware LLC tax for companies active in 2025 (both captures, lines 69, 95, 113–127).

Approved in the independent source review.

## S4124 · PayPal payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-paypal.md` → `raw/stripe-payments-paypal-2026-12-29.md`.

**For PayPal payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Enable PayPal in Stripe’s payment method settings for Stripe front-end products, or configure it explicitly if you list methods manually. The December 29, 2026 guide covers 30 European business locations and customers worldwide. Meet the settlement-currency minimum after conversion and the presentment-currency maximum. The 0.50–999,999.99 AUD example applies when both currencies are AUD (lines 18–40, 198–202). PayPal requires separate approval for recurring payments. Stripe automatically enables recurring payments for most accounts at activation. If recurring payments aren’t enabled, request access in the Dashboard and wait until it’s granted. Saving PayPal in live mode requires recurring access and a customer mandate through PayPal (lines 107–117). The guide confirms subscription payments despite the Billing table’s cross and lists off-session payments in private preview (lines 143–160). Connect is limited to approved online marketplaces collecting payments for later payout to sub-accounts or service providers. Use destination charges or separate charges and transfers. Direct charges and `on_behalf_of` are excluded (lines 162–166).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 listed Subscriptions and said recurring approval might be needed (lines 41–43, 88–95). December 29, 2026 confirms subscription payments despite the Billing table’s cross and specifies that PayPal requires separate recurring approval. Stripe automatically enables recurring payments for most accounts at activation. Otherwise, request access in the Dashboard and wait for it before saving PayPal in live mode with a customer mandate (lines 107–117, 150–160). Both retain the same marketplace charge restrictions and the 180-day refund window from the original payment, with funding determined by settlement preference (November lines 114–135, 151–155 and December lines 67–73, 162–166). December adds that initiated refunds can’t be canceled and failed refunds require another method. Handle each dispute separately. If you contest one, gather all evidence and submit it once before the case-specific deadline (November lines 143–155 and December lines 69–99).

Approved in the independent source review.

## S2708 · Accept a payment using separate charges and transfers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-transfers.md` → `wiki/sources/source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers.md` → `raw/stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers-2026-12-29.md`.

**For Accept a payment using separate charges and transfers, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 Stripe Connect marketplace guide shows how to accept a customer payment on the platform account and split funds among connected accounts or choose recipients later. The platform is merchant of record and bears Stripe fees, refunds and chargebacks. Funds segregation is a private preview available by request through a Stripe representative or sales (lines 9–17). Create the Stripe-hosted Checkout Session server-side on the platform account and omit `Stripe-Account` for direct HTTP requests (lines 23, 37–41). Use webhooks because confirmation can take 2–14 days for some methods. The event table treats `checkout.session.completed` as authorization. For delayed payments, fulfill on `checkout.session.async_payment_succeeded` or request a new order by email on `checkout.session.async_payment_failed` (lines 61–73). Wait for payment success and any business-required delivery before creating transfers. Matching `transfer_group` values only associate objects. By default, insufficient available balance causes failure without automatic retry, and automatic payouts can interfere with transfers lacking `source_transaction`. Using the associated charge as `source_transaction` allows request acceptance while execution waits for charge funds to become available (lines 77–111). Check the country list. Stripe describes cross-border payouts on the payments balance among the US, Canada, UK, EEA and Switzerland. Otherwise accounts must share a region. Unsupported borders or balances cause errors. Use only permitted charge, top-up and fee scenarios. Stripe recommends using separate charges and transfers only when the platform is responsible for its connected accounts’ negative balances (lines 113–162).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe described server-side Checkout and grouped transfers without explicitly requiring a wait for payment success and any business-required delivery before transfer creation (lines 23, 77). On 2026-12-29, Stripe explicitly directs the server to create the Stripe-hosted Checkout Session on the platform account, omit `Stripe-Account` for direct HTTP requests and observe those waits before creating a transfer (lines 23, 39, 77–79). Both captures distinguish authorization from asynchronous payment outcomes (lines 69–71). Both retain association-only `transfer_group`, default available-balance funding, no automatic retry and the distinction between accepting a charge-backed request and executing it once charge funds become available (November lines 103–109, December lines 105–111). Funds segregation remains a private preview, with access requests now directed to a Stripe representative or sales instead of an account manager (both line 17). December calls the cross-border flow payouts and points to Global Payouts for other regions. The payments-balance scope among the US, Canada, UK, EEA and Switzerland and the same-region fallback remain unchanged (November line 158, December line 160).

Approved in the independent source review.

## S4218 · Next-day settlement

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payouts-next-day.md` → `raw/stripe-payouts-next-day-settlement-2026-12-29.md`.

**For Next-day settlement, what is the concrete task and what limits, prerequisites or decision points affect it?**

Check Dashboard payout settings for eligibility and enable next-day settlement to accelerate eligible domestic card and non-debit payments automatically. The 2026-12-29 guide lists 24 Dashboard countries, excludes immediate access for new users and directs platforms seeking connected-account access to their account team. Direct debits and the listed international cards in nonlocal currencies remain on standard settlement (lines 11–38, 343–360, 375). Funds reach the Stripe balance the next business day on any schedule. Daily automatic payouts are sent then, but bank receipt can vary (lines 9, 40–42). The guide lists USD 1,000,000 for the US, AUD 99,000,000 for Australia and no payout limit for the Eurozone or UK. Automatic payouts above local thresholds may take an extra business day, which the guide specifies for US payouts above USD 1,000,000. Balance credits have no volume cap. Stripe automatically debits a percentage of the previous month’s accelerated charges at the start of each month without specifying the rate (lines 332–341, 362–364).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 captions asked when payouts would land. The 2026-12-29 captions describe when charge funds become available by weekday. Both captures show the same weekday mappings and distinguish daily automatic bank availability from Stripe balance availability for manual, weekly and monthly payouts (both dates, lines 44–330, especially 67–78 and 102–113). The next-business-day balance timing, bank delay caveat, country list, eligibility rules, payout thresholds, switching instructions and monthly fee calculation are unchanged (both dates, lines 9–42 and 332–375).

Approved in the independent source review.

## S4199 · Vipps payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-vipps.md` → `raw/stripe-payments-vipps-2026-12-29.md`.

**For Vipps payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept a one-time Vipps payment from a customer in Norway, check B2C account eligibility and prohibited categories, then enable Vipps in Stripe’s payment method settings for front-end products or configure it manually. Activation is subject to review. With the Direct API, redirect the customer to `next_action.redirect_to_url.url` for app approval and display Stripe’s reported outcome after return (December 29, 2026, lines 9–22, 27–76, 209–225, 237–241). Present in DKK, EUR, GBP, NOK, SEK or USD and meet the settlement-currency minimum after any conversion, including 3.00 NOK for NOK settlement. Manual and partial capture are supported, while multicapture requires separate private-preview access (lines 15–17, 78–98). Checkout excludes setup and subscription modes. The public preview excludes subscriptions despite a Billing row marked supported only for `send_invoice`. One-off Hosted Invoice Page payments require individual approval, and automatic off-session collection and the Customer Portal are unsupported (lines 9–13, 164–183).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe required `vipps_preview=v1` for API requests including Vipps in private preview, offered email registration, listed 29 business locations and NOK presentment, and limited Payment Links to API creation (lines 13–23, 57–109). On December 29, 2026, the overview describes a B2C public preview for customer-authorized one-time payments without repeating the header requirement. It adds AU, CA, CH, GB, HK, JP, SG and US, adds DKK, EUR, GBP, SEK and USD presentment, and allows Dashboard creation of one-time links (lines 9–22, 27–29, 66–83, 183). It also documents partial capture and a separate private preview for multicapture (lines 15–17, 95–98). Both captures retain Norwegian customer scope, app approval, immediate outcome reporting, manual capture, no recurring payments and Checkout’s setup and subscription exclusions (November lines 9–19, 33–35, 49–51, 98, 114 and December lines 9–11, 74–86, 95–98, 183). December’s Billing row lists subscriptions only with `send_invoice`, in tension with the preview exclusion. The explicit invoice instructions cover one-off customer-approved payments (lines 9–13, 171–183).

Approved in the independent source review.

## S2893 · Configure the customer portal

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-customer-management-configure-portal.md` → `raw/stripe-customer-management-configure-portal-2026-12-29.md`.

**For Configure the customer portal, what is the concrete task and what limits, prerequisites or decision points affect it?**

After setting up the Stripe customer portal, use the Dashboard to choose what customers can manage. Plan and quantity changes default off. If enabled, you can invoice prorated charges and credits immediately or on the next invoice. Downgrades default to immediate updates. Period-end scheduling creates and attaches a subscription schedule for matching conditions, so follow Stripe’s guidance to avoid unexpected overwrites (December 29, 2026, lines 9–21). Cancellation reasons require cancellation to be enabled. Choose either retention coupons or retention rules. Eligible subscriptions can pause at period end for one of up to five unique durations, each at most three years, with one month as the default (lines 23–42). The no-code portal excludes email editing, email settings affect all Stripe customer emails and invoice preview requires a sandbox customer (lines 55–64, 82–86, 104–113).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described immediate or period-end proration, same-product prices for scheduled downgrades and redesigned-portal-only pauses (lines 19–21). On December 29, 2026, Stripe describes immediate or next-invoice billing, directs readers to downgrade conditions and pause eligibility, and specifies up to five unique pause durations of up to three years each, defaulting to one month. The omitted restrictions do not establish expanded eligibility. Immediate downgrade updates and period-end pause starts remain unchanged (lines 19–20, 35–42). December adds lost-benefit messaging enabled by default and targeted retention rules that cannot be combined with retention coupons. Cancellation and reason capture still default on (November lines 30–32 and December lines 29–33). December resolves November’s ambiguous Tax ID row to off and changes the headline from required to optional while retaining fallback text (November lines 49, 59 and December lines 64, 73).

Approved in the independent source review.

## S2721 · Enable multi-currency settlement

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-connect-multi-currency-settlement.md` → `raw/stripe-connect-multi-currency-settlement-2026-12-29.md`.

**For Enable multi-currency settlement, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide directs platforms to enable multi-currency settlement in Connect payout settings so eligible connected accounts can add supported balances or external accounts and withdraw in the settlement currency. Full Dashboard accounts manage currencies independently. Express Dashboard and embedded Balances currency management requires platform access. The guide links `2026-10-28.preview` Balance Settings references for managing settlement currencies. Adding one leaves the default unchanged (lines 11, 19–47). The platform and account must share a region. Stripe groups EU countries, the UK, Switzerland, Norway, Liechtenstein and Gibraltar together. For different regions, use cross-border payouts or Global Payouts (lines 13–15, 112–118). Disabling access preserves existing currencies. Stripe charges for non-primary settlement. Buy-rate platforms should avoid recovering the same cost through both private-preview passthrough and application fees (lines 51–60, 100–110).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe specified up to 18 currencies, directed both full and Express Dashboard users to **Add settlement currency**, and described embedded currency management as a private preview (lines 11, 23, 87–100). On December 29, 2026, the guide gives no numeric ceiling, describes withdrawal or preview API conversion, and directs Express and embedded Balances users to **Manage currencies** with an access request. Full Dashboard users retain **Add settlement currency** (lines 11, 23–28). December also explains how to inspect and change the default separately and names cross-border payout alternatives (lines 13–15, 41–47). Both captures require the same region, preserve enabled currencies after disabling access and charge for non-primary settlement. December explicitly groups EU countries, the UK, Switzerland, Norway, Liechtenstein and Gibraltar together (November 7, lines 105–119, December 29, lines 102–118). The omitted ceiling and revised access wording do not establish expanded availability.

Approved in the independent source review.

## S4913 · NetSuite customer payment page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite-payments.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-customer-payment-page.md` → `raw/stripe-use-stripe-apps-netsuite-customer-payment-page-2026-12-29.md`.

**For NetSuite customer payment page, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Stripe Connector for NetSuite customer payment page to collect up to the customer’s outstanding balance through Checkout. The full balance is the default. The connector creates an unapplied payment that the business can allocate across invoices or have NetSuite auto-apply to the oldest open invoices first (December 29, 2026, L11–L15, L26–L30, L39–L41). The guide disagrees on whether customer or invoice creation generates the link. Find it in `custentity_customer_payment_page_link`. The page becomes reusable after 24 hours if more than 0.50 remains after payment (L19, L37, L48–L52). Saving a method requires enabling **Save payment method to Stripe customers** and obtaining advance consent to billing outside the connector flow. Offline charges require additional terms and a record of written agreement (L64, L92–L101).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s NetSuite guide said the page used the record creation date for existing customers and a random GUID for new customers. It listed Connect users for Accounts v2 general availability (L50, L84). On December 29, 2026, it described the URL as using a random GUID in `custentity_customer_payment_page_guid` without distinguishing existing and new customers, and included Global Payouts alongside Connect for general availability (L50, L84). Neither passage explains whether existing links changed. Both captures retained the outstanding balance cap, reuse after 24 hours if more than 0.50 remains after payment, and public preview for other Stripe users with a preview version required in participants’ code (November 7 and December 29, L11, L52, L84).

Approved in the independent source review.

## S2679 · Funds segregation for separate charges and transfers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-transfers.md` → `wiki/sources/source-stripe-connect-funds-segregation.md` → `raw/stripe-connect-funds-segregation-2026-12-29.md`.

**For Funds segregation for separate charges and transfers, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 Stripe Connect guide describes reserving payment proceeds at capture with `allocated_funds[enabled]=true` for separate charges and transfers. Request private-preview access through Stripe sales or your representative. The listed markets are BE, CH, DE, DK, ES, FR, GB, NL, SE and US. The platform must be responsible for connected-account negative balances. Relevant requests require `allocated_funds_preview=v1` and SDK users need the latest `alpha` or `a` private-preview release (lines 9–43, 55–61). Only Visa, Mastercard, Discover, American Express and Swish qualify. Exclude `automatic_payment_methods`, `on_behalf_of`, overcapture, multicapture, incremental authorization and cross-border payouts to recipient-service-agreement accounts. Enabling segregation delays transaction-fee debits across the platform without changing rates or amounts (lines 45–53). Availability follows settlement. Expand `latest_charge.allocated_funds.balance` to inspect the charge. Set `source_transaction` to its Charge ID and `destination` to the connected account ID. Split transfers cannot exceed the original payment in total. Optional `application_fee_amount` credits the platform payments balance (lines 57–84, 106–123). Refunds and disputes consume the payment’s remaining allocation first. The platform covers shortfalls and all dispute fees. Reversals restore originally allocated funds even after a dispute loss. A win permits retransfer to the connected account. After a loss, use a Balance Transfer in the charge’s settlement currency or ask Stripe to unallocate the funds. The reversal example omits the required preview header (lines 42, 151–181).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 Stripe’s opening restricted allocated funds to connected-account transfers, although the guide already described collecting application fees and moving funds to the platform with Balance Transfers. For reversed funds after a lost dispute it directed readers to contact Stripe (lines 9, 108, 171–179). On 2026-12-29 the opening reconciles those uses, explains how to request private-preview access and explicitly offers a Balance Transfer after a loss as well as contacting Stripe (lines 9, 20, 173–181). Both captures keep reversed disputed funds allocated regardless of outcome, permit retransfer after a win, exclude dispute-fee recovery from the allocation and require the charge’s settlement currency for Balance Transfers (2026-11-07 lines 169–179 and 2026-12-29 lines 171–181). The payment creation, retrieval, transfer and Balance Transfer examples move from `2026-10-28.preview` to `2026-12-16.preview`. Both guides require `allocated_funds_preview=v1` for relevant requests despite its omission from the reversal example (2026-11-07 lines 40, 64, 81, 113, 162–167, 186 and 2026-12-29 lines 42, 66, 83, 115, 164–169, 188). The examples do not establish a mandatory version migration.

Approved in the independent source review.

## S1106 · Add a cofounder after incorporation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas-add-cofounder-after-incorporation.md` → `raw/stripe-atlas-add-cofounder-after-incorporation-2026-12-29.md`.

**For Add a cofounder after incorporation, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 Stripe Atlas guide covers adding a cofounder and issuing founder stock for Atlas C corporations formed from October 2024 onward. The company must still be valued at its USD 100 incorporation price and issue stock to the cofounder. Consult an attorney if either condition fails (lines 9–26). Choose surrendered founder shares, authorized pool shares or both. Atlas cannot authorize additional shares, and the board must approve the addition and grant before equity documents go out for signature (lines 32–58). Choose 1 to 10 whole years of monthly vesting, with 4 years standard, a default 1-year cliff or no cliff, and a start date defaulting to today or up to 24 months earlier (lines 72–92). Atlas only prepares a partial Section 83(b) election. The new cofounder decides whether to elect and, if proceeding, must complete, sign and file within 30 calendar days of stock purchase, keeping proof. If day 30 is a Saturday, Sunday or legal holiday, filing can occur the next business day (lines 94–104, 116–128).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For post-incorporation cofounder grants, the 2026-11-07 Stripe Atlas guide listed 4, 5 or 6 years of vesting, with 4 years the default, and permitted a start date up to 6 months earlier (lines 74–80, 94–96). The 2026-12-29 guide allows any whole-year period from 1 to 10 years, describes 4 years as standard and permits up to 24 months of backdating (lines 74–76, 90–92). Monthly vesting, the default 1-year cliff or no-cliff option, and the current-date start default stayed the same (November lines 72, 84–96 and December lines 72, 80–92). Both guides leave any Section 83(b) filing to the new cofounder and measure the 30-calendar-day deadline from stock purchase, with the next business day allowed if day 30 falls on a Saturday, Sunday or legal holiday (November lines 100–104 and December lines 96–100).

Approved in the independent source review.

## S4824 · Moving money using ReceivedCredit objects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-money-movement.md` → `wiki/sources/source-stripe-treasury-connect-legacy-v1-moving-money-into-received-credits.md` → `raw/stripe-treasury-connect-legacy-v1-moving-money-into-received-credits-2026-12-29.md`.

**For Moving money using ReceivedCredit objects, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 legacy Stripe Treasury for platforms v1 guide, Stripe records incoming funds as a `ReceivedCredit` on the receiving financial account. Don’t build a new v1 integration. Senders use routing and account numbers for ACH, US domestic wire or RTP, or a financial account ID between financial accounts (L11–L15). Retrieve a credit by ID or list credits with the required `financial_account` parameter. Approval gives `succeeded`, while decline gives `failed` with a `failure_code` and no Transaction (L19–L30, L46–L49, L118–L129). Any financial account with active `financial_addresses.aba` can receive RTP credits using its ACH routing and account numbers. RTP settles within seconds at any time, posts on receipt and cannot be reversed (L147–L152). The ACH test example leaves the simulated origin unclear because it mixes external-bank and same-platform descriptions and supplies neither source detail (L156–L168).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For legacy Stripe Treasury for platforms v1, the November 7, 2026 retrieval response example used `received_credit` for `object` and `received_payment_method_details` for the origin (L37, L53). The December 29, 2026 example used `treasury.received_credit` and `initiating_payment_method_details` (L37, L53). The latter now matches the external-bank test instruction in both captures (L156). Account identifiers and quoting changed in examples only (both L26, L138–L139, L163–L164, L174). Both dates retained the same decline handling, immediate and irreversible RTP settlement, ambiguous ACH test origin, and distinction between `treasury.received_credit.created` on creation and `treasury.received_credit.succeeded` or `treasury.received_credit.failed` on status changes (both L46–L49, L147–L152, L156–L168, L193–L198). The example edits do not establish an API behavior change.

Approved in the independent source review.

## S4378 · Sandbox settings

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-sandboxes-dashboard-sandbox-settings.md` → `raw/stripe-sandboxes-dashboard-sandbox-settings-2026-12-29.md`.

**For Sandbox settings, what is the concrete task and what limits, prerequisites or decision points affect it?**

When creating a Stripe sandbox, leave **Copy live account to sandbox** enabled to copy selected settings and capabilities with placeholder data in the live account’s country. Disable it to start blank or choose another country. Copies aren’t synchronized, and some capabilities cannot be disabled after activation (December 29, 2026, L9–23, L48–64). Unless you choose a version, a copied sandbox inherits the live default during setup and a blank sandbox uses the latest version available at creation. An explicit SDK or `Stripe-Version` request version takes precedence (L25–34). To change an existing default, you need permission to manage that sandbox’s account settings. Switch to the sandbox, open **Settings** → **Developers** → **Preferences**, change **Default API version**, review compatibility guidance, confirm any downgrade and verify the displayed version after refresh (L36–46).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 covered choosing a Stripe sandbox’s default API version at creation (L25–31). December 29, 2026 also documents changing it later with permission to manage that sandbox’s account settings, reviewing compatibility guidance, confirming a downgrade and checking the displayed default after refresh (L36–46). Both captures describe the same defaults and request precedence. December 29 specifies that copied sandboxes inherit the live default during setup and blank sandboxes use the latest version available at creation. Explicit SDK or `Stripe-Version` request versions override the sandbox default, and choosing the sandbox default leaves the live default unchanged (November 7 L25–31, December 29 L25–34). The renamed Stripe Sigma section retains the same terms. No settings copy, and sandbox use is free and unlimited without an active plan (November 7 L138–140, December 29 L153–155).

Approved in the independent source review.

## S4914 · Set up the NetSuite Customer Payment Page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite-payments.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-customer-payment-page-setup.md` → `raw/stripe-use-stripe-apps-netsuite-customer-payment-page-setup-2026-12-29.md`.

**For Set up the NetSuite Customer Payment Page, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure and activate the Stripe Connector for NetSuite Customer Payment Page, then verify the customer balance in Checkout. The December 29, 2026 guide directs SuiteSync migrations to separate instructions. Both configurations require bundle `497039`. Copy each case-sensitive Stripe account ID. For one account, use its ID directly in the formula. Multiple NetSuite subsidiaries with separate Stripe accounts also require bundle `218349` and the corresponding account ID on each participating subsidiary record (L13, L21–L33, L45–L58, L67). Before editing the formula, use bundle `581482` for blank GUIDs on pre-installation customers. If backfill is still needed, update versions earlier than `2026.12.14` in place. Leave the deployment enabled through all batches, review the owner’s completion email for failures and verify the customer GUIDs. A `Complete` row confirms only one execution (L37, L75–L108). Match `test` or `live` to the environment, set the link to `Hyperlink` with `Store Value` unchecked and add the `Stripe Customer Payment Page` and `Stripe Customer Payment Page GUID` fields to customer forms used to collect payment (L43–L65). Enable and save `NetSuite customer payment pages` under `NetSuite Initiated Payments`, then check the URL and Checkout balance. This validates the link without establishing payment completion (L110–L127).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Stripe Connector for NetSuite Customer Payment Page formulas used the customer creation date when the GUID was blank (L43–L77). On December 29, 2026, both formulas use `custentity_customer_payment_page_guid` directly. For pre-installation customers with blank GUIDs, run bundle `581482` and verify the field before editing the formula. If older records still need GUIDs, update installed versions earlier than `2026.12.14` in place. A `Complete` row covers one execution, so leave the deployment enabled for remaining batches and check the script owner’s final summary and customer records (L37–L61, L75–L108). Both captures retain automatic GUIDs for new customers, fixed or subsidiary-based Stripe account selection, `test` or `live` mode, connector activation and Checkout balance validation (November 7 L43–L77, L91–L108 and December 29 L45–L61, L110–L127).

Approved in the independent source review.

## S4920 · Install the NetSuite connector invoice payment link

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite-payments.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-invoice-payment-link-installation.md` → `raw/stripe-use-stripe-apps-netsuite-invoice-payment-link-installation-2026-12-29.md`.

**For Install the NetSuite connector invoice payment link, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to install the Stripe Connector for NetSuite invoice payment link. Both plans collect invoice payments, but only Free offers self-serve onboarding and Free does not sync data to NetSuite. Free setup requires both accounts, administrator or equivalent access to each and familiarity with NetSuite invoicing (L9–31). For multiple accounts, give Stripe sales all account IDs and install the app for each. Enable SOAP and token-based authentication. Accounts with subsidiaries require all-subsidiary access, cross-subsidiary viewing and subsidiary View permissions even if only one uses the link (L33–68). Select `SuiteSync` for the token application if previously configured, otherwise `Stripe Connector for NetSuite` (L74–97). Install bundle `449983` and apply GUIDs to older transactions that will use the page. Consult the update instructions if bundle `581482` is installed but GUIDs are missing (L99–107). The guide describes dynamic account mapping for two or more OneWorld subsidiaries, but the table lists multiple subsidiaries as Full-only (L22, L115–119). Add both payment page fields, verify the invoice URL’s account ID, mode and structure, enable the page and save. Opening the link verifies Checkout page creation, not payment success (L121–139).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the NetSuite invoice payment link guide listed `Stripe Connector for NetSuite` as the token application without an exception (L76–89). On December 29, 2026, it told installers who previously configured SuiteSync in NetSuite to select `SuiteSync` because the integration record keeps its original name (L74–87). Both captures required GUIDs to use the payment page for transactions created before installation. December removed November’s optional label and directed readers to bundle update instructions if `581482` was already installed and GUIDs were still missing (November 7 L109, December 29 L107). The plan limits stayed the same (November 7 L9–28, December 29 L9–22). The Dashboard settings link changed, but both guides directed readers to enable the invoice payment page, save and open the invoice link to verify Checkout creation (November 7 L135–141, December 29 L133–139).

Approved in the independent source review.

## S1308 · Capital promotional tile component

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital-promotional-tile.md` → `raw/stripe-capital-promotional-tile-2026-12-29.md`.

**For Capital promotional tile component, what is the concrete task and what limits, prerequisites or decision points affect it?**

Embed Stripe’s white-labeled Capital offer tile for connected accounts in the US, UK, France, Germany, Australia and Canada. Use beta server SDKs and preview Connect.js, enable `capital_financing_promotion` in the account’s Account Session and choose `banner` for the smaller layout (December 29, 2026, lines 9, 24–26, 30–58 and 62–89). During active financing, the tile shows an available refill with **Start application** or returns null without one. The optional callback can hide the wrapper when no offer is eligible (lines 101–125). Enable automatic offers and submit the integration before activation. Submit a preview of a `delivered` sandbox offer for review. Live use requires Stripe and its financial partners to approve all customer-facing Capital content (lines 25 and 133–139).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described the promotional tile as returning null during active financing (line 104). On December 29, 2026, Stripe clarified that it returns null only when the connected account has no refill offer during active financing. An available refill displays its details and **Start application** (line 104). Both captures already showed the optional callback displaying the wrapper for `standard` or `refill` and hiding it for `none` (lines 116–125). The Account Session example moved from `2026-10-28.preview` to `2026-12-16.preview` with `embedded_connect_beta=v2` unchanged (line 71 in each). Neither capture establishes a rollout date.

Approved in the independent source review.

## S2875 · Use the Stripe-hosted onramp

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-crypto-onramp.md` → `wiki/sources/source-stripe-crypto-onramp-stripe-hosted.md` → `raw/stripe-crypto-onramp-stripe-hosted-2026-12-29.md`.

**For Use the Stripe-hosted onramp, what is the concrete task and what limits, prerequisites or decision points affect it?**

To redirect users to Stripe’s standalone crypto onramp, choose frontend `Standalone(...).getUrl()` for light customization without branding. It supports only `btc`, `eth`, `matic`, `sol` and `usdc` and the networks `bitcoin`, `ethereum`, `polygon` and `solana`. Specify at most one source or destination amount as a string. Load the scripts directly from `js.stripe.com` and `crypto-js.stripe.com` for PCI compliance and compatibility. Bundling or self-hosting risks breakage without warning. For other currencies, branding or wallet prefill, use a Stripe account to create a backend session with `POST /v1/crypto/onramp_sessions` for each visit and redirect to `redirect_url` (December 29, 2026, lines 9, 49–58, 68–101). Generating the frontend URL needs no account, but onramp access including sandbox development requires account setup and application approval. Stripe reviews most applications within 48 hours. Check the changeable US and EU currency list and its New York and EU exclusions separately (lines 11–18, 26–45, 53).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s hosted `Standalone` instructions listed `source_currency`, `destination_currencies` and `destination_networks`. The field examples showed numeric amounts while the main example already used a string (lines 71–89). On December 29, 2026, the frontend instructions omit `source_currency`, use `supported_destination_currencies` and `supported_destination_networks`, and explicitly specify string amounts. They now limit `Standalone` to `btc`, `eth`, `matic`, `sol` and `usdc` and the networks `bitcoin`, `ethereum`, `polygon` and `solana`, directing readers to backend sessions for other currencies (lines 71–89). The omission alone does not establish runtime rejection of `source_currency`. Both dates retain the one-amount rule, default destination fields, direct Stripe script loading and a new backend session per visit. The MATIC and AVAX footnote markers added in December clarify existing EU exclusions (November 7, lines 34–45, 58–64, 85–95 and December 29, lines 34–45, 58–64, 83–95).

Approved in the independent source review.

## S4142 · Pix Automático

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-pix-automatico.md` → `raw/stripe-payments-pix-pix-automatico-2026-12-29.md`.

**For Pix Automático, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Pix Automático to collect recurring Pix payments within the amount and billing frequency the customer authorizes in their banking app. Free trials create a mandate without an initial charge (2026-12-29, lines 9–25). The default is a maximum of 400 BRL per billing cycle with a monthly schedule. `fixed` requires the exact amount, and a daily schedule causes all payments to fail. IOF applies to each recurring transaction when Brazilian customers pay businesses outside Brazil, with the customer paying by default unless the business absorbs it (lines 52–54, 64–74). After the merchant confirms a recurring `PaymentIntent`, the bank sends the exact amount and a cancellation option. Stripe attempts capture after 3 days. Confirmation can take up to 7 days with retries. Stripe retries retryable capture failures once daily for the next 3 days by default. A separate Stripe Billing retry for a payment never scheduled requires enablement through Stripe Support and can run once after 1 day (lines 29–43, 76–80).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 Pix Automático guide said IOF applied to each recurring transaction without a geographic qualification (line 54). The 2026-12-29 guide explicitly identifies Brazilian customers paying businesses outside Brazil (line 54). This clarifies the documented tax scope without establishing a change in tax treatment. Both captures retain bank-app mandate authorization, the 3-day wait before capture, confirmation taking up to 7 days with retries, the 400 BRL maximum and monthly defaults, the daily schedule failure warning and separate retry rules for failed captures and unscheduled payments (2026-11-07 and 2026-12-29, lines 13–25, 29–43, 69–80).

Approved in the independent source review.

## S4831 · Moving money using ReceivedDebit objects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-money-movement.md` → `wiki/sources/source-stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits.md` → `raw/stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits-2026-12-29.md`.

**For Moving money using ReceivedDebit objects, what is the concrete task and what limits, prerequisites or decision points affect it?**

For Stripe Treasury for platforms legacy v1, track externally initiated withdrawals through `treasury.received_debit.created` at your webhook endpoint. Direct creation is unavailable in live mode, and Stripe advises against new v1 integrations. Insufficient funds usually cause failure. Failed debits create no transaction and expose the reason in `failure_code` (December 29, 2026, L9–L19, L46–L49, L134–L140). Retrieve the original `InboundTransfer` to match a late return only if the `ReceivedDebit` object’s `linked_flows.inbound_transfer` field contains an `InboundTransfer` ID. A null value does not qualify. A late return leaves the transfer’s status at `succeeded` while `returned` becomes `true` (L91–L96, L142–L146). For sandbox simulation, supply the sending `financial_account` and `network=ach` to `POST /v1/test_helpers/treasury/received_debits`. `source_details.aba` is optional. Insufficient available funds cause test debits to fail (L132–L134).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Stripe Treasury for platforms legacy v1 response example named `ReceivedCredits`, showed `received_payment_method_details` and used `linked_flows.returns_flow` for the original transfer (L46–L49, L54–L66, L91–L105). The December 29, 2026 example names `ReceivedDebits`, shows `initiating_payment_method_details` with an initiating financial account ID and uses `linked_flows.inbound_transfer`. It retains `failure_code` and drops the illustrated `failure_message` (L46–L49, L54–L66, L91–L103). This resolves the field mismatch with the unchanged instruction to inspect `linked_flows.inbound_transfer` on `treasury.received_debit.created` and retrieve the transfer if an ID is present. A late return still leaves the transfer `succeeded` with `returned=true` (November 7 L139–L149, December 29 L136–L146). Both list examples omit `status=succeeded` despite claiming to select the last successful debit (November 7 L109–L133, December 29 L106–L130). The examples alone establish no runtime API change.

Approved in the independent source review.

## S4898 · Install the app for Composable Commerce from your merchant center

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-app-integrations.md` → `wiki/sources/source-stripe-use-stripe-apps-commercetools-connect-install-and-configure.md` → `raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-12-29.md`.

**For Install the app for Composable Commerce from your merchant center, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a custom checkout, select Stripe Payment for Composable Commerce in the Commercetools Connect Marketplace, choose the region, organization and projects, and supply the configuration. Create a Stripe Dashboard webhook with a test transaction URL and copy its signing secret. The post-deploy script updates the URL after successful authentication (December 29, 2026, L9, L18–L26). Every Composable Commerce API request requires an OAuth 2.0 token. Configure client credentials, project scope and session sharing. Stripe recommends a restricted API key. Capture defaults to automatic. On `payment_intent.succeeded`, automatic capture creates a Commercetools payment and adds `Charge:Success`, while manual capture adds `Charge:Success` to the existing payment (L34–L48, L82).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For the Commercetools Composable Commerce custom checkout, the November 7, 2026 guide listed `https://auth.europewest1.gcp.commercetools.com` and `https://session.europewest1.gcp.commercetools.com` as the `CTP_AUTH_URL` and `CTP_SESSION_URL` defaults (L9, L35, L42). The December 29, 2026 guide lists `https://auth.europe-west1.gcp.commercetools.com` and `https://session.europe-west1.gcp.commercetools.com` respectively (L9, L35, L42). Both guides require OAuth 2.0 for every Composable Commerce API request and use sessions to share information between the enabler and processor. Automatic capture remains the default, and the `payment_intent.succeeded` rules for automatic and manual capture are unchanged (November L35, L42, L45, L82–L84, December L35, L42, L45, L82).

Approved in the independent source review.

## S4145 · PromptPay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-promptpay.md` → `raw/stripe-payments-promptpay-2026-12-29.md`.

**For PromptPay payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Enable PromptPay in Stripe payment method settings for front-end products or configure it manually. Thai customers scan and authorize a single-use THB QR payment in a participating bank app. Stripe confirms completion immediately, captures automatically and settles on the standard payout schedule (December 29, 2026 lines 9–14, 41–44, 77–79, 143–157, 167–171). Stripe lists Thai B2B and B2C businesses, immediate activation subject to review and no cross-border support. US-based accounts can apply by email for private preview, with Stripe contacting eligible applicants after review. Default limits are 10.00–999,999.99 THB in Thailand and 20–699,999 THB for businesses outside Thailand, without implying eligibility. Smaller-payment access can lower the Thai minimum, settlement currency can raise the effective minimum and banking app limits apply (lines 12, 18–52). Use Checkout payment mode or Elements. In-app payments are one-time only. Invoices and subscriptions require `send_invoice` and customers must pay each invoice themselves (lines 103–139). For full or partial refunds through the Dashboard or Refunds API, distinguish hosted redirects from `promptpay_display_qr_code`. For hosted redirects, verify webhook signatures before processing `refund.updated` or `refund.failed` and check the Refund status for `succeeded` or `failed`. Allow Stripe’s public IP addresses if filtering inbound traffic. Failed refunds return funds to your Stripe balance. For the QR next action, Stripe emails the PaymentIntent confirmation address for the original bank account number and processes the refund after receiving it. Without that number the refund might fail. If QR reuse causes an excess debit that Stripe credits to your balance and reports to you, refund the customer outside Stripe (lines 81–97, 163–165).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described Stripe emailing customers for bank details for PromptPay refunds generally. December 29, 2026 scopes that instruction to `promptpay_display_qr_code` and separately documents asynchronous hosted-redirect refunds. Verify signatures before processing `refund.updated` or `refund.failed` and check the Refund status for `succeeded` or `failed`. Stripe returns failed refund amounts to your Stripe balance (November lines 116–118 and December lines 81–97). December adds standard payout timing and default business limits of 10.00–999,999.99 THB in Thailand and 20–699,999 THB outside Thailand. Smaller-payment access can lower the Thai minimum, settlement currency can raise the effective minimum and banking app limits apply. The outside-Thailand figures do not establish access. Both list TH for standard accounts and customers, THB presentment, immediate confirmation on completion and a separate US private-preview waitlist. December explicitly excludes cross-border payments (November lines 9–29, 51–55, 71–73 and December lines 9–52). November specified iOS-only Mobile Payment Element support. December lists one-time in-app payments without stating OS coverage, which does not establish Android support. Both exclude manual capture, require `send_invoice` for invoices and subscriptions and direct merchants to refund excess QR payments outside Stripe after Stripe credits their balance and notifies them (November lines 43–45, 57–69, 124–126 and December lines 77–79, 103–139, 163–165).

Approved in the independent source review.

## S2697 · Manage connected account payouts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-connect-manage-connected-account-payouts.md` → `raw/stripe-connect-manage-connected-account-payouts-2026-12-29.md`.

**For Manage connected account payouts, what is the concrete task and what limits, prerequisites or decision points affect it?**

To schedule automatic payouts or make manual payouts for a Stripe Connect account, check its Dashboard access and region. Full Dashboard accounts require the platform to configure Platform controls. With Express or no Stripe-hosted Dashboard, the platform can perform both actions. Full and Express Dashboard holders manage payout destinations, while the platform manages them for accounts without a hosted Dashboard. If the connected account is in a different region from the platform, the platform must use cross-border payouts or Global Payouts. The guide describes cross-border payouts for platforms in certain regions using the connected account’s local currency (December 29, 2026, lines 18–26).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide moved from Dashboard configurations directly to settlement currencies without specifying a cross-region route (lines 18–26). The December 29, 2026 guide explicitly requires cross-border payouts or Global Payouts when the connected account is in a different region from the platform (lines 24–26). Both captures require Platform controls for the platform to schedule automatic payouts or make manual payouts for full Dashboard accounts and allow both actions for Express accounts and accounts without a Stripe-hosted Dashboard (lines 18–22 in both).

Approved in the independent source review.

## S4828 · Moving money using DebitReversal objects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-money-movement.md` → `wiki/sources/source-stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals.md` → `raw/stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals-2026-12-29.md`.

**For Moving money using DebitReversal objects, what is the concrete task and what limits, prerequisites or decision points affect it?**

For Stripe Treasury for platforms legacy v1, request the return of an eligible `ReceivedDebit` through `POST /v1/treasury/debit_reversals` with its ID in the required `received_debit` body parameter. Set any metadata at creation because updates are unavailable. Stripe advises against new v1 integrations (December 29, 2026, L9–L13, L32–L43). Check `reversal_details` for the deadline and restrictions. Already returned debits and irreversible source flows are ineligible. ACH API returns have approximately one business day after receipt, after which support can attempt recovery without a guarantee. Follow Issuing disputes for Issuing card debits (L15–L28). A `processing` response does not confirm recovery. Retrieval and list examples disagree on the other statuses, and the completion webhook alone does not specify success (L57–L64, L94–L96, L117–L118, L140–L143).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

In Stripe Treasury for platforms legacy v1, the November 7, 2026 creation and retrieval examples used `debit_reversal` and included `resolution`. Retrieval and listing both showed `processing`, `canceled` and `completed` (L51–L64, L87–L101, L122–L123). On December 29, 2026, creation and retrieval use `treasury.debit_reversal` and omit `resolution`. Retrieval shows `processing`, `succeeded` and `failed` with only `completed_at` under `status_transitions`, while the list filter retains the November values (L51–L64, L86–L97, L117–L118). The examples do not establish a runtime change. Eligibility, the approximately one-business-day ACH API window after receipt, the required original debit ID, creation-only metadata and the creation and completion webhook names stayed the same (November 7, L13–L36, L147–L148 and December 29, L13–L36, L142–L143).

Approved in the independent source review.

## S1311 · Replacements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital-replacements.md` → `raw/stripe-capital-replacements-2026-12-29.md`.

**For Replacements, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Capital guide covers US financing offer replacements only. It assumes a completed API integration. Replacements are disabled by default, and after adding support the platform must submit integration and API-use details to Stripe for compliance review (lines 9–16, 27–30). In the sandbox, test a pre-submission upgrade with a `delivered` offer or a post-submission counteroffer with an `accepted` offer. **Replace offer** appears only for never-replaced offers in `undelivered`, `delivered` or `accepted` status (lines 32–56). Handle `capital.financing_offer.replacement_created` using the new offer in the payload and update any stored active offer ID. The new offer is `delivered`. Use `replacement_type` to distinguish improved terms before submission, which leave the original `replaced`, from different terms after Stripe declines the application, which leave it `rejected` (lines 15–18, 58–86, 88–97).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s Capital replacements guide stated no market limit in its introduction (lines 5–18). On December 29, 2026, it explicitly said financing offer replacements are US-only (lines 9–11). This establishes a documentation change without dating any rollout. Both captures retain the API integration and compliance review prerequisites, sandbox status checks, `capital.financing_offer.replacement_created` handling, conditional active ID update and original-offer outcomes of `replaced` for upgrades and `rejected` for counteroffers (November 7 lines 33–62, 64–103, December 29 lines 27–56, 58–97). The example identifiers and webhook definition changed without changing the handling instructions.

Approved in the independent source review.

## S4899 · Install and configure the Stripe Payment app for Commercetools Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-app-integrations.md` → `wiki/sources/source-stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout.md` → `raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout-2026-12-29.md`.

**For Install and configure the Stripe Payment app for Commercetools Checkout, what is the concrete task and what limits, prerequisites or decision points affect it?**

To enable Stripe payments in the prebuilt Commercetools Checkout UI, provide Stripe account details, identify the organization and project, and enable Checkout in the project. Install **Stripe Payment for Checkout** from the Connect marketplace, select the region, organization and projects, and supply the configuration variables. Under **Add Payments**, select the app, enter a display name and a 2–256 character integration key using alphanumeric characters, underscores or hyphens, then enable it (December 29, 2026, L16–L33). Every Commercetools Composable Commerce API request requires an OAuth 2.0 token. Stripe recommends a restricted access key. Capture defaults to `automatic`. On `payment_intent.succeeded`, automatic capture calls for creating a Commercetools payment and adding `Charge:Success`, while manual capture adds that transaction to the existing payment (L42, L52–L53, L76).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Stripe Payment for Checkout in the prebuilt Commercetools Checkout UI, the November 7, 2026 guide listed `https://auth.europewest1.gcp.commercetools.com` for `CTP_AUTH_URL` and `https://session.europewest1.gcp.commercetools.com` for `CTP_SESSION_URL` (L42, L49). The December 29, 2026 guide lists `https://auth.europe-west1.gcp.commercetools.com` and `https://session.europe-west1.gcp.commercetools.com` respectively (L42, L49). Both captures require an OAuth 2.0 token for every Commercetools Composable Commerce API request and describe the session as sharing information between the enabler and processor. Installation and the automatic capture default stayed the same (both L16–L33, L52). The `payment_intent.succeeded` instructions retain the same automatic and manual actions in a single row (November L76–L78, December L76).

Approved in the independent source review.

## S1315 · Testing Capital

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital-testing.md` → `raw/stripe-capital-testing-2026-12-29.md`.

**For Testing Capital, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the sandbox Connect Dashboard to activate the no-code integration and simulate a connected account’s Capital offer through acceptance, disbursement and reporting. No bank link is required. Select **Delivered** at creation or, if your platform delivers offers itself, use **Mark delivered** or the API before the connected account can access the offer. Stripe-sent test emails automatically mark delivery, go to the authenticated user and require account claiming and verification for access (December 29, 2026, lines 13–59). After acceptance, approve simulated disbursement and verify access to reporting for the `paid_out` financing. Automatic offer creation for eligible and pre-approved connected accounts is off by default and requires separate live activation (lines 63–84).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s sandbox guide said a test offer created `undelivered` could not subsequently be marked `delivered` (line 39). On December 29, 2026, it documented **Mark delivered** in the Dashboard or the mark delivered API endpoint for platforms that deliver offers themselves (line 39). Both guides require `delivered` before connected account access, allow selecting it at creation and describe automatic marking through Stripe-sent test emails (November 7 and December 29, lines 27–41).

Approved in the independent source review.

## S4848 · Treasury for platforms requirements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-requirements.md` → `raw/stripe-treasury-connect-requirements-2026-12-29.md`.

**For Treasury for platforms requirements, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 guide to screen B2B use cases and connected accounts for eligibility and contact sales to request access. It lists public preview for platforms and connected accounts in the UK and Eurozone countries and private preview in the US, Canada and Australia (L9, L13–L18, L24, L37). The business must physically operate in a supported region, and at least one account representative must live in a supported region. Connected accounts need a valid physical business address in a supported region. PO boxes, highway contract boxes and private mailboxes are barred for these addresses, and connected accounts cannot use addresses belonging to or provided by registered agents (L20, L103–L108). Platforms must maintain a fraud risk management process with proactive measures to prevent and monitor unauthorized or fraudulent activity and steps to remediate it (L28–L33). Stripe bars dealings linked directly or indirectly to high-risk jurisdictions and businesses owned by politically exposed persons (L22, L114). Prohibited businesses cannot use Treasury, while restricted businesses face enhanced review. Money services and currency exchange and multi-level marketing appear in both categories without a stated resolution (L41–L47, L59, L65, L71, L78, L91).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For platforms and connected accounts, Stripe’s November 7, 2026 guide listed UK public preview and US, Australian and EU private preview (L13–L14). Its December 29, 2026 guide listed UK and Eurozone public preview and US, Canadian and Australian private preview (L13–L14). Canada joined the private preview list, and the December wording leaves non-Eurozone EU countries unspecified. Both captures direct applicants in every supported region to contact sales and retain the same connected-account eligibility, physical address, account representative, fraud risk management, B2B, business classification and ownership requirements (both L18–L24, L28–L37, L41–L71, L75–L81, L85–L114).

Approved in the independent source review.

## S4377 · Manage organization sandboxes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-sandboxes-dashboard-organizations.md` → `raw/stripe-sandboxes-dashboard-organizations-2026-12-29.md`.

**For Manage organization sandboxes, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Dashboard guide directs readers to create an organization sandbox from the live organization. User access is managed at the live organization (L16). Live organization Sandbox Administrators, Administrators, Developers and Sandbox Users can create an organization sandbox (L37–41). Choose the default copy with optional account exclusions, move eligible existing sandboxes or start empty with optional blank account sandboxes. The legacy test mode sandbox can’t move, and pre-activation accounts might be ineligible. Give the organization sandbox a unique name. Its creator receives Super Administrator privileges within it (L43–53). Administrators, Sandbox Administrators and the owner can delete it. Confirmation irreversibly removes all associated data, including data in the enclosed sandboxes, and revokes access (L74–80).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For moves into a new Stripe organization sandbox, the November 7, 2026 guide listed test mode workspaces among examples that might be ineligible (L44). The December 29, 2026 guide explicitly says the legacy test mode sandbox can’t move (L44). Both retained the possible restriction for pre-activation accounts and the choice to copy by default, move eligible sandboxes or start empty (November 7, L43–50 and December 29, L43–50). The wording clarifies the restriction without establishing when Stripe began enforcing it.

Approved in the independent source review.

## S4212 · Customized start of day

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payouts-start-of-day.md` → `raw/stripe-payouts-customized-start-of-day-2026-12-29.md`.

**For Customized start of day, what is the concrete task and what limits, prerequisites or decision points affect it?**

To group automatic payouts by local day, use **Settings** → **Linked accounts and payouts** → **Settlement and transfer rules** → **Start of day** and choose an allowed local time, usually between midnight and morning. The December 29, 2026 guide gives midnight UTC as the default and local midnight for some APAC users. Connected accounts without full Dashboard access or under platform control use the platform cutoff, with platform customization possible in certain countries (lines 9–15, 47–48). The guide lists AU, HK, ID, IN, JP, MY, NZ, SG and TH and offers an email request for preview access (lines 17–33). The new cutoff takes effect at the selected time, and existing transactions keep their original payout grouping and timing (lines 51–54).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide described the automatic payout cutoff as local midnight by default, left the default for some APAC users unspecified and included PH (lines 15–30). The December 29, 2026 guide gives midnight UTC as the default, specifies local midnight for some APAC users and drops PH from the list (lines 15–29). These documentation changes do not establish a rollout or loss of access. Both guides retain the same allowed local range, usually midnight to morning, and Dashboard path. Changes take effect at the new cutoff, and existing transactions retain their original payout grouping and timing (November 7 lines 15, 48–54 and December 29 lines 15, 47–54).

Approved in the independent source review.

## S4219 · Payout reconciliation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payouts-reconciliation.md` → `raw/stripe-payouts-reconciliation-2026-12-29.md`.

**For Payout reconciliation, what is the concrete task and what limits, prerequisites or decision points affect it?**

To identify transactions in a Stripe automatic payout, open it in the Dashboard, use the reconciliation report or list balance transactions filtered by `payout`. Get the ID from `payout.reconciliation_completed`, List Payouts or your database. Retrieving the Payout alone omits its components. The list defaults to 10 results. Adjust `limit` or use auto-pagination and check every page for a complete match. Compare `source` values with the object ID because the `source` and `payout` filters cannot be combined (December 29, 2026, lines 9–29, 41–53). Connect platforms must use the connected account’s `Stripe-Account` header and its own payout ID. Restricted keys need `balance_read` for connected accounts and also `application_fee_read` for connected accounts when expanding `data.source` on payouts containing application fees, or that expansion might return `403`. Reconcile manual payouts yourself against the account’s transaction history (lines 17–19, 143–156).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both captures describe automatic payout itemization by payout ID, a default of 10 results, optional `data.source` expansion and responsibility for reconciling manual payouts against your own records (November 7, 2026, lines 11–29, 41–51, 85–96 and December 29, 2026, lines 11–29, 41–51, 87–98). November ended with the Ruby example (lines 130–139). December explicitly rules out combining `payout` and `source` filters and directs readers to compare returned source IDs instead (line 53). It also explains how Connect platforms itemize only automatic payouts using `Stripe-Account` and a payout ID from the same connected account. Restricted keys need connected-account `balance_read` and, when expanding `data.source` for payouts containing application fees, connected-account `application_fee_read` to avoid a possible `403`. Platforms reconcile manual payouts against the connected account’s history (lines 143–156).

Approved in the independent source review.

## S4784 · Treasury for platforms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect.md` → `raw/stripe-treasury-connect-2026-12-29.md`.

**For Treasury for platforms, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe overview guides Connect platforms in offering funds storage and separation, bill pay and cash flow management to eligible connected accounts (L7–L9). Request access through sales in every supported region, check the regional preview list and separate feature requirements, and configure the connected account’s required capabilities (L13–L46, L66–L76). For money movement, distinguish funding a financial account, transferring to another account owned by the same entity and paying another recipient (L80–L86).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed only GB in public preview. On December 29, 2026, AT, BE, BG, CY, DE, EE, ES, FI, FR, GR, HR, IE, IT, LT, LU, LV, MT, NL, PT, SI and SK joined GB on that list. AU, CA and US remained in private preview. Both captures directed Connect platforms in all supported regions to contact sales, and December explicitly noted separate feature availability and access requirements (both L13–L46). December added an Issuing integration example for financial account-backed cards while retaining the existing private-preview card guide (November 7 L58–L70, L86 and December 29 L58–L72, L88).

Approved in the independent source review.

## S5013 · Handle webhook versioning

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-webhooks.md` → `wiki/sources/source-stripe-webhooks-versioning.md` → `raw/stripe-webhooks-versioning-2026-12-29.md`.

**For Handle webhook versioning, what is the concrete task and what limits, prerequisites or decision points affect it?**

Upgrade Stripe snapshot webhook endpoints alongside the integration’s API version. Thin notifications are unversioned and require no destination change for API or SDK upgrades. For .NET, Java and Go, match endpoint and SDK API versions for deserialization. Every version before `2024-09-30.acacia` had breaking changes. From that release onward, upgrades within a major release require no integration changes, while new major releases can require code changes (December 29, 2026, L9–L25). Create a disabled endpoint with the same subscriptions and a distinguishing URL query parameter. Use the Dashboard or API for the latest version and the API for other versions. In the Dashboard, deselect **Activate destination** to create it disabled (L27–L35). Process old deliveries and return `200` for ignored new deliveries before enabling the new endpoint. Match the library and address breaking changes before processing new deliveries instead. Stripe recommends temporarily returning `400` for ignored old deliveries to preserve retries if you revert. After success, disable the old endpoint to avoid disrupting integrations that expect `200` and end those retries (L38–L72).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe told readers to disable the new snapshot webhook endpoint after creating it (L35). On December 29, 2026, the guide added the Dashboard option to create it disabled by deselecting **Activate destination** (L35). Both captures allow the Dashboard or API for the latest version and specify the API for other versions. Both retain the same event subscriptions, distinguish deliveries by URL query parameter, process only one version at a time and recommend temporary `400` responses on the old endpoint for rollback retries until it is disabled (November 7 and December 29, 2026, L31–L33, L42–L55, L58–L72).

Approved in the independent source review.

## S4375 · Manage sandboxes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-sandboxes-dashboard-manage.md` → `raw/stripe-sandboxes-dashboard-manage-2026-12-29.md`.

**For Manage sandboxes, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide covers Dashboard management and CLI creation, listing and deletion under an existing live account. Sandbox Administrators, Administrators, Developers and Sandbox Users can create sandboxes, up to five per account. Creators become Super Administrators within their sandbox. Dashboard creation requires a unique name and defaults to copying live settings and inheriting the live API version. A blank sandbox defaults to the latest API version. Choosing a version leaves the live default unchanged (L20–30). Sandbox Administrators can view and update all sandboxes, while Developers can view and update only their own creations (L34–47). For CLI management, authorize and select the parent live account. A sandbox key alone is insufficient (L60–78). Blank CLI creation requires a two-letter country code. Skipped or failed authorization leaves the sandbox in place, so use `stripe login` instead of recreating it. An empty CLI list can mean no sandboxes are authorized for that session under the selected account (L88–120). Administrators, Sandbox Administrators and the owner can delete a sandbox. CLI deletion requires administrative permission beyond write access and confirmation, with `--confirm` required for non-interactive deletion. Deletion permanently removes sandbox data and other team members’ access without deleting the live account (L53–58, L124–140).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described Dashboard management and CLI login to a sandbox (L16, L58–68). December 29, 2026 retains login (L142–152) and adds CLI management of account-owned sandboxes with the parent live account selected. It separates creation from authorization, limits listing to sandboxes authorized for the current session under that account and requires administrative permission and confirmation for irreversible CLI deletion (L60–78, L96–120, L124–140). Both captures allow Sandbox Administrators, Administrators, Developers and Sandbox Users to create up to five sandboxes per account. Dashboard creation still defaults to the live API version when copying settings and the latest version for a blank sandbox. December explicitly says choosing a sandbox version leaves the live default unchanged (November L20–27, December L20–27). Dashboard viewing, updating and deletion permissions remain unchanged (November L34–56, December L34–58). December drops November’s statement that sandbox roles leave test mode access unchanged. The omission alone establishes no change in access (both L34).

Approved in the independent source review.

## S4241 · How quotes work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-quotes.md` → `wiki/sources/source-stripe-quotes.md` → `raw/stripe-quotes-2026-12-29.md`.

**For How quotes work, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard or API to create and send a Stripe price estimate. Finalizing a draft opens it for customer action, with limited edits including expiration, metadata, collection method and some invoice settings. Canceled quotes can’t be accepted (December 29, 2026 L9, L28–31, L35). Acceptance with recurring prices creates a schedule for a future effective date or a subscription otherwise. The first subscription invoice is a draft with `auto_advance` set to `true`. Without recurring prices, acceptance creates an editable draft invoice with `auto_advance` set to `false` (L46–49). Quotes can’t create or update contracts. For negotiated contract billing, create the contract separately through the Contracts API or Dashboard after acceptance (L11).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 directed readers to sign up for Invoicing Plus for one-time invoice quotes and allowed only expiration edits on open quotes (L13–18, L37). December 29, 2026 drops that signup instruction without establishing an eligibility change, adds metadata, collection method and some invoice settings as editable examples, and explicitly requires separate contract creation after acceptance for contract billing (L9–11, L29). The guide now links to management tasks where the earlier capture gave inline procedures, webhook details and PDF streaming instructions (November 7 L55–65, L74–125, December 29 L28–29, L51–56). Both captures distinguish finalization from acceptance and retain the same numbering and billing rules. Recurring prices produce a schedule for a future effective date or a subscription otherwise, with `auto_advance` set to `true` on the first draft subscription invoice. One-time prices alone produce a draft invoice with `auto_advance` set to `false` (November 7 L37–39, L46–53, L69–72, December 29 L29–30, L35–42, L46–49).

Approved in the independent source review.

## S1111 · Incorporation documents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas-incorporation-documents.md` → `raw/stripe-atlas-incorporation-documents-2026-12-29.md`.

**For Incorporation documents, what is the concrete task and what limits, prerequisites or decision points affect it?**

After formation, use the Documents tab in the Atlas Dashboard to view your incorporation documents. You can’t add documents there or edit Atlas-generated ones. Work with a lawyer to change them and keep external amendments in your own records because the Dashboard won’t show them (2026-12-29, lines 9–11). For a C corporation, the standard templates omit non-compete and non-solicit clauses. Significant IP or asset contributions may make Atlas unsuitable. If you want to exclude company-related prior inventions from assignment, consider consulting a lawyer before using Atlas (lines 15, 28, 33). The Delaware LLC inventory includes a Certificate of Formation and an operating agreement (lines 35–42).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both captures direct founders to the Atlas Dashboard after formation and list Forms SS-4 and 8821 for both entity types (2026-11-07, lines 9, 24–25, 38–39 and 2026-12-29, lines 9, 26–27, 40–41). The December guide adds that you can’t add documents or edit Atlas-generated ones, directs you to a lawyer for changes and says to retain external amendments because the Dashboard won’t show them (2026-11-07, lines 9–11 and 2026-12-29, lines 9–13). For C corporations, November warned that excluding any prior inventions might make Atlas unsuitable. December instead suggests consulting a lawyer before using Atlas if you want to exclude company-related prior inventions. The LLC certificate changed in the inventory from Certificate of Incorporation to Certificate of Formation (2026-11-07, lines 31, 37 and 2026-12-29, lines 33, 39).

Approved in the independent source review.

## S4865 · Use apps from Stripe

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-app-integrations.md` → `wiki/sources/source-stripe-use-stripe-apps.md` → `raw/stripe-use-stripe-apps-2026-12-29.md`.

**For Use apps from Stripe, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the December 29, 2026 directory to select a Stripe-maintained integration by software and task, or follow the Marketplace link for partner apps (L9). For Shopify, choose subscriptions for recurring payments or transaction imports for tax reporting and filing (L27, L65). The directory marks three tax integrations as private previews. Campfire covers invoices and credit memos, QuickBooks Online covers invoices and refund receipts, and Rillet covers invoices (L59–L63).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s Tax section listed WooCommerce, BigCommerce and Shopify and marked Shopify public preview (L53–L59). On December 29, 2026, Stripe added Campfire, QuickBooks Online and Rillet as private previews and removed the Shopify preview label (L53–L65). Both captures describe automatic Shopify transaction imports for tax reporting and filing and list Shopify subscriptions separately (November 7 L27, L59 and December 29 L27, L65). The missing label does not establish general availability.

Approved in the independent source review.

## S2611 · Debit connected accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-transfers.md` → `wiki/sources/source-stripe-connect-account-debits.md` → `raw/stripe-connect-account-debits-2026-12-29.md`.

**For Debit connected accounts, what is the concrete task and what limits, prerequisites or decision points affect it?**

To collect funds into its own Stripe balance, a platform responsible for connected-account negative balances can use **Account balances → Pull funds** or `POST /v1/charges` with the connected account ID as `source`. The API returns the platform `Payment`, not a `Charge`. If Stripe bears negative-balance responsibility, use Stripe Billing subscriptions with a customer for each connected account (December 29, 2026, lines 15–19, 56–79). Obtain legally binding consent, use the connected account’s default currency and observe the 100,000 USD or equivalent maximum. An extra cost applies. Going negative requires reserves and a bank account in the debit currency. Stripe might auto-debit the external account depending on country, and an unverified account can cause failure (lines 23–31). Check for same-country use in US, CA, JP, AU, HK or NZ, domestic SEPA coverage including EU countries, the UK, Switzerland and Norway, or a listed platform-to-connected-account corridor of US → HK or AU → NZ (lines 37–52).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the same-region requirement left cross-border eligibility unclear despite a table listing US → HK, AU → NZ and four European rows. Domestic Europe was described as SEPA countries (EU and UK), and the Americas and Asia Pacific lists lacked explicit same-country wording (lines 27, 37–56). On December 29, 2026, Stripe explicitly allowed listed corridors, specified same-country use for US, CA, JP, AU, HK and NZ, and included Switzerland and Norway alongside EU countries and the UK in domestic SEPA coverage. The international table retained only US → HK and AU → NZ (lines 27, 37–52). Platform loss responsibility, consent, additional cost, default currency, the 100,000 USD or equivalent cap and negative-balance safeguards stayed the same (both dates, lines 23–31). The Dashboard steps and API use of the connected account ID as `source` to return a platform `Payment` also stayed the same despite the example placeholder edit (November 7, lines 62–83, December 29, lines 58–79).

Approved in the independent source review.

## S3632 · Send quotes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-quotes.md` → `wiki/sources/source-stripe-no-code-quotes.md` → `raw/stripe-no-code-quotes-2026-12-29.md`.

**For Send quotes, what is the concrete task and what limits, prerequisites or decision points affect it?**

Create a Dashboard quote with a Stripe account for an existing or new customer, select products and an expiration date, then finalize and email the PDF (Send quotes, December 29, 2026, lines 9–14, 21–27, 50–56). You can test quotes in a sandbox. In live mode, finalizing, downloading or accepting quotes for one-time invoices through the Dashboard or API requires Invoicing Plus. Stripe Billing includes live-mode subscription quotes (Renegotiate a quote, December 29, 2026, line 11). Coupons and tax are optional. Apply coupons in draft. If adding tax, choose automatic or manual tax before finalization. Automatic collection requires Stripe Tax setup and a resolvable customer location (Send quotes, December 29, 2026, lines 21–46). Keep the finalized quote `open` until the customer agrees, then convert it to mark it accepted. One-time prices alone produce a one-off draft invoice. Any recurring price leads to an immediate subscription or a future subscription schedule. Immediate starts create a draft invoice with automatic finalization enabled. Timing depends on invoice settings and webhook responses. Trials start in `trialing` (Send quotes, December 29, 2026, lines 54–76).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Send quotes said the preview showed the generated number and the subscription steps equated finalization with acceptance, even though the sending and conversion steps called for customer review and agreement before conversion. It described immediate subscriptions as active and automatic invoice finalization as occurring in 1 hour (lines 29–43, 55–65). On December 29, 2026, the preview uses a placeholder, finalization assigns the number and the quote stays `open` during review. Conversion after agreement records acceptance. The guide adds checks for optional coupons and tax, specifies a schedule for future starts and `trialing` for trials, and makes invoice finalization timing dependent on settings and webhook responses (lines 21–46, 50–60, 70–76). Both captures require a Stripe account, reserve one-off invoices for quotes with only one-time prices and say subscription payment terms determine whether Stripe charges the payment method on file or sends an invoice (Send quotes, November 7, 2026, lines 10, 41–43, 65 and December 29, 2026, lines 10, 60, 76). Renegotiate a quote separately distinguishes sandbox testing from live mode, where finalizing, downloading or accepting one-time invoice quotes through the Dashboard or API requires Invoicing Plus and Stripe Billing includes subscription quotes (December 29, 2026, line 11).

Approved in the independent source review.

## S1102 · Stripe Atlas

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas.md` → `raw/stripe-atlas-2026-12-29.md`.

**For Stripe Atlas, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose a Delaware C corporation or LLC. You can start or resume the Atlas application with an agent or CLI, then review and submit it in the Dashboard (2026-12-29, lines 17–19). Atlas lists a registered agent, EIN filing and pre-EIN Stripe banking and payments immediately after incorporation. Its two-business-day readiness claim does not establish individual approval or timing. Atlas does not provide legal, tax or accounting advice (2026-12-29, lines 9–11 and 50–53).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe Atlas advertised 50,000 USD in partner perks on 2026-11-07 and 200,000 USD on 2026-12-29. Both captures retained 2,500 USD in Stripe credits and the two-business-day readiness claim (line 9 in each). The Delaware entity choices and Dashboard review and submission steps stayed the same (lines 17–19 in each). OpenRouter replaced Mercury as a discount example, without establishing any change in partner availability (line 54 in each).

Approved in the independent source review.

## S4195 · Recurring payments (UPI AutoPay)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-upi-autopay.md` → `raw/stripe-payments-upi-upi-autopay-2026-12-29.md`.

**For Recurring payments (UPI AutoPay), what is the concrete task and what limits, prerequisites or decision points affect it?**

Set up a UPI AutoPay e-mandate for recurring charges within its terms. The customer must authorize setup with a UPI PIN. Stripe handles the initial charge up to five minutes after setup, including an immediate refund of the setup debit with a `SetupIntent` to avoid later AFA (December 29, 2026, lines 13–23). Confirm a recurring `PaymentIntent` to trigger Stripe’s automatic notice and 24-hour wait before charging. The customer must receive the exact amount and a mandate cancellation option by SMS or app at least 24 hours before each recurring charge (lines 18–19, 27–33). In `payment_method_options[upi][mandate_options]`, `amount` defaults to `1500000` (15,000 INR), the automatic charge ceiling. `amount_type` defaults to `maximum` or can be `fixed` for the exact amount. `end_date` defaults to 10 years from creation and allows up to 40 years from now (lines 39–46). For customer-initiated Adaptive Pricing subscriptions, Stripe automatically creates the UPI AutoPay mandate in INR. Omit mandate-specific `Checkout Session` parameters for automatic exchange-rate selection because explicit values take precedence (lines 48–50).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described automatic e-mandate creation for customer-initiated Adaptive Pricing subscriptions in the selected currency if mandates supported it (lines 48–50). On December 29, 2026, the guide specifically names UPI AutoPay subscriptions and specifies automatic mandate creation in INR (lines 48–50). Both captures advise omitting mandate-specific `Checkout Session` parameters for automatic exchange-rate selection because explicit values override automatic ones. Both retain setup PIN authorization, the five-minute initial charge window, the `SetupIntent` debit and immediate refund, the 24-hour pre-debit notice requirement and the 15,000 INR automatic charge ceiling (November 7 and December 29, 2026, lines 17–23, 27–33 and 44–46).

Approved in the independent source review.

## S1110 · Founder equity terms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-atlas.md` → `wiki/sources/source-stripe-atlas-equity-terms.md` → `raw/stripe-atlas-equity-terms-2026-12-29.md`.

**For Founder equity terms, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the 2026-12-29 Stripe Atlas guide, the founder submitting a C corporation application selects each founder’s terms on the Dashboard’s Equity terms page and reviews the summary before submission. Choose 1 to 10 whole years or no vesting. A founder without vesting keeps all shares even after leaving, although investors typically expect vesting (lines 28–53). Only for shares subject to vesting, choose a one-year cliff or no cliff and a start date at incorporation or up to 24 months before the current date. Leaving before the cliff means receiving no stock. Without a cliff, monthly vesting starts immediately. Atlas supports only the listed options (lines 16–17, 55–79).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the founder submitting the Stripe Atlas C corporation application selected one four-, five- or six-year vesting period for the team. The application steps measured a six-month lookback from the current date, while the detailed section measured it from incorporation (lines 28–50, 65–72). On 2026-12-29, the submitting founder can choose 1 to 10 whole years or no vesting independently for each founder. Both passages now specify up to 24 months before the current date, and only founders with vesting need a start date and cliff choice (lines 28–49, 66–73). Both guides describe four years, a one-year cliff and an incorporation-date start as standard, with a no-cliff option for individual founders (2026-11-07 lines 20–26, 54–62 and 2026-12-29 lines 20–26, 55–63).

Approved in the independent source review.

## S3603 · Organization API keys

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-keys.md` → `wiki/sources/source-stripe-keys-organization-api-keys.md` → `raw/stripe-keys-organization-api-keys-2026-12-29.md`.

**For Organization API keys, what is the concrete task and what limits, prerequisites or decision points affect it?**

For operations across multiple Stripe accounts or on the organization itself, create an organization secret key and choose resource-specific read or write permissions. For access to only one account, avoid an organization key. All organization keys use `sk_org` in sandboxes and live mode and require secret-key precautions (December 29, 2026, lines 9–34). Every request requires `Stripe-Version`, which Stripe SDKs set automatically. Only requests targeting a specific account require `Stripe-Context`. Use the standalone account ID or the platform and connected account IDs separated by `/` (lines 38–43, 63–70). An organization key can create a `PaymentIntent` for a member account, but client-side operations require an existing account-specific publishable key (line 72).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s header rules required `Stripe-Version` for every organization-key request and `Stripe-Context` for account-specific requests, although the closing sentence suggested both were always required (lines 25–26, 40–41, 66). On December 29, 2026, the closing sentence confirms the same conditional context rule and universal version requirement, resolving the ambiguity (lines 27–28, 68–70). Both captures allow resource-specific read or write permissions. December explicitly says to choose permissions at creation and identifies both organization-level and account-level key options on the organization’s API keys page (November 7, lines 13–19, December 29, lines 13–21).

Approved in the independent source review.

## S4373 · Sandboxes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-sandboxes.md` → `raw/stripe-sandboxes-2026-12-29.md`.

**For Sandboxes, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe sandboxes to test an integration without affecting live payments or moving money. Choose general sandboxes for new integrations, separate local development from CI, and use the test mode sandbox for existing dependencies or unsupported required features (December 29, 2026, L9–11, L21). CLI creation, listing and deletion apply to an existing live account. Dashboard actions depend on permissions, and managing users or API keys requires opening the sandbox first (L28–32). You can’t test IC+ pricing or connect a Connect platform’s sandbox to connected account sandboxes (L40–41).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe directed coding agents to install the CLI with `npm i -g @stripe/cli` and described CLI testing (L13, L24). On December 29, 2026, it directed agents to use the operating system’s installation script and open a new terminal, retained CLI testing and added instructions for creating, listing and deleting sandboxes under an existing live account (L13, L24, L30–32). Both guides describe anonymous provisioning with working API keys and no registration using `stripe sandbox create --help`, but neither demonstrates successful creation (L13 in both). Environment selection and the IC+ pricing and Connect restrictions stayed the same (November 7, L11, L36–37 and December 29, L11, L40–41).

Approved in the independent source review.

## S2891 · Set up the no-code customer portal

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-customer-management-activate-no-code-customer-portal.md` → `raw/stripe-customer-management-activate-no-code-customer-portal-2026-12-29.md`.

**For Set up the no-code customer portal, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 guide, Connect platforms using indirect charges with `on_behalf_of` set must use the API-based portal. For no-code setup, click **Activate link** in Customer portal settings, choose whether customers can update payment methods, change plans or cancel subscriptions, and share the link. Stripe emails a session link to the customer after they enter their saved address (lines 13–19, 23). Stripe matches `contact_email` for Accounts v2 or `email` for Customers v1. For duplicate addresses it selects the most recently created matching customer with an active subscription. If the email fails to arrive, check the saved address. Customers can edit a prefilled login field but cannot change their saved address through the link (lines 25–28, 35–39).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe located **Activate link** under **Ways to get started**, referred generally to configuration options and recommended Dashboard search to troubleshoot missing login emails (lines 15–30). On December 29, 2026, Stripe points directly to Customer portal settings, lists payment method updates, plan changes and cancellations as choices, and explains how to check or edit the saved address in Customers (lines 17–28). Both guides retain emailed session links, selection of the most recently created matching customer with an active subscription for duplicate addresses, and the API-based portal requirement for Connect indirect charges with `on_behalf_of` set (November 7, lines 23–29, 39–41 and December 29, lines 13–19, 25–28).

Approved in the independent source review.

## S4217 · Multi-currency settlement

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payouts-multicurrency.md` → `raw/stripe-payouts-multi-currency-settlement-2026-12-29.md`.

**For Multi-currency settlement, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide describes how an account can accrue balances and receive payouts in up to 18 supported currencies in AE, AU, CH, EU, GB, GI, HK, LI, NO, SG and US. Connect platforms offering settlement to connected accounts have separate guidance (L9–27). Enable currencies in settlement settings or manage them with `settlement_currencies` on the Balance Settings API, whose linked reference selects `2026-10-28.preview`. Accept payments presented in each currency to accrue a balance. Confirm and save each Dashboard change. You cannot disable the default settlement currency (L29–35). Add a separate supported matching-currency bank account through Payout settings. Manual or automatic payouts require the currency’s minimum balance and follow the configured schedule (L37–43). Stripe charges the applicable non-primary currency fee at settlement. The linked table’s rates, bank-account countries and minimum amounts are absent from the capture (L45–48).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed 10 locations and described currency setup through Balances or Payout Settings (L13–26, L30–32). On December 29, 2026, Stripe added GI to the list, directed readers to settlement settings to select, confirm and save currency changes, and documented disabling each additional currency while retaining the default. Payout settings remains the bank-account route (L13–27, L29–39). Both guides retain the 18-currency ceiling, presentment prerequisite, `settlement_currencies` API option linked to `2026-10-28.preview`, separate matching bank accounts, per-currency payout minimums, manual or automatic schedules and applicable non-primary fees at settlement. The schedule link now points to general payouts guidance instead of Connect guidance (November 7 L9–11, L30–45, December 29 L9–11, L31–48).

Approved in the independent source review.

## S3602 · Managed API keys

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-keys.md` → `wiki/sources/source-stripe-keys-managed-api-keys.md` → `raw/stripe-keys-managed-api-keys-2026-12-29.md`.

**For Managed API keys, what is the concrete task and what limits, prerequisites or decision points affect it?**

Installing a supported hosting integration lets the platform create, configure and manage Stripe API keys. The guide invites account owners to enter their email address to request preview access (2026-12-29, lines 9–11, 19–24 and 26–28). Owners must secure the keys on their server, can’t reveal them and should create secret keys with permissions if they need additional keys they manage themselves (lines 13–15). Expiring a key immediately revokes access through it without removing the integration. Uninstalling the app lets owners expire the keys immediately or retain responsibility for active keys until they expire them (lines 40–43).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For additional Stripe API keys that account owners manage themselves, the 2026-11-07 guide recommended restricted API keys (line 15). The 2026-12-29 guide recommends creating secret keys with permissions and links to the creation instructions (line 15). Both guides say owners can’t reveal managed keys, can enter their email address to request preview access and can expire a key immediately without uninstalling the integration. Uninstalling still allows owners to keep keys active under their responsibility until they expire them (2026-11-07 and 2026-12-29, lines 15, 26–28 and 40–43).

Approved in the independent source review.

## S3104 · Global Payouts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-money-movement.md` → `wiki/sources/source-stripe-global-payouts.md` → `raw/stripe-global-payouts-2026-12-29.md`.

**For Global Payouts, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Global Payouts to pay third parties in more than 100 markets through bank networks, debit cards or crypto wallets. Stripe recommends it for businesses already licensed to move money themselves. Treasury is required. Check activation, fund the financial account, collect recipient information, then send and monitor payouts (December 29, 2026, lines 7–9 and 20–28). The guide lists GB and US for sending and 22 other countries for private-preview requests. If Global Payouts is unavailable in your region, you can pay sellers abroad through Connect by configuring their connected accounts as merchants of record using direct charges or indirect charges with `on_behalf_of` (lines 30–68).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe described Global Payouts as reaching more than 160 markets on November 7, 2026 (lines 7 and 27) and more than 100 on December 29, 2026 (lines 7 and 27). The revised wording does not establish that specific markets were removed. December adds a Connect option where Global Payouts is unavailable. To pay sellers abroad, configure their connected accounts as merchants of record using direct charges or indirect charges with `on_behalf_of` (November 7, lines 30–39, December 29, lines 30–41). Both guides require Treasury, list GB and US as sender countries and allow businesses in the same 22 other countries to request private-preview access (November 7, lines 24–28 and 30–64, December 29, lines 24–28 and 30–64).

Approved in the independent source review.

## S4242 · Renegotiate a quote

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-quotes.md` → `wiki/sources/source-stripe-quotes-clone.md` → `raw/stripe-quotes-clone-2026-12-29.md`.

**For Renegotiate a quote, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide explains how to copy a finalized quote into an editable draft. For an open quote, choose **Revise quote** or create a quote with `from_quote[quote]` and `from_quote[is_revision]=true`. Finalizing the revision automatically cancels any related open quote, leaving at most one open in the family. Accepting it cancels all other revisions (L9, L15–36). To leave the original unaffected, independently duplicate a draft, open or accepted quote through the Dashboard or API (L40–59). Sandbox testing is available. Finalizing, downloading or accepting live-mode one-time invoice quotes through either channel requires Invoicing Plus. Stripe Billing includes live-mode subscription quotes (L11).

PASS · Q1 concerns renegotiating a Stripe quote. An open quote can be revised as a linked draft using the Dashboard or Quote Create with `from_quote.is_revision=true`. Finalization cancels any related open quote, and acceptance cancels all other revisions. Independent duplication supports draft, open and accepted quotes without affecting the original. The answer correctly distinguishes sandbox testing, Invoicing Plus requirements for specified live-mode one-time invoice actions and Stripe Billing coverage for live-mode subscription quotes. December 29, 2026 L9–11, L15–36 and L40–59 support these claims.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe linked open-quote revisions to Quote Update and said `revision=true`, while the example posted to `/v1/quotes` with `from_quote[is_revision]=true` (L15, L27–33). On December 29, 2026, the instructions explicitly say to create a quote with `from_quote.is_revision` set to `true`, resolving the mismatch without changing the example (L15, L27–33). December adds that Stripe Billing includes live-mode subscription quotes. Both captures allow sandbox testing and require Invoicing Plus to finalize, download or accept live-mode one-time invoice quotes through the Dashboard or API (November L9, December L11). Both retain the one-open-quote limit, automatic cancellation on revision finalization and cancellation of all other revisions on acceptance. Independent duplication still leaves the original unaffected (both L36, L40–59).

PASS · Q2 concerns changes to the quote revision instructions and plan coverage. November 7, 2026 L15 and L27–33 linked to Quote Update and named `revision=true` despite the creation example. December 29, 2026 L15 and L27–33 align the instructions with that unchanged example. December L11 adds subscription coverage while retaining the sandbox and one-time invoice qualifications from November L9. Both captures at L36 and L40–59 establish the unchanged revision limits, cancellation effects and independent duplication behavior.
