# S56 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S4031 · Build a mobile integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-inapp-payments.md` → `wiki/sources/source-stripe-payments-mobile-quickstart.md` → `raw/stripe-payments-mobile-quickstart-2026-12-29.md`.

**For Build a mobile integration, what is the concrete task and what limits, prerequisites or decision points affect it?**

Build an iOS or Android checkout with `PaymentSheet`. The December 29, 2026 guide directs the server to look up prices independently of client amounts, create a `PaymentIntent` with amount and currency and return its client secret. The app requests it when the view loads and uses it to present the sheet (L105–112, L135–157, L1525–1537, L1699–1722, L2294, L2354–2358, L2704). The guide states iOS 13+ without pinning an iOS SDK release and Android 6.0+ (API 23+), showing `stripe-android` 24.2.0. Production apps must fetch the publishable key from their server, and requests using the public sample key must exclude personal information (L2081–2083, L2330–2350, L2686–2700). If delayed methods are enabled, checkout completion can precede settlement or further customer action. The server must listen for payment outcomes through webhooks and fulfill after payment succeeds (L2404–2406, L2846–2848).

PASS · Q1 concerns native iOS and Android checkout using PaymentSheet and a server-created PaymentIntent. The server controls prices, creates the intent with amount and currency and returns its client secret. The app requests it when the view loads and presents PaymentSheet. December 29, 2026 supports this at L105–112, L135–157, L1525–1537, L1699–1722, L2294, L2354–2358 and L2704. The guide states unversioned iOS 13+ guidance and Android 6.0+ (API 23+), illustrates stripe-android 24.2.0, requires production publishable keys from the server and prohibits personal information with the public sample key (L2081–2083, L2330–2350, L2686–2700). Delayed methods require server webhook monitoring, with fulfillment after payment success (L2404–2406, L2846–2848).

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 specified Android 5.0 (API 21+) and illustrated `stripe-android` and `stripecardscan` 23.25.1 (L2416, L2651–2658). December 29, 2026 specifies Android 6.0 (API 23+) and illustrates both at 24.2.0 (L2435, L2686–2693). The local development example now requires Stripe CLI v1.51.0+ and adds `--all-snapshot` to the forwarding command. The production example now uses `npm run build` instead of `npm build` (November L2103–2120, December L2103–2123). Both dates retain the unversioned iOS 13+ guidance, server-created `PaymentIntent`, client-secret handoff and server webhook requirement for delayed methods (November L2275, L2311–2315, L2385–2387, December L2294, L2330–2334, L2404–2406). December’s definition mentions some v2 Accounts, but both captures already describe saving payment details to a customer-configured Account after success (November L2433–2445, December L2452–2464).

PASS · Q2 concerns changes to the same mobile checkout quickstart. November 7, 2026 documented Android API 21+ and illustrated both Android dependencies at 23.25.1 (L2416, L2651–2658). December 29 documented API 23+ and illustrated both at 24.2.0 (L2435, L2686–2693). The development example adds Stripe CLI v1.51.0+ and --all-snapshot, and the production example changes npm build to npm run build (November L2103–2120, December L2103–2123). The iOS guidance, PaymentIntent creation, client-secret handoff and conditional webhook requirement remain unchanged (November L2275, L2311–2315, L2385–2387, December L2294, L2330–2334, L2404–2406). December expands the customer definition to mention some v2 Accounts. Both captures already describe attaching payment details to a customer-configured Account after success (November L2433–2445, December L2452–2464).

## S2530 · Stripe CLI reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-reference.md` → `raw/stripe-cli-2026-12-29.md`.

**For Stripe CLI reference, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the December 29, 2026 Stripe CLI reference to select an authorized account, create test data and forward events to a local application. For CLI versions newer than v1.50.0, an Administrator or IAM Admin must enable CLI access for the selected account and environment before browser authentication. `switch` with an authorized account ID defaults to a sandbox unless you specify `--live` (lines 210–218, 418–434). Logged-in sandbox creation copies live settings and data by default. Logged-out API-key users get Dashboard management. Without credentials, provide either `--email` or `--from-git` with Git email configured and claim within seven days. Temporary keys allow 1,000 requests per fixed three-day window and 50 per second, both per key (lines 316–354). `logs tail` is sandbox-only. `trigger` creates API objects and can generate additional events (lines 505–511, 712–724). For `--forward-to` or `--forward-connect-to`, select event names with `--events` or a format with `--all-snapshot` or `--all-thin`. Use separate URLs for snapshot and thin payloads. Both your account and connected accounts are included by default. `--events-from @accounts` restricts receipt to connected accounts (lines 606–643). Resend a connected-account event from the last 30 days with `--account`, never `--stripe-account`, to the local Connect endpoint for a running listener or a specified platform Connect endpoint subscribed to that type (lines 915–956).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, logged-in `sandbox create` opened Dashboard management. On December 29, 2026, it creates an account sandbox copying live settings and data by default. Logged-out API-key users get Dashboard management. The seven-day claim window remains for credential-free creation (November lines 208–224, December lines 316–336). November documented snapshot listening by default, separate thin flags and a URL-only forwarding example. December requires explicit forwarding selection, accepts both formats through `--events`, rejects `*` and limits each URL to one format. The 30-day resend limit and `--account` for Connect remain (November lines 709–746, 781–785, 992–1004, December lines 606–643, 668–675, 915–929).

Both captures describe preview financial-account transfers for eligible US and UK businesses in the same currency, USD, GBP or USDC. Senders need a funded Stripe Treasury financial account. Recipients need a Treasury financial account or a payout-enabled bank account linked to their Stripe profile. November used `--agent` or `--json` followed by `--yes`. December uses `--format json --dry-run` for review. Both require agents to review the source financial account, recipient, amount, currency, fee, delivery timing, internal note and memo with the user before submission. Under December's instructions, after the user confirms, remove `--dry-run`, explicitly pass the selected `--financial-account` and preserve the exact recipient, amount and currency. If `confirmation_required` returns, review the returned details with the user before rerunning the same command with `-y` (November lines 2451–2479, December lines 2497–2505, 2540–2549).

Both captures distinguish two approval paths. With `approval_url` and `next_step.command`, wait for the user to confirm approval and run the exact returned command. A resume checks once. If pending, return the link and wait. Resumable requests expire after five minutes. Rejection or expiry sends nothing. Never reuse that approval ID. Start a new transfer from the review step only if the user explicitly asks to start over. With `approvals_dashboard_url` and no `next_step`, Stripe sends automatically after approval. Do not rerun or poll (November lines 2481–2486, December lines 2551–2556).

December also documents a configured payment link when the sender lacks an eligible financial account or the recipient lacks transfer setup. Insufficient funds or currency errors alone do not qualify. Returning or opening the link or using `-y` does not pay. Transfer arguments do not carry over. The user enters the amount, checks the currency and completes Checkout (December lines 2532–2536).

November documented `terminal quickstart` for the Verifone P400. December says the command is no longer included and directs readers to simulated-reader testing (November lines 1687–1704, December lines 1822–1826). November excluded command arguments and any Stripe account data from telemetry. December lists some arguments, flag names, the active Stripe account ID, a locally generated identifier and API request IDs. Both exclude credentials and flag values (November lines 2751–2771, December lines 2817–2836).

Approved in the independent source review.

## S3316 · Elements with the Checkout Sessions API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout.md` → `raw/stripe-js-custom-checkout-2026-12-29.md`.

**For Elements with the Checkout Sessions API, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Checkout Session client secret or a promise resolving to it in the options object for `stripe.initCheckoutElementsSdk` to compose Elements or `stripe.initCheckoutFormSdk` to initialize a single embedded form (2026-12-29, 13–22, 101–110, 1768–1779). Enable `phone_number_collection.enabled` for external phone updates, confirm-time `phoneNumber` or a required phone field with `fields.phone` set to `always` on one Address Element. Confirmation fails if an `updatePhoneNumber` value remains while a mounted Address Element collects the number. Clear it with `updatePhoneNumber(null)` before using the Element's value and omit confirm-time `phoneNumber`. Without a mounted Address Element collecting the number, that option overrides the action value. Express Checkout payments take the number from the wallet instead of the action (303–311, 451–456, 1364–1371, 1431–1438). Validate mounted inputs separately from `canConfirm`, which is false for missing or invalid required data and, in Stripe.js Endive and later, during confirmation or pending asynchronous updates. Before confirming, read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` or confirmation throws. Check `status.paymentStatus` when `status.type` is `complete` because processing can still be underway (409–431, 560–561, 983–994).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 both Stripe.js Checkout SDK signatures marked `options` optional and confirm-time `phoneNumber` overrode the action value without a stated Address Element exception (15, 103, 303–307, 447–450). On 2026-12-29 the signatures require `options` and both phone inputs require `phone_number_collection.enabled` to be true on the Session. Confirmation fails if an `updatePhoneNumber` value remains when a mounted Address Element collects the number at confirmation. Clear that value with `updatePhoneNumber(null)` before using the Element's value and omit confirm-time `phoneNumber`. Without a mounted Address Element collecting the number, the confirm option overrides the action value (15, 103, 303–311, 451–456, 1364–1371, 1431–1438). November described Express Checkout `maxRows` zero as unlimited (1398–1402). December specifies one row at zero with automatic overflow and directs integrations to use `overflow: 'never'` without a positive row limit to show every button (1479–1483). Both captures restrict `checkoutForm.setView` to the private-preview `compact` layout. November required a positive index into the form change event's `views` array with `enabled` true (1823–1833). December permits a nonnegative index with `canNavigate` true (1918–1928). December also resolves November's mixed PaymentIntent and Checkout Session ordering guidance by checking both ordering rules against the Session, and documents `availablepaymentmethodschange` on initial render and subsequent changes to the available methods for Payment and Express Checkout Elements (November 1183–1189, 1968–1997 and December 1248–1254, 2088–2093). Both captures require reading and displaying the total before confirmation and return a `runServerUpdate` error if the update function remains unresolved after 20 seconds (November 427, 508 and December 431, 514).

Approved in the independent source review.

## S3756 · [Deprecated] Card Element quickstart

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-payments-card-element.md` → `raw/stripe-payments-card-element-2026-12-29.md`.

**For [Deprecated] Card Element quickstart, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide shows how to accept cards with the legacy integration. Stripe strongly recommends Payment Element even for cards. Your server creates a PaymentIntent that tracks failed attempts and limits charging to once per Intent, then returns its client secret for client confirmation (L9–15, L179–181). Web clients request it on page load, native iOS and Android on view load, and React Native when the customer taps Pay. The iOS guide specifies iOS 13 or later (L209–211, L517–519, L545–559, L1850–1864, L2410–2416). On web, load Stripe.js directly from `js.stripe.com`, never bundle or self-host it, and initialize with a publishable key. Connect users who set `on_behalf_of` on a PaymentIntent or SetupIntent must match it in Elements using `onBehalfOf` (L237–257). On submission, call `confirmCardPayment()` with the client secret and Card Element. Stripe prompts for authentication when required. Show decline errors for another-card retries and use the recommended webhook for fulfillment after success (L287–303, L2488–2490).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 installation instructions went straight from library setup to PaymentIntent creation. December 29, 2026 adds Dashboard → Developers → API keys (November L17–165, December L17–181). The Objective-C sample now decodes the server response instead of reading `clientSecret` from the request dictionary, Android Java expands `PayCallback` into an inline callback showing failure handling and client-secret extraction, and React Native adds an example `items` body to its previously bodyless POST (November L955–975, L1850–1852, L2343–2350 and December L986–1007, L1911–1930, L2438–2446). Sample Stripe dependencies move from Node `^23.0.0` and `23.0.0`, Python `16.0.0` and Go `v87.0.0` to `^23.4.0` and `23.4.0`, `17.2.0` and `v87.3.0` respectively (November L596, L609, L736, L874 and December L628, L641, L768, L905). These are example changes. Both captures deprecate Card Element, recommend Payment Element, and instruct the server to return the PaymentIntent client secret for confirmation on the client. React Native still requests the Intent on Pay (November L11–15, L165, L2317–2321 and December L11–15, L181, L2412–2416).

Approved in the independent source review.

## S1044 · Types of events

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-thin-events.md` → `wiki/sources/source-stripe-api-v2-core-events-event-types.md` → `raw/stripe-api-v2-core-events-event-types-2026-12-29.md`.

**What exact operation does Types of events document and what scope or prerequisite matters to a caller?**

Use this reference to select public thin event names by trigger for `/v1` and `/v2` resources. It documents no REST request operation. When processing an unversioned thin notification, your integration must fetch the versioned event from the API or the resource’s current state. Stripe sends the two `v1.account.application` authorization and deauthorization events only to the related application (2026-12-29, lines 7, 11–12, 419–429).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 catalog listed 326 thin event types (lines 11–336). It already listed `v1.payment_intent.amount_capturable_updated` for funds available to capture but lacked the specific `requires_capture` and `requires_reauthorization` event names (lines 185–192). The 2026-12-29 catalog retained all 326 types and added 151 (lines 11–487). It distinguishes `v1.payment_intent.requires_capture` for an authorization ready to capture from `v1.payment_intent.requires_reauthorization` for one that needs renewal before capture. Use `v1.payment_intent.succeeded` for completed payment (lines 289–298). Both captures require fetching the versioned event or current resource state during thin event processing (line 7). The additions establish no rollout date or account eligibility.

Approved in the independent source review.

## S2705 · Marketplace quickstart

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-transfers.md` → `wiki/sources/source-stripe-connect-marketplace-quickstart.md` → `raw/stripe-connect-marketplace-quickstart-2026-12-29.md`.

**For Marketplace quickstart, what is the concrete task and what limits, prerequisites or decision points affect it?**

The platform creates a connected recipient, requests `stripe_balance.stripe_transfers`, sends the recipient through hosted onboarding and creates Products and Prices on the platform. Check outstanding requirements and capability status separately from the return redirect. The v2 Account Link example still passes `configurations` without naming its API version, a compatibility concern for `2026-09-30.endive` and later identified in the earlier chapter (2026-12-29 lines 176–268, 2284–2316). The introduction covers one-time hosted Checkout. The Node server also selects subscription mode for recurring Prices, sets the connected destination and illustrates a 10% subscription fee or a fixed one-time `application_fee_amount` of 123. Next.js only adds routing with `accountId`. These are sample values and the success page and webhook stubs do not confirm fulfillment (2026-12-29 lines 11, 26–43, 122–175, 269–335, 2057–2094, 2334–2366).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 Node used `application_fee_amount` of 123 for both modes and Next.js only added `payment_intent_data` when `accountId` was present. On 2026-12-29 both show `subscription_data.application_fee_percent` of 10 for subscriptions and retain `payment_intent_data.application_fee_amount` of 123 for one-time payments. The connected destination and Next.js account-ID condition remain unchanged. The prose now explicitly distinguishes fixed and percentage fees (2026-11-07 lines 244–283, 2055–2083, 2311–2317 and 2026-12-29 lines 296–335, 2057–2094, 2338–2344). Ruby and Next.js now write `stripeAccount` on Prices to match their existing search filters. Ruby’s thin example now checks `v2.core.account.created` in place of `v2.account.created`. These are documentation and sample changes, with no evidence of a rollout (2026-11-07 lines 341–363, 439–448, 542–566, 1998–2042 and 2026-12-29 lines 339–361, 437–446, 540–565, 1999–2043).

Approved in the independent source review.

## S4149 · Build a customized payment page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-elements-quickstart.md` → `raw/stripe-payments-quickstart-2026-12-29.md`.

**For Build a customized payment page, what is the concrete task and what limits, prerequisites or decision points affect it?**

Create a Checkout Session on your server with a secret or restricted key and `ui_mode=elements`. Choose `payment` for one-time purchases, `subscription` for recurring prices or `setup` to save details without an initial payment. In production, validate requests and payment-method configuration, enforce access controls and limit repeated creation before returning the client secret. Host a return page with `{CHECKOUT_SESSION_ID}` in its URL (December 29, 2026, L177–203). Use a publishable key and load Stripe.js from `js.stripe.com` without bundling or self-hosting it. Confirm through `actions.confirm()` after `checkout.loadActions()` in HTML or `checkout.confirm()` once `useCheckoutElements()` succeeds in React (L7, L207–249, L1302–1315). Immediately retrieve the Session through your server on return. For delayed methods, the React example’s `complete` success message is insufficient to grant paid access. Check payment status, verify webhook signatures before acting and fulfill after payment succeeds (L321–330, L1374–1389, L1700–1702).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 required server-side creation and equated `complete` with payment success. December 29, 2026 added production request and payment-method validation, access controls and limits on repeated creation before returning the secret. It now says payment can still be processing at `complete` and calls for payment-status checks and signature-verified webhook handling before granting delayed-payment access (November L161–165, L301–308 and December L177–185, L321–330). Both retained HTML and React client confirmation, an immediate return lookup and fulfillment after payment success. Both React examples still select the success message from Session status alone (November L7, L301, L1355–1375, L1681–1683 and December L7, L321, L1371–1391, L1700–1702). December also documents mounting Elements during loading and guards React submission until Checkout is available, replacing November’s early loading and error returns (November L217, L1280–1299 and December L237, L1302–1315). The optional local webhook forwarding example added `--all-snapshot` and specifies Stripe CLI v1.51.0 or later (November L1650–1653 and December L1666–1672).

Approved in the independent source review.

## S3137 · Industry metadata

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-industry-metadata.md` → `wiki/sources/source-stripe-industry-metadata.md` → `raw/stripe-industry-metadata-2026-12-29.md`.

**For Industry metadata, what is the concrete task and what limits, prerequisites or decision points affect it?**

Merchants using PaymentIntents for car rental (MCCs 3351–3441, 7512, 7513, 7519), lodging (3501–3999, 7011), travel agencies (4722) or flights (4511) send booking data through `payment_details` for Visa, Mastercard, Amex, Discover or Klarna. Relevant data is required for card-network compliance and might improve Klarna authorization and risk assessment. Card transactions don’t support passing cruise data. Flight data uses `2026-07-29.preview` or a later preview header, and card flights require private-preview enablement through the account team or Stripe support (2026-12-29 lines 9–41, 162–172). Use general and payment-method-specific fields. Card networks receive only the first entry per vertical, so use separate PaymentIntents for multiple card bookings. Klarna processes all entries (lines 45–69). Supply the data at creation, update, confirmation or capture. Each update replaces the whole hash and must be valid for the method. Changes end at capture. The manual examples also allow for automatic confirmation or capture, and sandbox tests cannot establish interchange qualification or Klarna outcomes (lines 379–387, 534, 675, 899–909).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe presented `2026-07-29.preview` or a later preview header for industry metadata generally and labeled cards private preview and Klarna public preview (lines 9–11, 43–45). On 2026-12-29, the same header instruction appears specifically under Flight, and the general preview labels are absent (lines 5–15, 39–41, 162–172). Neither omission establishes a rollout or whether other verticals can omit the header. Both guides exclude cruise data for cards and require the account team or Stripe support to enable private-preview card flight data (2026-11-07 lines 45, 205–207 and 2026-12-29 lines 41, 170–172). The first-entry rule for cards, all-entry processing for Klarna, full `payment_details` replacement and capture cutoff also remain unchanged (2026-11-07 lines 57–65, 530, 818 and 2026-12-29 lines 53–61, 387, 675).

Approved in the independent source review.

## S1245 · Subscription schedules

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-schedules.md` → `wiki/sources/source-stripe-subscriptions-schedules.md` → `raw/stripe-billing-subscriptions-subscription-schedules-2026-12-29.md`.

**For Subscription schedules, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard or API to create a subscription through a schedule or attach one to an existing subscription. Stripe applies sequential phases automatically, with only one active at a time and up to 10 current and future phases combined (2026-12-29, lines 9–23, 47 and 433). For an API update, resend every current and future phase and all settings to retain. Stripe unsets omitted phase parameters and applies active-phase edits to the subscription. For a Dashboard tier change, replace the old price in the future phase and keep unrelated items to avoid unintentionally billing both tiers (lines 318–320 and 367–375). Release the schedule to keep an existing subscription running. Canceling the schedule also cancels the associated subscription (line 293).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the Accounts v2 customer guidance named Connect users under general availability. On 2026-12-29, it names Connect and Global Payouts. Both describe public preview for other Stripe users and require preview participants to specify a preview version in code (line 243 in both). The November guide included worked use cases inline (lines 19 and 513–989), while December links to a separate Use cases page (line 19). Both retain the 10-current-or-future-phase limit and require API callers to resend all current and future phases and previously configured phase settings they want to keep (lines 318–320 and 433 in both).

Approved in the independent source review.

## S4117 · Payment method support

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payment-method-support.md` → `raw/stripe-payments-payment-methods-payment-method-support-2026-12-29.md`.

**For Payment method support, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 matrix to select a payment method for the business location, customer country and presentment currency, then check the product, Checkout mode and API capabilities. Verify the particular currency pairing and method terms separately. A platform’s connected accounts can have different eligibility requirements (lines 11–29, 78–84, 214–236). For redirect-based custom methods, use the Checkout Sessions API with Payment Element and a saved method for invoice collection. Customers can’t add one on the hosted invoice page or switch an existing subscription to one in Customer Portal. Displaying a custom method directly in your form excludes Checkout, and both integrations exclude Payment Links (lines 351–360).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 listed custom methods together. December 29, 2026 separates form display from redirects, limits Checkout to redirects and retains the Payment Links exclusion for both (November lines 345–353, December lines 351–360). BLIK and Pay by Bank expand business locations while retaining PLN for Polish customers and EUR/GBP for customers in FI, IE and GB respectively (both lines 44, 61). December removes BLIK’s two Elements exclusions and deferred creation warning, while Bancontact `setup_future_usage` changes from saving SEPA Direct Debit details to Unsupported. Bancontact SetupIntents remain Unsupported (November lines 106–112, 239–247, December lines 108–114, 244–252). Mobile Payment Element switches from Unsupported to Supported for Instant Bank Payments/ACH and the reverse for New Zealand BECS (both lines 90, 93). SeQura adds `send_invoice` Subscriptions while Checkout remains payment-only. Vipps adds `send_invoice` Invoicing. GCash appears in private preview with invite-only Connect and payment-only Checkout. WeChat Pay moves from Unsupported on Mobile Payment Element to private preview for one-time Android mobile web payments only, with access requested through Stripe Support. Removing the Japan Terminal warning does not confirm availability there (November lines 136–140, 190–209, December lines 138–142, 192–212).

Approved in the independent source review.

## S3654 · Authenticate with 3D Secure

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-3d-secure.md` → `wiki/sources/source-stripe-3d-secure-authentication-flow.md` → `raw/stripe-payments-3d-secure-authentication-flow-2026-12-29.md`.

**For Authenticate with 3D Secure, what is the concrete task and what limits, prerequisites or decision points affect it?**

Integrate 3DS into checkout and check whether the issuer requires customer action. Stripe can trigger 3DS automatically. To request it manually, set `payment_method_options[card][request_three_d_secure]` at PaymentIntent or SetupIntent creation or confirmation, or at Checkout Session creation. This overrides dynamic 3D Secure Radar rules on that PaymentIntent, SetupIntent or Checkout Session. Mandatory authentication rules still apply, the issuer decides the flow and the API cannot disable 3DS (2026-12-29, lines 54–58, 90–94 and 137–145). When creating Indian e-mandates for off-session payments, only `authenticated` passes, even though `attempt_acknowledged` can allow other charges to proceed. Check the updated PaymentIntent after authentication. `succeeded` confirms payment, `requires_capture` awaits capture and `requires_payment_method` after authentication failure calls for another method or reconfirmation to retry 3DS (2026-12-29, lines 72–80 and 258).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the guide described the exception for creating Indian e-mandates for recurring payments. On 2026-12-29 it describes creating them for off-session payments. Both say every result other than `authenticated` fails at mandate creation, even where ordinary authorization could otherwise proceed. The revised wording does not establish a rollout or a change in enforcement (both captures, lines 74–78). December replaces the inline legacy name for `requires_action` with a description of pending action, while retaining both pre-2019-02-11 status aliases elsewhere. The Android glossary adds some v2 Account objects, with the same five-minute minimum timeout and error below it. The status history and fraud prevention links changed destinations (both captures, lines 159, 230, 358 and 540).

Approved in the independent source review.

## S4116 · Payment method support for Connect platforms and marketplaces

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payment-method-connect-support.md` → `raw/stripe-payments-payment-methods-payment-method-connect-support-2026-12-29.md`.

**For Payment method support for Connect platforms and marketplaces, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the December 29, 2026 Stripe Connect guide to check the method against country, business type, account type and charge type (line 9). Online marketplaces and platforms must request Alma access through the Dashboard. The guide lists destination charges, separate charges and transfers, direct charges and `on_behalf_of` as supported (lines 89–99). For MB WAY direct or `on_behalf_of` charges, the connected account must be in a supported business location with `mb_way_payments` active. Turning on MB WAY on the platform neither requests nor activates that capability. Full-Dashboard accounts can enable it themselves, and the platform can verify `active` through account webhooks or APIs. For Express or non-Stripe-hosted dashboards, the platform requests the capability through the Capabilities API (lines 244–256).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Alma guide limited Dashboard onboarding to online marketplaces and excluded platforms that enable other businesses to accept payments directly. On December 29, 2026, it includes platforms in the request process. Both tables support destination charges, separate charges and transfers, direct charges and `on_behalf_of` (both dates, lines 89–99). Both MB WAY sections cover all charge types and retain self-enablement for full-Dashboard accounts and platform capability requests for Express or non-Stripe-hosted dashboards. December explicitly requires a supported connected-account business location and active `mb_way_payments` for direct or `on_behalf_of` charges and explains that platform enablement does neither the requesting nor the activation (November 7, 2026, lines 244–254, December 29, 2026, lines 244–256). These captures document guidance changes without establishing rollout dates.

Approved in the independent source review.

## S1172 · Set up a subscription with BECS Direct Debit in Australia

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-au-becs-debit.md` → `wiki/sources/source-stripe-subscriptions-becs-debit.md` → `raw/stripe-billing-subscriptions-au-becs-debit-2026-12-29.md`.

**For Set up a subscription with BECS Direct Debit in Australia, what is the concrete task and what limits, prerequisites or decision points affect it?**

To charge a recurring AUD Price through Australian BECS Direct Debit, enable the payment method in the Dashboard and create a SetupIntent on the server. The 2026-12-29 guide directs new users to the Payment Element. Its Elements example collects the account holder’s name, BSB, account number and customer email, requires the customer’s DDR acceptance and uses HTTPS for live checkout. Confirm setup with `stripe.confirmAuBecsDebitSetup`, then save the payment method as the default on a customer-configured Account v2 or Customer v1 and create the subscription using `customer_account` or `customer` and the Price ID (lines 9–53, 75–95, 392–435, 584–624 and 690–712). Before fulfillment, verify an `active` subscription plus `invoice.paid` or a `succeeded` PaymentIntent. Setup success or `active` alone cannot establish payment success. Automatic retries are conditional on insufficient funds and enabled Direct Debit retries (lines 716–720).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Accounts v2 general availability wording covered Connect users and the Account update example used `2026-10-28.preview`. On 2026-12-29, the wording covered Connect and Global Payouts and the example used `2026-12-16.preview`. Both captures put other Stripe users in public preview and require preview participants to specify a preview version (lines 590–603 in each). November requested a `trial_end` timestamp. December explicitly tells readers to replace the unchanged example with their own future Unix timestamp (lines 767–786 in each). December also fixed the HTML DDR agreement link to use HTTPS and standardized example ID placeholders without changing the API fields (lines 154, 367, 601–624, 699, 748 and 774 in each). Both dates require an `active` subscription plus `invoice.paid` or a `succeeded` PaymentIntent before fulfillment and describe automatic insufficient-funds retries only when Direct Debit retries is enabled (lines 716–720 in each). These captures establish documentation changes and do not establish account access or a launch date.

Approved in the independent source review.

## S1123 · Running a batch job

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-batch-jobs.md` → `wiki/sources/source-stripe-batch-api-create.md` → `raw/stripe-batch-api-create-2026-12-29.md`.

**For Running a batch job, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 guide, send JSON to `POST /v2/core/batch_jobs` with one supported endpoint path, its `post` or `delete` method and an explicit `skip_validation` choice. The example uses `2026-12-16.preview`. The creation header sets the default API version, and a top-level per-line `api_version` replaces the full version including beta flags, subject to access requirements (lines 18–67, 108–116). Upload UTF-8 JSONL by presigned `PUT` with `application/jsonlines` within five minutes of creation or create a new job. HTTP 200 confirms upload and content type only. Use unique correlation IDs and match `path_params` keys to endpoint placeholders. Check for an endpoint limit below the default 2 million lines and split larger workloads into sequential jobs. An over-limit file fails without executing requests even with `skip_validation=true` (lines 69–106). With `false`, Stripe validates the whole file, including `/v1` request parameters but only the `/v2` envelope. With `true`, an in-limit file goes directly to execution and individual errors appear in results (lines 809–831). Poll or verify v2 thin events using the v2 destination’s signing secret. Retrieve the referenced job for metadata. `complete` means all requests were processed, so inspect individual statuses and match results by `id`. Cancellation and the seven-day processing timeout can leave partial results. For `batch_failed`, partial output exists only if Stripe produced results (lines 763–791, 799–813, 833–858, 888–910, 974–1008). For Connect, create the job with the platform key and set `context` on each connected-account row. Other rows run as the platform (lines 1010–1035).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the creation example used `2026-10-28.preview`, `skip_validation` defaulted to `false`, and the guide left the 2 million line cap ambiguous when validation was skipped. On December 29, 2026, the example uses `2026-12-16.preview`, the parameter is required, and exceeding the default 2 million lines or a lower endpoint limit causes `validation_failed` with zero requests processed even when validation is skipped. December also clarifies that the input `id` can differ from object and path IDs and that `/v2` pre-validation checks only the envelope (November lines 27, 65, 94–101, 636, 644–656 and December lines 27, 65, 94–103, 809, 817–831). November said batch events included metadata. December adds signature verification with the v2 destination’s signing secret and directs readers to retrieve the job through `related_object` for metadata. Both require a v2 destination for thin batch events, and suppressing operation webhooks leaves batch events enabled (November lines 658–681 and December lines 833–858). December changes the documented terminal spelling from `cancelled` to `canceled` while retaining `cancelling` for in-flight work, and adds `status_details.batch_failed.partial_output_file` when output exists (November lines 711–718, 819–829 and December lines 888–897, 998–1008). Both retain the five-minute upload window, seven-day processing limit and unordered result matching by `id` (November lines 88, 640, 795 and December lines 88, 813, 974).

Approved in the independent source review.

## S1233 · Prorations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-prorations.md` → `wiki/sources/source-stripe-subscriptions-prorations.md` → `raw/stripe-billing-subscriptions-prorations-2026-12-29.md`.

**For Prorations, what is the concrete task and what limits, prerequisites or decision points affect it?**

When changing a customer’s subscription, preview the adjustment and reuse the preview’s `subscription_details.proration_date` as `proration_date` on the update to keep the calculation time fixed. Stripe prorates advance charges only and excludes usage-based billing. The default `create_prorations` creates applicable items and invoices immediately only under certain conditions. For a change within the same billing period, `always_invoice` generates an invoice immediately without establishing payment. `none` suppresses prorations per request but leaves ordinary billing items intact. For cancellation, suppression requires `cancel_at` within the current billing period. Check for an unpaid current invoice because Stripe can credit time the customer never paid for (December 29, 2026, lines 136–149, 301, 657–679, 687–709).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe illustrated a halfway upgrade with a 5 USD credit and 10 USD debit and listed subscription and schedule operations together for manual adjustments. On December 29, 2026, the same example explicitly describes two invoice lines by default and links to a combined display. The guide now distinguishes subscription `add_invoice_items` from schedule `phases.add_invoice_items` for both creation and updates. Both captures specify a negative `unit_amount` for the manual adjustment and retain the same per-request proration controls and current-period cancellation limit. These clarifications do not establish a rollout or API change (November 7 lines 13–22, 127–134, 721–737, December 29 lines 13–24, 125–132, 681–697).

Approved in the independent source review.

## S3916 · Klarna payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-klarna.md` → `wiki/sources/source-stripe-klarna.md` → `raw/stripe-payments-klarna-2026-12-29.md`.

**For Klarna payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept Klarna, check B2C eligibility, prohibited categories and additional requirements, and follow Klarna’s marketing rules if you promote Klarna on your website. Enable Klarna in Stripe payment method settings for Stripe front-end products or configure it explicitly if listing methods manually (2026-12-29 lines 18–25, 364–372). Match the customer’s country, currency, amount and use case to the country table. Supported EEA, Swiss and UK businesses can accept customers across those supported markets in the customer’s local currency. Elsewhere both parties must be in the same country and use the business’s local currency (lines 41–50, 54–261). Setting `setup_future_usage` makes the payment recurring and can hide otherwise eligible plans on hosted pages, embedded forms or Elements. Saving Klarna for recurring or off-session use requires recurring eligibility, and off-session payments are in private preview (lines 52, 267, 327–332). Ask customers to finish the web redirect within 3 hours. After the customer authorizes and returns, verify success in Stripe before showing confirmation. The merchant receives the purchase amount after fees without waiting for repayment, subject to standard payout timing (lines 14, 48, 348–358).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Austria, Belgium and the UK listed Pay later subscriptions even though the limitations restricted subscription and on-demand use to Germany, Sweden and the US (lines 261–264, 280–282, 413–415, 759, 775). On 2026-12-29, those first three rows list one-time payments only, resolving the discrepancy in favor of the three-country restriction (lines 61, 70, 93, 135, 211, 234). The Pay in 3 ceiling moved from EUR 3,000 to EUR 4,500 in France, Italy and Spain and to EUR 2,100 in Ireland (November line 723, December lines 111, 128, 154, 162). December also specifies financing minimums by term, adds Spain to the Financing tables and warns that a zero Klarna minimum does not establish Stripe support for zero-value payments (November lines 354–369, 735–753, December lines 50, 112, 163). November described the customer’s return and barred refunds after escalation to a dispute. December explicitly requires checking Stripe success before order confirmation, advises a 3-hour web redirect, bars refunds after chargeback and adds refund status checks and a processing cancellation restriction. The wording does not establish refund eligibility during earlier dispute stages (November lines 13, 798–803, December lines 294–315, 358). Standard payout timing, the recurring classification of `setup_future_usage` and the 180-day refund window remain unchanged (November lines 39, 143, 798, December lines 14, 52, 294).

Approved in the independent source review.

## S3627 · Design a no-code integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-no-code-get-started.md` → `raw/stripe-no-code-get-started-2026-12-29.md`.

**For Design a no-code integration, what is the concrete task and what limits, prerequisites or decision points affect it?**

Register for a Stripe account and verify your email, then choose a Dashboard workflow. Payment Links and subscriptions require products, while direct invoicing can work without a catalog. For customer-chosen amounts, use one item at quantity 1 with no discounts, promotion codes, optional items or recurring payments. The default maximum is 10,000.00 USD. Request an increase through Stripe Support. For recurring donations, select **Products or subscriptions**, a recurring product and **Donate** (December 29, 2026 lines 11, 30–36, 66–70, 368–372, 404–409). For a quote, select or add a customer and product, choose an expiration date and apply any coupon or tax before finalizing. Never mix automatic and manual tax. Email the finalized PDF and keep the quote open during review. After customer agreement, convert an all-one-time quote to a draft invoice or a quote with any recurring price to a subscription. Conversion marks the quote accepted. An immediate subscription starts active with an initial draft invoice that Stripe automatically finalizes in 1 hour. A scheduled subscription starts on its chosen date (lines 194–229, 235–263).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the quote walkthrough specified a name and account email for a new customer, described a generated number in the preview and said finalizing a subscription quote marked it accepted (lines 204–211, 244). On December 29, 2026, it lets you select or add a customer without specifying new-customer fields, explains draft coupon and tax checks, and says the preview uses a placeholder. Finalization assigns the number and opens the quote for review. After customer agreement, subscription conversion marks it accepted (lines 194–219, 223–229, 257–261). Both captures restrict one-off invoices to all-one-time prices, require subscription conversion for any recurring price and specify automatic finalization of the initial draft invoice in 1 hour for an immediate subscription start (November 7 lines 226–228, 250, December 29 lines 239–241, 263). December also explains how to check or edit the saved portal email while retaining the Accounts v2 `contact_email` and Customers v1 `email` matching rules (November 7 lines 166–173, December 29 lines 154–165). It adds a phone comparison of the Terminal app for dedicated payments and the Dashboard app for occasional payments, retaining standalone mode for readers and the Dashboard Tap to Pay requirements and country exceptions (November 7 lines 307–310, 317–371, December 29 lines 320–340).

Approved in the independent source review.

## S0180 · Create a Checkout Session

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-api-checkout-sessions-create.md` → `raw/stripe-api-checkout-sessions-create-2026-12-29.md`.

**What exact operation does Create a Checkout Session document and what scope or prerequisite matters to a caller?**

Call `POST /v1/checkout/sessions` to create and receive a Checkout Session. Validate requests on your server, restrict access to your application’s creation endpoint and limit repeated creation. Set `mode` to `payment` for one-time payments, `setup` to save payment details or `subscription` if any item recurs. Supply `line_items` for payment and subscription, and `currency` for setup when `allowed_payment_method_types` is unset. The `2026-12-16.endive` example uses a Price placeholder with `payment` despite a monthly Price prerequisite. Use `subscription` for that monthly Price. The hosted test response shows an open, unpaid Session, so creation alone does not establish payment (December 29, 2026, lines 5–28, 76–106, 212–213, 331–336, 394–404 and 542–544).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

Compared with November 7, 2026, December 29, 2026 adds guidance to validate requests server-side, control endpoint access and limit repeated Session creation (lines 5–9 versus 5–11). The documented `marketing_attributions` limit rises from 1 to 10 (382–383 versus 388–389), and `locale` adds `ar` and `he` (334–352 versus 338–358). Both method filters add `vipps`. `allowed_payment_method_types` still filters dynamically eligible methods, and Stripe advises using `excluded_payment_method_types` only for Dashboard-managed Session methods (120–123, 177–181, 256–257, 310–314 versus 122–125, 179–184, 259–260, 313–318). November’s conflicting `submit_type` defaults are resolved. Blank or `auto` uses `pay` for payment and `subscribe` for subscription. The `pay` label changes from ‘Buy’ to ‘Pay’. Only specify `submit_type` in payment or subscription mode outside `ui_mode=elements` (491–504 versus 497–510). The cURL example moves from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon after the secret key. The response example adds `collected_information` and omits `shipping_details` (19–21, 43–46, 90–94 versus 21–23, 45–49, 93–96). These examples establish neither a response schema migration nor live availability.

Approved in the independent source review.

## S1174 · Set up a subscription with Bacs Direct Debit

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bacs-direct-debit.md` → `wiki/sources/source-stripe-subscriptions-bacs-debit.md` → `raw/stripe-billing-subscriptions-bacs-debit-2026-12-29.md`.

**For Set up a subscription with Bacs Direct Debit, what is the concrete task and what limits, prerequisites or decision points affect it?**

To collect recurring Bacs Direct Debit payments through Checkout, you need a Stripe account and must enable the desired payment methods in the Dashboard. Have your checkout button call a server endpoint that creates a `subscription` Session with at least one recurring price, supplied by ID or inline. Save its ID and redirect the customer to its `url` with HTTP 303. Sessions expire after 24 hours by default, and optional one-time prices appear only on the initial invoice (2026-12-29 lines 13–15, 35–39, 77–115, 290–333). The success redirect alone cannot establish initiation, and `checkout.session.completed` only confirms authorization. Before fulfillment, wait for `invoice.paid` or confirm the underlying PaymentIntent is `succeeded`, and verify the related subscription is `active` because it can become active during processing (lines 117–126, 143–149). Handle all five listed events. Checkout webhooks carry the Session and invoice webhooks carry the Invoice. The Ruby example handles only three events and omits an explicit active-status check (lines 137–155, 190–225).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the Bacs subscription guide said to redirect to the returned Checkout URL. On 2026-12-29 it adds saving the Session ID and using HTTP 303. Both require `subscription` mode and at least one recurring price, and both require payment success through `invoice.paid` or a `succeeded` PaymentIntent plus an `active` subscription before fulfillment (2026-11-07 lines 100–128 and 2026-12-29 lines 98–126). For local webhook forwarding, December adds `--all-snapshot` and specifies Stripe CLI v1.51.0 or later where November showed `stripe listen --forward-to` without a minimum version (2026-11-07 lines 249–255 and 2026-12-29 lines 247–255). December also supplies the missing monthly recurrence in the inline `product_data` example and invites readers to request a manual tax rules preview. Both captures deprecate `line_items.dynamic_tax_rates` and recommend Stripe Tax or `line_items.tax_rates` (2026-11-07 lines 325–338, 454–458 and 2026-12-29 lines 321–333, 441–457).

Approved in the independent source review.

## S3961 · Accept payments for digital products on iOS with Stripe as your merchant of record

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-managed-payments.md` → `wiki/sources/source-stripe-managed-payments-mobile.md` → `raw/stripe-payments-managed-payments-set-up-mobile-2026-12-29.md`.

**For Accept payments for digital products on iOS with Stripe as your merchant of record, what is the concrete task and what limits, prerequisites or decision points affect it?**

Where iOS external payment links are permitted, the app operator can sell eligible digital products through Stripe Checkout in Safari with Stripe as merchant of record. Activate Managed Payments, set up the development environment, use API version `2025-03-31.basil` or later and choose an eligible tax code for each Product. Every cart item must qualify. Only new subscriptions purchased through a Managed Payments Checkout Session qualify. App authentication and native StoreKit purchases are outside Managed Payments (2026-12-29 lines 5–11, 19–29, 604–620). Store the app user’s Customer ID on the server, create a Session for that Customer in `payment` or `subscription` mode and open its URL in Safari. In the successful coin example, the server credits the user on `checkout.session.completed`. Checkout redirects on acknowledgement or 10 seconds after successful payment if acknowledgement fails, so the return alone cannot establish fulfillment. Charging a subscription payment method outside Managed Payments requires appropriate customer consent (lines 144–156, 200–214, 234–251, 281–298, 310–316, 409–415, 455–461, 495–497).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 iOS guide required all products to qualify and showed subscription Checkout without addressing conversion of existing subscriptions (lines 36–50, 288–323). The 2026-12-29 guide retains whole-cart eligibility and explicitly limits Managed Payments to new subscriptions purchased through a Managed Payments Checkout Session (lines 611–620). Both describe one-time and subscription purchases in countries permitting external links, Dashboard activation and API version `2025-03-31.basil` or later (2026-11-07 lines 7–9, 45–54 and 2026-12-29 lines 7–11, 19–29). The December Swift example returns early without a login token and explicitly sends `POST` to create the Session. The November example interpolated the optional token without setting the method. The Node.js handler now reads `data.object` instead of referencing `event` outside its block. These are sample corrections. The successful purchase event remains `checkout.session.completed`, with redirect on acknowledgement or 10 seconds after successful payment if acknowledgement fails (2026-11-07 lines 390–394, 429–433, 450–481 and 2026-12-29 lines 365–374, 409–413, 430–461).

Approved in the independent source review.

## S0018 · Enable agents to spend

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-link-cli.md` → `wiki/sources/source-stripe-agentic-commerce-agents-link-agent-wallet-use-link-wallet-pay-online.md` → `raw/stripe-agentic-commerce-agents-link-agent-wallet-use-link-wallet-pay-online-2026-12-29.md`.

**For Enable agents to spend, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide describes an agent authorized with `payment_methods.agentic` obtaining a payment credential for a US or Canadian customer buying from a seller that can be elsewhere. Choose a virtual card for a card form, a shared payment token for a supporting API or Stripe MPP endpoint, or a Link Pay Token for a supported Link-enabled Stripe checkout. Supply `--amount` and at least 100 characters of customer-facing `--context`, plus merchant name and URL for cards, network ID for shared payment tokens or merchant account ID for Link Pay Tokens (lines 7–23, 52–64, 100–112). Link normally adds a dynamic buffer. Before approval, the agent can set `buffer_amount` from `0` through `amount` in integer smallest currency units, with zero disabling automatic buffering. Manual buffers exclude balance-transfer and machine-payment requests (lines 321–325). Approval releases the credential. `succeeded` confirms a completed payment, while supported recurring cards stay `approved` and require checking the seller’s result for each charge (lines 164–180, 254–260).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 directed agents to `link-cli mpp decode` for the required shared payment token network ID. December 29, 2026 specifies that command for MPP endpoints and also allows parsing the seller’s payment handler (November lines 109, December line 111). December adds a Link balance route for purchases up to an approval threshold without asking each time (November lines 17–25, December lines 17–27). It also newly documents a default dynamic buffer and permits setting `buffer_amount` before approval from `0` through `amount` in integer smallest currency units, excluding balance-transfer and machine-payment requests. Zero disables automatic buffering. Both captures require renewed customer approval to raise the total on an already approved card that has not been used successfully (November lines 309–339, December lines 309–347). These are documentation changes with no rollout date established.

Approved in the independent source review.

## S4176 · Sunbit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-sunbit.md` → `raw/stripe-payments-sunbit-2026-12-29.md`.

**For Sunbit payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To offer single-use Sunbit payments for domestic US B2C purchases of USD 60.00–19,999.99, enable Sunbit in Stripe’s payment method settings for Stripe front-end products or configure it explicitly if your integration lists methods manually. Activation is immediate subject to review. Check the prohibited MCCs, avoid surcharges and keep financing including any down payment within the delivered price. Sunbit or its partner bank decides customer eligibility. Customers complete their own applications, review the terms and authorize a plan on Sunbit. The illustrated flow lists 3, 6, 12 or 18 monthly installments and shows Stripe notifying the merchant of success after authorization and return. Standard payout timing applies. The guide supports manual capture but excludes partial capture, multicapture, overcapture, recurring payments and off-session use (December 29, 2026 lines 7–20, 30–40, 42–263, 273–294, 380–385, 399–413 and 423–427).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 the guide explicitly listed merchants and Connect platforms or marketplaces and called access instantly provisional. On December 29, 2026 it omits that account-type row and calls activation immediate subject to review. Both retain possible post-activation review and Connect product support. December also marks unsupported off-session payments as private preview and lists subscriptions, invoicing and Customer Portal separately under Billing. These edits establish no new eligibility or off-session access (November lines 11–21, 36, 381–395 and December lines 11–20, 35, 380–396). Both guides retain domestic US B2C payments of USD 60.00–19,999.99, manual capture support and exclusions for recurring payments and PaymentIntents with `setup_future_usage` (November lines 19–21, 274–295, 390–395 and December lines 19–20, 273–294, 380–385).

Approved in the independent source review.

## S0034 · Stripe-managed checkout for agent purchases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-sellers-use-cases-retail-checkout.md` → `raw/stripe-agentic-commerce-sellers-use-cases-retail-checkout-2026-12-29.md`.

**For Stripe-managed checkout for agent purchases, what is the concrete task and what limits, prerequisites or decision points affect it?**

To sell catalog products through connected agents, set up a Stripe account and profile, export a CSV feed and arrange fulfillment through a webhook endpoint or the Dashboard. The 2026-12-29 guide lists the US, Canada and select European countries for Stripe-managed checkout and limits seller-hosted handling of every checkout event to US private preview (lines 9–68). Configure tax codes for taxable products to avoid checkout failures, review each agent’s terms and request a connection. The agent must accept before the connection shows Enabled (lines 95–108, 311–319). Stripe manages checkout and payment by default. For webhook fulfillment, verify the signature of `checkout.session.completed` and use the included Checkout Session to fulfill the order (lines 90–93, 325–355).
- Reserve `replace` for complete product catalogs because it permanently deletes omitted products. Incremental inventory and pricing feeds require `upsert`. Uploads can finish out of order (lines 124–139, 271–309).
- Restricted keys need Product Catalog Imports write permission. For API uploads, PUT a CSV of at most 4 GB within 5 minutes or create a new import for a fresh URL. Verify terminal import webhook signatures and retrieve the full import using `related_object.url`, or poll if webhooks are unavailable. For `succeeded_with_errors`, retrieve the same import again if the 5-minute error download URL expires (lines 143–198, 208–269).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide described Agentic Commerce Suite availability, directed sellers to Get started on Agentic commerce and showed a total syndication count on Feed history. The 2026-12-29 guide scopes the same country list to Stripe-managed checkout for agent purchases and directs sellers to Agentic commerce > Feeds for Start setup, Upload feed, per-agent counts, connection requests and sandbox testing. Select Seller if prompted. Agent acceptance and the US private preview for handling every checkout event remain unchanged (November lines 9–46, 62, 104, 200, 313–317, 436–441 and December lines 9–48, 64, 106, 202, 315–319, 446–451).
- Product Catalog Import creation, retrieval, polling and incremental upload examples changed from `2026-10-28.preview` to `2026-12-16.preview`. Both captures specify a 4 GB maximum and a 5-minute upload URL (November lines 152, 185–187, 238, 256, 276, 293 and December lines 154, 187–189, 240, 258, 278, 295).
- Checkout Session examples now use `curl -G` with separate parameters. Retrieval retains `2025-12-15.preview` and the same three expansions. Batch listing retains `created[gt]`, `status=complete` and `starting_after` (November lines 381–387, 422–434 and December lines 383–392, 424–444).

Approved in the independent source review.

## S0184 · The Checkout Session object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-api-checkout-sessions-object.md` → `raw/stripe-api-checkout-sessions-object-2026-12-29.md`.

**What exact operation does The Checkout Session object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 REST object reference describes how callers interpret a returned `checkout.session` for one-time payment, payment-detail setup or subscription. The hosted example shows only an open, unpaid, non-live `payment` Session (object lines 9–86, 93–94, 263–273). Check `payment_status` when deciding whether to fulfill an order because `status=complete` can precede the end of payment processing. For a free trial, `paid` means the $0 trial invoice was processed successfully (object lines 314–324, 370–380). When creating a Session, specify `submit_type` only in `payment` or `subscription` mode and omit it when `ui_mode=elements` (Create a Checkout Session, December 29, 2026, lines 497–498).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, the `submit_type` description said payment only and defaulted to `pay`, while `auto` already distinguished payment from subscription. On December 29, 2026, the object description resolves that mismatch. Blank or `auto` selects `pay` for `payment` and `subscribe` for `subscription`. The documented `pay` label changes from ‘Buy’ to ‘Pay’ (November object lines 380–396, December object lines 382–398). Specify `submit_type` only for `payment` or `subscription` and omit it when `ui_mode=elements` (Create a Checkout Session, December 29, 2026, lines 497–498). Allow `ar` and `he` in returned locales and interpret `livemode=false` as non-live, including sandboxes (November object lines 204–250, December object lines 204–252). The example now shows `collected_information` instead of top-level `shipping_details`, but both captures already list nullable `collected_information` (November object lines 23–25, 69–72, 138–139, December object lines 23–26, 69–72, 138–139). These documentation changes establish no rollout date.

Approved in the independent source review.

## S1129 · Contracts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-contracts.md` → `wiki/sources/source-stripe-billing-contracts.md` → `raw/stripe-billing-contracts-2026-12-29.md`.

**For Contracts, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard or Contracts API to draft a customer’s negotiated billing terms, then activate the draft with at least one `recurring_price` or `scheduled_fee` term. Activation starts billing and creates the first invoice when applicable. The December 29, 2026 public-preview guide uses `2026-12-16.preview`, limits contracts to 30 terms and supports only licensed recurring prices from the v1 catalog (lines 9–22, 63–65, 97, 291, 583–587). On an active contract, end a started recurring term by changing its end date. The API can replace only unbilled fee installments, and a fee can be removed only before its first bill date. Only drafts can be permanently deleted. Cancel active contracts to stop billing early, with credit proration by default (lines 63–66, 312, 483, 522–546). Choose `send_invoice` with a payment term or `charge_automatically` for an attempt at finalization without a payment term. Automatic collection excludes India-issued cards requiring e-mandates. Under either method, `unpaid` holds new cycle invoices in draft while existing collection continues. It does not cancel the contract or suspend service automatically (lines 499–506, 581–582).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described private preview and sandbox-only Dashboard creation and editing. December 29, 2026 describes public preview without repeating the sandbox restriction or confirming live access (November lines 11–29, December lines 11–22). For the `2026-10-28.preview` to `2026-12-16.preview` examples, move `billing_settings.billing_profile_details.customer` to `customer`, `billing_settings.collection_settings_details.collection_method` to `billing_settings.collection_method` and `billing_settings.bill_settings_details.invoice.time_until_due` to `billing_settings.invoice_time_until_due` (November lines 88, 140–154, December lines 97–100, 149–157). Replace `ad_hoc_product.bill_schedule.custom[].amount` with `scheduled_fee.bill_schedule.custom[].unit_amount_decimal`. The former used a non-negative integer value and currency, the latter a positive decimal string in contract-currency minor units multiplied by quantity, which defaults to 1 (November lines 340–347, December lines 236–243). Both guides retain activation from draft, immutable billed installments and the `send_invoice` unpaid deadline of 30 days after the due date (November lines 159–161, 255–258, 499, December lines 289–291, 483, 501–506). December narrows the stated automatic collection mandate exclusion to India-issued cards requiring e-mandates and documents default cancellation proration despite the `none` example (November lines 503–524, 560–561, December lines 522–546, 581–582).

Approved in the independent source review.

## S0567 · The PaymentMethod object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-api-payment-methods-object.md` → `raw/stripe-api-payment-methods-object-2026-12-29.md`.

**What exact operation does The PaymentMethod object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference defines the `payment_method` response object. It specifies no request operation. Callers use `type` to read the matching details object and can expand `customer` when the method is saved to a Customer. Stripe does not process `custom` methods, and callers can’t use them in PaymentIntents or SetupIntents (lines 53–57, 131–132, 254–255, 308–309). The example shows one non-live US bank account with `customer=null` (lines 27–36).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, `vipps` was absent from the PaymentMethod type list and detail fields, and `livemode=false` described test mode (lines 170–171, 425–429, 440–444). On December 29, 2026, the reference lists `type=vipps` and a nullable `vipps` object and clarifies that `livemode=false` covers all non-live objects, including sandbox objects (lines 170–171, 425–432, 443–450). Handle the additional type and nullable details when parsing responses. Treat `false` as non-live without assuming a specific environment. The captures establish no request change or Vipps rollout date.

Approved in the independent source review.

## S1165 · Set up a subscription with pre-authorized debit in Canada

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-acss-debit.md` → `wiki/sources/source-stripe-subscriptions-acss-debit.md` → `raw/stripe-billing-subscriptions-acss-debit-2026-12-29.md`.

**For Set up a subscription with pre-authorized debit in Canada, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 guide describes creating and charging a Canadian PAD subscription. It lists Checkout subscription mode as unsupported with a waitlist. The server supplies a recurring price and `customer_account` for Accounts v2 or `customer` for Customers v1 with `payment_behavior=default_incomplete`. The 15 CAD monthly price is an example (lines 9–35, 42–65). Use `stripe.confirmAcssDebitPayment` with the customer’s email and account holder’s name to collect bank details and mandate authorization. If instant verification is skipped, unavailable or unsuccessful, the subscription remains `incomplete` pending microdeposit verification. Customers have up to 10 days, bounded by the billing period date, with a limit of three failed attempts (lines 69–71, 94–96, 131–149). For future billing, set the subscription default after `invoice.payment_succeeded` for `billing_reason=subscription_create`. Fulfillment requires an `active` subscription and either receipt of `invoice.paid` or confirmation that the underlying PaymentIntent has `succeeded` (lines 163–198). For a trial, supply a future Unix `trial_end` and confirm the `pending_setup_intent` with `stripe.confirmAcssDebitSetup`. Successful verification sets the subscription default automatically (lines 267–307).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the Accounts v2 and Customers v1 creation examples expanded `latest_invoice.payment_intent` while the prose requested `latest_invoice.confirmation_secret.client_secret`. On 2026-12-29, both examples expand `latest_invoice.payments` and `latest_invoice.confirmation_secret`, resolving that mismatch (November lines 42–63, December lines 42–65). The earlier guide limited microdeposit fallback to opting out. The later guide also covers unavailable or unsuccessful instant verification. Both allow up to 10 days, no later than the billing period date, with three failed attempts permitted (November lines 137–147, December lines 139–149). Both require an `active` subscription and either receipt of `invoice.paid` or confirmation that the underlying PaymentIntent has `succeeded` before fulfillment (November line 196, December line 198). The trial instructions changed from a timestamp to an explicitly future Unix timestamp for `trial_end`, retaining automatic subscription default assignment upon successful SetupIntent verification (November lines 267–305, December lines 269–307).

Approved in the independent source review.

## S1221 · Pause subscriptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-pause.md` → `wiki/sources/source-stripe-subscriptions-pause.md` → `raw/stripe-billing-subscriptions-pause-2026-12-29.md`.

**For Pause subscriptions, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard or Pause API to suspend a customer’s service and new invoices immediately. Stripe sets `paused` and moves `current_period_end` and any cancellation scheduled with `cancel_at_period_end` to the pause time. Existing invoices continue advancing. Use payment collection pause to retain access (December 29, 2026, lines 9–13, 24–28 and 52–58). Direct pause requires flexible billing and `charge_automatically`. Active subscription-level trials configured with `trial_end` or `trial_period_days` block pause, but item-level trial offers are exempt. The API example uses an active subscription. The guide excludes `unpaid`, `paused`, `incomplete`, `incomplete_expired` and `canceled`. Pause through an attached subscription schedule or release it first, and clear active billing schedules (lines 42–49 and 308–322). Choose unused-time credits and metered charges at pause. On resume, automatic collection is required. Without an invoice the subscription becomes active immediately. If Stripe generates one, payment or marking it uncollectible activates the subscription, while voiding leaves it paused. Check `status` and `pending_update` even after HTTP `200` (lines 60–83, 141–145 and 167–189).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe documented moving `current_period_end` to the pause time but did not specify what happened to cancellation scheduled with `cancel_at_period_end` (lines 52–57). On December 29, 2026, Stripe explicitly says that cancellation moves to the pause time too. Both captures say existing invoices continue advancing without changing paused status (December 29, lines 52–58). The December guide removes `api-version=2026-07-29.preview` from two billing parameter links and substitutes a subscription ID placeholder in request examples. The billing defaults and resume payment branches remain unchanged (November 7, lines 40–49, 59–82 and 183–188, December 29, lines 40–49, 60–83 and 184–189). The edits do not establish a rollout or a new API version requirement.

Approved in the independent source review.

## S1186 · Cancel subscriptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-cancel.md` → `wiki/sources/source-stripe-subscriptions-cancel.md` → `raw/stripe-billing-subscriptions-cancel-2026-12-29.md`.

**For Cancel subscriptions, what is the concrete task and what limits, prerequisites or decision points affect it?**

To cancel multiple live subscriptions, export their IDs from the Dashboard or list them through the API, then cancel each ID through the API. The Dashboard cannot cancel multiple live subscriptions together. Its bulk cancellation reference covers sandbox test subscriptions (2026-12-29 lines 32–48). For customer disputes, subscriptions continue cycling unless you configure cancellation in the Dashboard. Choose immediate cancellation without proration or period-end cancellation. Changes take approximately one hour and require a credit or debit card dispute amount at least equal to the original payment. Test clocks are unsupported. If Adaptive Pricing conversion lowers the amount and automatic cancellation fails, cancel manually. Stripe releases scheduled subscriptions before cancellation, so remaining phases do not apply (lines 83–99). A canceled subscription cannot restart. `customer.subscription.updated` can indicate scheduling, while `customer.subscription.deleted` marks cancellation (lines 120–131).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide showed a single-ID DELETE and described automatic cancellation for full-amount credit or debit card disputes (lines 32–43, 74–80). The 2026-12-29 guide adds instructions to export or list IDs and cancel each through the API because the Dashboard cannot cancel multiple live subscriptions together. It directs sandbox test users to separate bulk cancellation guidance (lines 32–48). It now specifies that the card dispute amount must be at least the original payment amount. Adaptive Pricing conversion can leave a full dispute below that threshold, so cancel manually if automatic cancellation fails (lines 83–91). Both guides exclude test clocks, describe an approximately one-hour delay and offer immediate cancellation without proration or cancellation at period end (2026-11-07 lines 74–88, 2026-12-29 lines 83–99).

Approved in the independent source review.

## S4140 · Pix payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-pix.md` → `wiki/sources/source-stripe-pix.md` → `raw/stripe-payments-pix-2026-12-29.md`.

**For Pix payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To collect a new domestic Brazilian one-time BRL Pix payment, use Checkout or Payment Links. Pix is unavailable on the hosted invoice page even when enabled on the account and invoice, and creating either alternative does not settle an existing invoice (December 29, 2026, lines 190–194). Check account eligibility and enable Pix for Stripe front-end products. The minimum is BRL 0.50 and the default maximum is the BRL equivalent of USD 3,000 per payment unless the account has a higher limit. Brazilian customers paying businesses outside Brazil also face USD 3,000 daily and USD 10,000 monthly limits per customer per business (lines 76–86, 283–287). Customers approve the QR code or Pix string in their bank app. Check the intent status for success because a terminal redirect alone is inconclusive (lines 241–253). Checkout subscriptions require a customer-authorized Pix Automático mandate. Charges above its amount fail, and the API matrix marks off-session payments private preview (lines 145–153, 178, 205).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 listed Invoicing and off-session payments without a domestic hosted invoice exception or preview label and explicitly excluded Brazil-domiciled businesses from Pix Automático (lines 61, 148, 176–190, 200). December 29, 2026 labels off-session payments private preview and says domestic Brazilian one-time Pix cannot use the hosted invoice page even when enabled. Checkout or Payment Links can collect a new BRL payment, but creating either does not settle an existing invoice. December omits the Brazil mandate exclusion without establishing eligibility there (lines 56–59, 145, 178–194, 205). Both guides require bank-app mandate approval for Checkout subscriptions and a three-day wait after the bank pre-debit notice for subsequent charges. The PaymentIntent remains `processing` during that wait and confirmation can take up to seven days with retries (November line 200 and December line 205).

Approved in the independent source review.

## S3738 · Bank transfer payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bank-transfers.md` → `wiki/sources/source-stripe-bank-transfers.md` → `raw/stripe-payments-bank-transfers-2026-12-29.md`.

**For Bank transfer payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Enable bank transfers in Payment methods settings and check the account’s business location against the currency table. The 2026-12-29 guide lists EUR, GBP, JPY, MXN and USD, with Stripe’s currency minimums and maximums. Activation is immediate subject to review, confirmation is delayed and standard payout timing applies (lines 13–42). Checkout requires a Customer and excludes subscription and setup modes. Invoices and Subscriptions require `send_invoice` and customers must keep enough funds for each invoice. Connect direct charges require activation by the connected account itself (lines 60–62, 98, 306–312, 340–341). The customer sends funds using Stripe’s virtual account details and reference. Stripe holds them in the customer balance, reconciles them and notifies the customer of completion (lines 70–74, 363–379). For EU EUR transfers, the customer should enter a beneficiary name that exactly matches the merchant’s business name registered with Stripe to avoid potential screening delays (lines 130–132). The guide conflicts on international SWIFT eligibility and CAD reversals, so neither can be settled from its support tables alone (lines 40–41, 76–92, 101–124, 359–361).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 GBP business-location row omitted JP (lines 64–101). The 2026-12-29 row includes JP (line 31), a documentation change that does not establish a launch date. The panel shifted from instant provisional access to immediate payment-method activation subject to review, leaving delayed confirmation and standard payout timing unchanged (both dates, lines 15–18). December names Subscriptions explicitly under Billing. Both captures require `send_invoice` for Invoices and Subscriptions and exclude Checkout subscription and setup modes (2026-11-07 lines 393–409, 2026-12-29 lines 329–341). Both show Stripe reconciling funds and notifying the customer at completion (2026-11-07 lines 431–447, 2026-12-29 lines 363–379).

Approved in the independent source review.

## S3959 · How Managed Payments works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-managed-payments.md` → `wiki/sources/source-stripe-managed-payments-how-it-works.md` → `raw/stripe-payments-managed-payments-how-it-works-2026-12-29.md`.

**For How Managed Payments works, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Managed Payments with Checkout or Payment Links to sell digital products with Stripe as merchant of record. The seller remains responsible for product support and indirect tax compliance outside Stripe’s coverage (December 29, 2026, lines 9–17). Customers can request refunds through Link. Stripe can refund certain transactions within 60 days of the original transaction, and eligible requests receive automatic approval without contacting the seller unless the seller changes that preference in Managed Payments settings (lines 89–93). For US one-time payments, sellers must request access to default-disabled Klarna and Afterpay through Stripe support and present local currency without Adaptive Pricing. ACH Direct Debit, SEPA Direct Debit and BLIK are listed only in Private Preview for their respective markets, with one-time and recurring support and Adaptive Pricing for required local currency conversion (lines 107–135).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described Link refund requests and Stripe’s conditional 60-day window from the original transaction. December 29, 2026 retained both and added automatic approval for eligible requests without seller contact and a preference in Managed Payments settings (November lines 89–91, December lines 89–93). November linked to method settings. December also says Klarna and Afterpay are disabled by default and directs sellers to Stripe support to request access. Both captures limit them to US one-time payments requiring local currency without Adaptive Pricing. December newly lists ACH Direct Debit, SEPA Direct Debit and BLIK in Private Preview for one-time and recurring payments in the specified markets (November lines 105–128, December lines 107–135).

Approved in the independent source review.

## S3764 · Cash App Pay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-cash-app-pay.md` → `wiki/sources/source-stripe-cash-app-pay.md` → `raw/stripe-payments-cash-app-pay-2026-12-29.md`.

**For Cash App Pay payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept Cash App Pay through Stripe’s front-end products, enable it in payment method settings. Stripe selects which methods to display. Integrations that manually list methods need the manual configuration path (2026-12-29 lines 276–280). Activation is immediate and subject to review. US B2C businesses must meet Stripe’s website requirements and check their merchant category. Prohibited codes are unsupported and restricted codes require extra information at account creation (lines 12, 18–27). Payments are domestic USD transactions for US customers, with a USD 0.50 minimum and no US-territory accounts. Below USD 2,000 is guidance because customer limits vary (lines 98–107). Mobile checkout redirects customers to Cash App, while desktop customers scan a QR code. Customers have 10 minutes to authenticate in the app. The guide does not specify when that clock starts. Customers receive a payment completion notification and return to checkout (lines 230–246). For recurring purchases, the saved method is limited to the business of record authorized for off-session use. Connect users cannot clone it across connected accounts acting as separate businesses of record (lines 197–199).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide listed instant provisional access, explicitly included merchant and Connect platform or marketplace account types, and listed Billing as supported (lines 12, 18–23, 211–218). The 2026-12-29 guide says activation is immediate subject to review, drops the account-type row, retains Connect support and explicitly lists Subscriptions under Billing (lines 12, 18–22, 216–225). Both documented recurring payments, domestic-only USD coverage, a USD 0.50 minimum and the same business-of-record restriction on saved methods (2026-11-07 lines 99–111, 198–200, 2026-12-29 lines 98–110, 197–199). The revised labels do not establish a subscription launch or a change in account eligibility.

Approved in the independent source review.

## S4115 · Add payment methods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payment-methods-overview.md` → `raw/stripe-payments-payment-methods-overview-2026-12-29.md`.

**For Add payment methods, what is the concrete task and what limits, prerequisites or decision points affect it?**

To add a payment method, check country, currency and product support plus the method’s requirements for your business and customers. With dynamic payment methods on Checkout, the Payment Element, Payment Links or the hosted invoice page, you can enable most methods in the Dashboard without code changes. Stripe then shows each customer eligible methods. If you explicitly list `payment_method_types`, update your code to add the method. Regional groupings show common use, and both preview types have limited availability. See the method guide to request private preview access (December 29, 2026, lines 15–25, 42 and 48).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 overview left the European wallet cell empty where the December 29, 2026 overview lists Vipps in public preview. This documents a limited-availability listing without establishing a launch or account eligibility (both captures, lines 42, 141–149). The Canadian Interac link became more specific while retaining the in-person-only restriction, and the iDEAL and Wero label changed only in Markdown formatting (both captures, lines 53 and 80–82). Both dates retain the same ten families and activation rules. Dynamic payment methods on Checkout, the Payment Element, Payment Links or the hosted invoice page allow Dashboard activation for most methods, while explicit `payment_method_types` lists require a code change (both captures, lines 23–40).

Approved in the independent source review.

## S3744 · BLIK payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-blik.md` → `wiki/sources/source-stripe-blik.md` → `raw/stripe-payments-blik-2026-12-29.md`.

**For BLIK payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept BLIK from customers in Poland, present in PLN with a 2.00 PLN minimum, a 999,999.99 PLN one-time maximum and a 2,000 PLN maximum per off-session recurring charge. Activation is subject to review. The customer enters a six-digit code valid for 2 minutes and approves in their banking app within 60 seconds of payment initiation. Stripe normally receives the asynchronous result within 60 seconds, and mobile customers must return manually to see the status (December 29, 2026, lines 9–21, 35–45, 194–204). In-app support covers one-time payments only. Off-session payments are private preview. To reuse BLIK without another code, obtain the customer’s bank-app mandate and use a PaymentIntent with `setup_future_usage=off_session` during payment or a SetupIntent with `usage=off_session` without payment. After revocation or expiry, collect a new mandate before making future off-session payments. Connect requires active `blik_payments` on the platform and each accepting connected account. For recurring use, request it before `blik_recurring_payments` and activate both on the platform and each participating connected account before setup (lines 131–153, 165–190).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed 35 business locations, excluded in-app payments, listed Billing generally and showed off-session payments without a preview qualifier (lines 19–30, 158–175). On December 29, 2026, it added HK and JP for 37 locations, listed one-time in-app payments and Subscriptions, and labeled off-session payments private preview (lines 19–29, 165–185). The December table omits November’s explicit restriction on Payment Element collection before PaymentIntent creation, so it does not establish support for that path. Both captures retain Polish customers, PLN presentment, a 2.00 PLN minimum, a 999,999.99 PLN one-time maximum and a 2,000 PLN per-charge off-session recurring maximum. Both require bank-app mandate authorization for reuse and, on Connect, requesting `blik_payments` before `blik_recurring_payments` with both active on the platform and each relevant connected account before recurring setup (November lines 35–46, 126–146, 179–181 and December lines 35–45, 133–153, 188–190).

Approved in the independent source review.

## S3963 · Update a Stripe Checkout integration to use Managed Payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-managed-payments.md` → `wiki/sources/source-stripe-managed-payments-update-checkout.md` → `raw/stripe-payments-managed-payments-update-checkout-2026-12-29.md`.

**For Update a Stripe Checkout integration to use Managed Payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For an existing hosted or embedded Checkout integration, enable Managed Payments in the Dashboard and have your server create `payment` or `subscription` Sessions with `managed_payments[enabled]=true` on API version `2025-03-31.basil` or later. Only new subscriptions purchased through a Managed Payments Checkout Session qualify. Verify each digital product’s eligibility and assign an eligible tax code. The examples set `success_url` and omit `ui_mode`, so they do not demonstrate embedded return handling (December 29, 2026, lines 11–24, 33–49, 51–102). Remove the unsupported fields for your mode, including `custom_text[submit][message]` in both modes. Connect is unsupported. If you supply an existing `customer_account` or `customer` ID, changes to the name or billing address update that object. Obtain appropriate customer consent before charging a subscription payment method outside Managed Payments (lines 104–152, 177–179).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Dashboard instructed readers to select **Product tax code**, and neither the subscription nor the one-time removal table listed `custom_text[submit][message]` (lines 31, 106–124, 126–148). On December 29, 2026, select **Product category** and remove `custom_text[submit][message]` when creating either kind of Managed Payments Checkout Session. Both tables now explicitly exclude custom text beside the payment confirmation button (lines 33, 104–106, 125, 148). The earlier omission does not establish prior support. Both guides require eligible tax codes, retain the API field `tax_code` and minimum version `2025-03-31.basil`, and limit subscription enablement to new subscriptions purchased through a Managed Payments Checkout Session (November lines 9–22, 37–47, December lines 11–24, 39–49).

Approved in the independent source review.

## S0457 · The Card object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-api-issuing-cards-object.md` → `raw/stripe-api-issuing-cards-object-2026-12-29.md`.

**What exact operation does The Card object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference defines the `issuing.card` response object for physical and virtual cards belonging to an Issuing Cardholder (lines 216–217, 237–238 and 321–328). To obtain `cvc` or `number`, the caller must explicitly expand the field on Retrieve a Card for a virtual card. Listing cards and other endpoints omit both fields (lines 246–247 and 270–271). If `latest_fraud_warning` is non-null, Stripe advises canceling and reissuing the card. Cancellation permanently causes authorizations to decline with `card_canceled` (lines 258–259 and 315–316).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, Stripe advised canceling and reissuing a card with a non-null `latest_fraud_warning` and described `livemode` as false in test mode (lines 258–259 and 264–265). On December 29, 2026, the advice remained, but Stripe added that it may remove the warning if the cardholder confirms legitimate activity. Treat `livemode: false` as non-live, including sandbox objects (lines 258–259 and 264–265). The `design_rejected` guidelines link changed without changing the reason (both dates, lines 225–226). These edits establish no rollout date or request change.

Approved in the independent source review.

## S4113 · Payment method integration options

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payment-method-integration-options.md` → `raw/stripe-payments-payment-methods-integration-options-2026-12-29.md`.

**For Payment method integration options, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose a web integration and decide which eligible methods customers can see. Stripe recommends Checkout for most integrations. Custom payment methods are listed for hosted and embedded Checkout and Elements with either Checkout Sessions or PaymentIntents, excluding Payment Links (December 29, 2026, lines 92–108). Check country, currency, product and business eligibility, including any activation, approval, invitation or wallet domain registration requirements. An authorized Dashboard user can manage dynamic methods within code restrictions. Connect direct charges and `on_behalf_of` use the connected account’s settings (lines 9–22, 114–116). Developers can exclude methods per transaction with `excluded_payment_method_types` while retaining dynamic management. From `2026-09-30.endive`, Checkout Session, PaymentIntent and SetupIntent creation cannot accept `payment_method_types`. Use dynamic methods or `allowed_payment_method_types`. Earlier GA Checkout uses `payment_method_types`, while both Intent types accept the allowlist from `2026-07-29.dahlia` (lines 35–39, 83). For Checkout Sessions and PaymentIntents using the allowlist, Stripe returns the compatible subset in `payment_method_types` and the UI determines display order (lines 43–47, 85–88).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide linked to feature and product comparisons and referred readers elsewhere for integration-specific custom payment method support (lines 92, 96–99, 108). On December 29, 2026, it recommended Checkout for most integrations and explicitly listed custom payment methods as unsupported for Payment Links and supported for hosted Checkout, embedded Checkout and Elements with either Checkout Sessions or PaymentIntents (lines 92, 96–99, 108). This clarifies the documented choices without establishing a launch date. Both captures retain the same five web paths, dynamic Dashboard controls, compatibility filtering, allowlist and display-order rules, including the `2026-09-30.endive` restriction on passing `payment_method_types` when creating Checkout Sessions, PaymentIntents or SetupIntents (both dates, lines 30–47, 81–88, 96–107, 114–116).

Approved in the independent source review.

## S3018 · How extensions work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-extensions-how-extensions-work.md` → `raw/stripe-extensions-how-extensions-work-2026-12-29.md`.

**For How extensions work, what is the concrete task and what limits, prerequisites or decision points affect it?**

To run custom logic at a Stripe extension point, choose an implementation the point allows and follow its input and output contract. Billing scripts cannot call external APIs. Workflows custom action scripts can call manifest-declared endpoints through `endpointFetch()` with Stripe-managed authentication. For remote functions, you host the endpoint, verify Stripe’s signature, manage outbound authentication and respond within the point’s timeout. The guide gives 20 seconds for custom actions only (December 29, 2026, lines 17–34, 42–52, 65–68 and 104–119). Declare permissions and upload the app through the Stripe CLI. The installer grants access and the app user activates the extension before Stripe invokes it. Connected accounts configure their own installations independently (lines 125–143).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the proration example said the extension replaced default logic and returned the amount. On December 29, 2026, it says Stripe uses the script’s result to calculate prorations (line 11 in both captures). December adds examples for skipping partial-period prorations on metadata-selected products while retaining full-period invoices, and for omitting metered items with exactly zero quantity, optionally filtered by product metadata (November lines 76–77, December lines 76–79). These wording and example changes establish no rollout. Both guides say console calls produce no output and direct readers to Workbench. December explicitly permits the calls and clarifies that linting warns without failing the build (November lines 86–93, December lines 88–98). The ban on external API calls for billing scripts and the `endpointFetch()` option for Workflows custom action scripts remain unchanged (lines 67–68 in both captures).

Approved in the independent source review.

## S0044 · API v2 overview

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-api-v2-overview.md` → `raw/stripe-api-v2-overview-2026-12-29.md`.

**For API v2 overview, what is the concrete task and what limits, prerequisites or decision points affect it?**

To call `/v2` alongside `/v1`, use JSON for v2 and include `Stripe-Version` on every v2 request. SDKs and the CLI supply a version automatically. For direct calls, specify the namespace in the URL and index every query array value, even a single value (December 29, 2026, lines 18, 29–43, 55–71, 106). For a v2 `POST` or `DELETE` replay, reuse the same key for the same API in the same account or sandbox within 30 days. Stripe returns an updated response without new changes after success, retries failed work after full or partial failure, and reports an error if replay becomes impossible. A key has no effect on `GET` (lines 150–164). Test in a sandbox because test mode supports only some v2 APIs. View v2 request logs in Workbench (lines 210–214).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 said v1 always returned the first saved response, even an error (lines 172–178). December 29, 2026 clarifies that execution must have started, pre-execution failures are unsaved, and reusing a key with different parameters returns an error (lines 170–176). Both retain the same-key v1 `POST` window of 24 hours and the v2 `POST` and `DELETE` window of 30 days for the same key, API and account or sandbox. November’s v2-only limitation contradicted its own table (lines 25, 215). December consistently describes v2 thin events and support on some v1 resources (lines 21, 213). Direct query arrays still require explicit indexes even for one value. December’s curl examples use `--data-urlencode` instead of inline query strings (November lines 116–148, December lines 106–146).

Approved in the independent source review.

## S4668 · Apps on Devices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-apps-on-devices.md` → `wiki/sources/source-stripe-terminal-apps-on-devices.md` → `raw/stripe-terminal-features-apps-on-devices-overview-2026-12-29.md`.

**For Apps on Devices, what is the concrete task and what limits, prerequisites or decision points affect it?**

Deploy an Android POS app on an S700/S710, T600, Verifone UX700 or V660p, or pair a reader-based customer-facing app with a separate POS and manage communication over TCP/IP. Stripe handles payments and compliance through the Android or React Native Terminal SDK (December 29, 2026 lines 11–13, 40–65). You need an Android POS app or resources to build one. Before ordering a DevKit or uploading and deploying apps, select **Create app** under Dashboard → Terminal → Software. If disabled, ask your account manager for access. Connect platforms enable the feature on their platform account, controlled accounts cannot enable it themselves, and deployment requires `controller.is_controller` to be `true` on the connected account (lines 25–38, 167–169). Development and testing require a DevKit. Contact Support for orders beyond the unspecified account limit. API uploads are capped at 200 MB unless granted private-preview access for up to 300 MB. Requesting access does not enable it immediately. Keep storage at 8 GB or less and stay within the permission allowlist to avoid rejection (lines 72–90, 100–104, 114–116).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 directed readers to their sales representative for eligibility and pricing assessment or to the Stripe Support form for enablement if they had no sales representative. It described no extra cost on standard card-present pricing and listed up to five DevKits per user (lines 9–11, 86). December 29, 2026 instructs readers to enable Apps on Devices through Dashboard → Terminal → Software → **Create app** before ordering a DevKit or uploading and deploying apps, request access from their account manager if disabled and enable Connect integrations on the platform account. It gives an unspecified per-account DevKit limit with additional orders through Support and makes no pricing statement (lines 9–13, 25–38, 100). December individually lists S700/S710, T600, UX700 and V660p and adds `android.permission.MODIFY_AUDIO_SETTINGS` to the documented allowlist (November lines 66–72, 121–122, December lines 40–47, 137–139). Both require an Android POS app or resources to build one and a DevKit for development and testing, retain the 200 MB API limit and private preview up to 300 MB without immediate activation, and use `controller.is_controller` set to `true` for connected-account deployment (November lines 11, 52–56, 90, 152, December lines 29, 74–78, 104, 169).

Approved in the independent source review.

## S1239 · Sales-led B2B billing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-quotes.md` → `wiki/sources/source-stripe-billing-subscriptions-sales-led-billing.md` → `raw/stripe-billing-subscriptions-sales-led-billing-2026-12-29.md`.

**For Sales-led B2B billing, what is the concrete task and what limits, prerequisites or decision points affect it?**

Sales teams draft a Quote in the Dashboard or through the API, keep it in draft during negotiation, then finalize it for customer approval. Once the customer approves, the team can convert it into an invoice, subscription or multiphase installment plan, or use an approved new Quote to amend an existing deal (December 29, 2026, lines 34–38). Advanced multiphase Quotes, amendments and upfront proration of changes scheduled for the same billing period are private-preview features requiring early access (lines 9, 103, 109, 111).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide said features without a Beta label were publicly available (line 9). On December 29, 2026, it says private-preview features require early access and no longer gives that assurance for unmarked features (lines 9, 98). Both captures retain the same feature-specific preview labels and the same sequence of drafting, finalizing for customer approval and converting the approved Quote into a deal (November 7, lines 36, 100–120 and December 29, lines 36, 100–113). The wording change does not establish a rollout or account eligibility.

Approved in the independent source review.

## S0515 · Create a payment link

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-api-payment-link-create.md` → `raw/stripe-api-payment-link-create-2026-12-29.md`.

**What exact operation does Create a payment link document and what scope or prerequisite matters to a caller?**

The caller sends `POST /v1/payment_links` with required `line_items` and receives the created Payment Link. Stripe allows 20 combined line items and optional items, including at most 10 optional items. Only the `2026-12-16.endive` example calls for creating the illustrated monthly Price first and passing its ID with quantity one. The sample response has `livemode=false` (December 29, 2026, lines 9–24, 67, 98–99, 166–167 and 280–282).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For `POST /v1/payment_links`, November 7, 2026 omitted `vipps` from `payment_method_types` and described ‘Buy’ for `submit_type=pay` (lines 188–236 and 264–265). December 29, 2026 lists `vipps` and describes ‘Pay’ on the same `buy.stripe.com` hostname (lines 188–237 and 265–266). Check explicit method lists and button-label expectations against the December reference. Omitting `payment_method_types` still lets Stripe select relevant methods dynamically (both dates, lines 188–189). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (both dates, line 21), with no change to the example response or documented return value (both dates, lines 26–94, November lines 279–281 and December lines 280–282). The captures establish neither a rollout date nor account eligibility.

Approved in the independent source review.

## S3712 · Amazon Pay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-amazon-pay.md` → `wiki/sources/source-stripe-amazon-pay.md` → `raw/stripe-payments-amazon-pay-2026-12-29.md`.

**For Amazon Pay payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

If you use Stripe front-end products, enable Amazon Pay in payment method settings. If your integration requires manually listing payment methods, you can configure Amazon Pay as an accepted payment method. Activation is immediate, subject to review. Business location determines supported currencies, US accounts are USD-only and MCC `6051` is prohibited. Customers sign in on Amazon’s hosted page, Amazon controls the session duration and Stripe confirms immediately after Amazon authorizes payment. Settlement follows the standard payout schedule. Recurring payments are supported, but off-session payments are marked private preview (2026-12-29 lines 11–14, 18–50, 61–62, 154–159, 171–183, 191–195).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide listed off-session payments without a preview qualifier and called access instant provisional (lines 11–14, 164–169). The 2026-12-29 guide labels off-session payments private preview and activation immediate, subject to review (lines 11–14, 154–159). December also names Subscriptions under Billing and retains Connect support while dropping the separate account-type row. Recurring support, the US USD-only limit and immediate confirmation after Amazon authorization remain unchanged (2026-11-07 lines 18–21, 44–49, 62–63, 155–162, 178–182 and 2026-12-29 lines 18–21, 43–48, 61–62, 161–170, 179–183). These wording changes do not establish a rollout or a change in individual account eligibility.

Approved in the independent source review.

## S1147 · Automate payment retries

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-revenue-recovery.md` → `wiki/sources/source-stripe-billing-revenue-recovery-smart-retries.md` → `raw/stripe-billing-revenue-recovery-smart-retries-2026-12-29.md`.

**For Automate payment retries, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure automatic recovery for failed subscription payments, including Payment Links subscriptions, under Billing → Revenue recovery → Retries. For one-time invoices use Settings → Billing → Invoices → Advanced invoicing features. New accounts default to up to eight Smart Retries within two weeks, or you can choose up to three custom retries timed from the previous attempt (December 29, 2026, lines 9, 19–25, 49–51, 79). Stripe skips retries without a payment method, for India-issued cards or disconnected Connect accounts, and after a hard decline until it detects a new method. Scheduled hard-decline retries can increment `attempt_count` without creating a Charge (lines 11–17, 55–59). Enable supported local methods separately for recurring or one-off invoices. Cash App Pay and Amazon Pay get one attempt, after which failure immediately moves the invoice and subscription to your configured final outcome. For insufficient funds, New Zealand BECS permits one retry within 5 calendar days and PayTo permits four within 30 calendar days. Stripe disclaims responsibility for losses if it skips a local retry (lines 98–118).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide listed one New Zealand BECS retry within 30 days for insufficient funds and had no PayTo row (lines 100–109). The December 29, 2026 guide shortens that documented window to 5 calendar days while retaining the one-retry cap and lists PayTo for up to four insufficient-funds retries within 30 calendar days (lines 108–118). December explicitly covers Payment Links subscriptions, requires enabling retries for the applicable local method independently of card settings and explains that a failed single attempt with Cash App Pay or Amazon Pay immediately triggers the configured final outcome for the invoice and subscription (November lines 9–20, 94–100 and December lines 9–25, 98–106). Both captures give new accounts up to eight Smart Retries within two weeks and allow up to three custom retries measured from the previous attempt (November lines 45, 75 and December lines 49, 79).

Approved in the independent source review.

## S0422 · Create a preview invoice

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-invoices-create-preview.md` → `raw/stripe-api-invoices-create-preview-2026-12-29.md`.

**What exact operation does Create a preview invoice document and what scope or prerequisite matters to a caller?**

Call `POST /v1/invoices/create_preview` with valid customer information to calculate upcoming charges and discounts or model subscription or schedule changes. Invalid customer information raises an error. The preview cannot be listed, edited or paid. The `2026-12-16.endive` example sends `customer` and `subscription`, but the default `next` mode also describes a lookup among the customer’s subscriptions when both `subscription` and `subscription_details.items` are absent. Keep schedule and subscription inputs separate. A `recurring` estimate requires one of those subscription inputs and excludes prorations, cancellations, trials and pauses (December 29, 2026, lines 7–15, 32–39, 171–196).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

To preview a specific subscription, send its `subscription` ID with `customer` as in the December 29, 2026 `2026-12-16.endive` example. It adds payment method, product, price and subscription setup and shows `billing_reason=upcoming` with a subscription parent (lines 17–39, 64, 102–109). The November 7, 2026 `2026-10-28.endive` example set up and sent only a customer and showed `billing_reason=manual` with `parent=null` (lines 17–30, 56, 94). Both references retain the same subscription lookup and return rules (November lines 173–181, December lines 188–196). The revised example establishes no new universal subscription requirement or rollout date.

Approved in the independent source review.

## S4110 · Custom payment methods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-custom-payment-methods.md` → `wiki/sources/source-stripe-custom-payment-methods.md` → `raw/stripe-payments-payment-methods-custom-payment-methods-2026-12-29.md`.

**For Custom payment methods, what is the concrete task and what limits, prerequisites or decision points affect it?**

To offer an externally processed method, use a private-preview redirect integration if you use the `Checkout Sessions API` and your provider redirects customers to complete payment. Host an adapter, register its endpoint in the Dashboard and have it start the payment and report the result. Otherwise, display the method in your form with the `Payment Intents API`, process it in client-side code and optionally report the result to Stripe (December 29, 2026 lines 9–30, 42). Store the Dashboard type ID for `custom[type]` because the API cannot retrieve types (lines 36–53). Checkout supports only redirects. Connect and Mobile Payment Element support only form display, Express Checkout Element supports only form display in private preview, and Payment Links supports neither route. Redirects in Payment Element require Checkout Sessions. For redirect-based integrations, invoice payments require a saved custom method, customers cannot add one on the hosted invoice page, and Customer Portal users can manage existing subscriptions but cannot change a subscription’s payment method to a custom method (lines 93–98). Maintain a direct PSP integration and agreement. You or the PSP must complete and reconcile purchases. Immediately remove the method and disable the integration if the agreement ends or Stripe gives notice of or documents a prohibition. Stripe prohibits crypto-related methods for custom payment methods and third-party processing in Indonesia and Thailand (lines 106–112, 129–140).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 the guide described optional reporting and listed Checkout as supported and Express Checkout Element in private preview without distinguishing integration routes (lines 9–11, 57–63). On December 29, 2026 it directs Checkout Sessions users whose providers redirect customers to a private-preview adapter flow with mandatory result reporting. Payment-form display uses Payment Intents, retains optional reporting and excludes Checkout. Express Checkout Element is in private preview for payment-form display only and does not support redirects (lines 13–30, 42, 93–98). Both captures keep processing external, require storing the Dashboard type ID for API creation with `custom[type]`, and list Payment Links as unsupported (November lines 9, 21–31, 59–63 and December lines 9, 43–53, 93–98). The revised guide documents the distinction without establishing a rollout date.

Approved in the independent source review.

## S3008 · Set up events

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-events-set-up-events.md` → `raw/stripe-events-set-up-events-2026-12-29.md`.

**For Set up events, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure a server `POST` handler and subscribe its Workbench webhook destination to the specific event types you need. The 2026-12-29 guide recommends unversioned thin events for new integrations using supported API v1 or v2 resources. `parseEventNotification()` automatically verifies the signature, then `fetchRelatedObject()` retrieves current state or `fetchEvent()` retrieves additional event data. Choose snapshots only when an integration requires the complete `Event` payload or previous values without another call. Align the destination API version with the SDK, verify using `constructEvent()` with the raw body, `Stripe-Signature` and endpoint secret, and fetch current state before critical action because `data.object` may be stale (lines 15–34, 77–79 and 189–197). Use the CLI listening secret locally or the Workbench endpoint secret for a Dashboard-managed destination. Restrict requests to Stripe IP addresses and use a least-privilege live restricted key for production API fetches. A publishable key cannot authorize them. Store both credentials in the server platform’s secrets vault, using environment variables if it offers no vault (lines 197 and 252–270).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the Node thin handler called an undefined `client` despite initializing `stripe`, the main Node snapshot handler logged payment success, and the CLI example used npm and generic forwarding (lines 42–54, 81–125, 129–147 and 159–183). On 2026-12-29 the thin handler calls `stripe`, the main Ruby snapshot handler leaves payment processing as a TODO, and the macOS/Linux walkthrough uses an install script and explicit `--all-thin` or `--all-snapshot` forwarding (lines 42–54, 81–131, 135–152 and 163–187). The promised snapshot success log appears only in the separate Ruby verification example at a different path (December lines 187 and 214–239). Both captures recommend thin events for new integrations, reserve version-aligned snapshots for complete payloads or previous values without another call, verify signatures by format and configure selected live webhook event types in Workbench (November lines 15–34, 77–79, 185–193 and 252–266, December lines 15–34, 77–79, 189–197 and 256–270).

Approved in the independent source review.

## S0517 · The Payment Link object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-api-payment-link-object.md` → `raw/stripe-api-payment-link-object-2026-12-29.md`.

**What exact operation does The Payment Link object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference describes the `payment_link` response object. Callers can share its `url` with customers. When `active=false`, Stripe shows visitors a deactivation page that can display `inactive_message` (lines 82–86, 136–137, 268–269). Callers must request `line_items` and nullable `optional_items` with `expand` to receive them (lines 142–143, 160–161). The example shows a non-live link only (lines 48, 73).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 Payment Link object reference described `livemode=false` for test mode, omitted `vipps` from `payment_method_types` and described `submit_type=pay` as ‘Buy’ (lines 145–146, 178–226, 252–253). The 2026-12-29 reference explicitly includes sandboxes under non-live objects, adds `vipps` to the enum and describes ‘Pay’ on the unchanged `buy.stripe.com` hostname (lines 145–146, 178–227, 253–254). Interpret `false` as non-live, allow `vipps` when parsing responses and update label expectations. These descriptions establish neither a rollout date nor account eligibility. The `customer_creation=if_required` conditions stayed the same despite a revised invoice link (both dates, lines 133–134).

Approved in the independent source review.

## S3905 · iDEAL | Wero payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ideal.md` → `wiki/sources/source-stripe-ideal.md` → `raw/stripe-payments-ideal-2026-12-29.md`.

**For iDEAL | Wero payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For customers in the Netherlands paying at least 0.01 EUR, enable iDEAL | Wero in Stripe’s front-end payment method settings or follow the manual configuration guide. Activation is immediate subject to review. Check account location and category restrictions. Netherlands-based businesses must display their KvK registration number on their website. Businesses elsewhere must display the equivalent local official registration number. Disclose drop-shipping if applicable, avoid deceptive practices and provide at least two listed contact options. For Connect payments, the connected account’s name must identify its actual business (December 29, 2026, lines 12, 31–81, 191–197). The customer authorizes through their bank and Stripe immediately reports success or failure. Manual capture is unsupported. For subscriptions or later off-session payments, authentication generates a reusable SEPA Direct Debit `PaymentMethod`. The API table marks off-session payments as private preview (lines 92–96, 142–163, 165–181).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both November 7 and December 29, 2026 require Netherlands-based businesses to display their KvK registration number on their website and businesses elsewhere to display the equivalent local official registration number (November line 159, December line 54). November specified no transaction minimum in the overview. December documents a 0.01 EUR minimum, possible post-activation review, drop-shipping disclosure, a ban on deceptive practices, at least two listed contact options and an appeal route (November lines 26–111, 155–180, December lines 31–81). Both retain Dutch customers, EUR, no manual capture, SEPA for recurring payments and the instruction to rebrand in Q1 2026 and switch to Wero during 2026–2027. December explains that authentication generates the reusable SEPA method and marks off-session payments as private preview (November lines 11–16, 28–62, December lines 16–25, 77–96, 142–163). Both allow refunds within 180 days of the original payment and consider them successful after seven days without a failure signal. December explicitly prohibits cancellation after submission and requires another refund method if the refund fails (November lines 151–153, December lines 107–122).

Approved in the independent source review.

## S1241 · Custom coupons

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-billing-subscriptions-script-coupons.md` → `raw/stripe-billing-subscriptions-script-coupons-2026-12-29.md`.

**For Custom coupons, what is the concrete task and what limits, prerequisites or decision points affect it?**

To discount subscriptions or invoices, choose Stripe’s `Percentage off up to maximum` in the Dashboard or supply `script[id]` and `script[configuration]` through the API. The example gives 20% off up to USD 100 using `10000` minor units and `usd`. Apply the coupon like a standard coupon, excluding line-item coupons, Quotes, Customers and stacking with another script coupon (December 29, 2026 lines 29–66). If you author a script, verify its behavior and exclude proprietary or confidential data and malicious code. Every invocation must return a `DiscountResult` with a nonnegative numeric `discount.amount.amount` and a string `discount.amount.currency` matching the invoice currency or validation fails. Private-preview participants can submit packaged code for Stripe review. Stripe imports approved code into your chosen sandbox and applies it in live mode after you verify it there (lines 72–78, 149–151, 218–234).

PASS · Q1 covers Stripe Billing script coupons for subscription and invoice discounts. Users can select the Stripe-authored capped percentage in the Dashboard or configure it through the API. The example gives 20% off up to USD 100. Standard application excludes line-item coupons, Quotes, Customers and stacking with another script coupon. Custom authors must verify behavior, exclude sensitive information and malicious code, and return a valid nonnegative discount in the invoice currency on every invocation. Private-preview submission proceeds through Stripe review, approval, sandbox verification by the author and live application by Stripe. December 29, 2026 lines 29–66, 72–85, 149–151 and 218–234 support these distinctions.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 interface declared `DiscountCalculationFunction<C>` even though the sample imported and used `ComputeDiscountsFunction` (lines 93–97, 169, 192). The December 29, 2026 declaration now matches the sample as `ComputeDiscountsFunction<C>` (lines 81–85, 157, 180). Both captures pass `run_context`, `configuration` and `discountable_item` and require a `DiscountResult` on every call with a nonnegative numeric amount and a currency string matching the invoice currency (November lines 94–97, 242–246 and December lines 82–85, 230–234). The guide documents a naming correction without establishing an SDK migration requirement.

PASS · Q2 covers the discount calculator interface and sample. On November 7, 2026 the declaration used `DiscountCalculationFunction<C>` while the sample used `ComputeDiscountsFunction` at lines 93–97, 169 and 192. On December 29, 2026 the declaration matched the sample at lines 81–85, 157 and 180. The three inputs, `DiscountResult` return type and per-invocation amount and currency requirements remained unchanged, as shown by November lines 94–97 and 242–246 and December lines 82–85 and 230–234. Neither capture establishes a required SDK migration.

## S3734 · Bancontact payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bancontact.md` → `wiki/sources/source-stripe-bancontact.md` → `raw/stripe-payments-bancontact-2026-12-29.md`.

**For Bancontact payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a single-use Bancontact payment of at least 0.50 EUR, the customer in Belgium needs a card or app linked to a Belgian bank account. Enable Bancontact or list it manually. For connected accounts using Express Dashboard or no Stripe-hosted Dashboard, request `bancontact_payments` and confirm it is `active` before acceptance. Activation is subject to review. The customer authenticates within one hour and Bancontact immediately reports success or failure. Settlement follows the standard payout schedule. Manual capture and native recurring payments are unsupported. Billing subscriptions require `send_invoice` (2026-12-29 lines 9–21, 35–54, 111–122, 123–147 and 155–161).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the product list showed Billing and Invoicing without assigning the `send_invoice` footnote to either row. On 2026-12-29 the guide explicitly limits Subscriptions to `send_invoice` and lists Invoicing separately. Off-session payments remain marked unsupported, now with a private preview label. Both captures exclude Payment Intents with `setup_future_usage` and Setup Intents (2026-11-07 lines 100–116, 2026-12-29 lines 104–122). The December guide adds signature verification for refund webhooks and optional IP allowlisting. Both dates identify `refund.updated` or `refund.failed` as final-status notifications and require another refund method if the Refund status is `failed` (2026-11-07 lines 74–78, 2026-12-29 lines 73–82).

Approved in the independent source review.

## S3889 · FPX payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-fpx.md` → `wiki/sources/source-stripe-fpx.md` → `raw/stripe-payments-fpx-2026-12-29.md`.

**For FPX payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept domestic MYR payments from Malaysian customers, a Malaysian business must provide its Business Registration Number for processing and payouts. Enable FPX in payment method settings for Stripe front-end products or configure it manually if you list methods yourself. Activation is immediate subject to review (December 29, 2026 lines 11–39, 159–163). The customer selects a bank, authenticates there and returns to the merchant. B2C payments of 1.00–30,000.00 MYR display success immediately. B2B payments of 2.00–1,000,000.00 MYR initially display pending and display success after asynchronous confirmation. Settlement can take up to 5 business days. iOS and Android Payment Sheet supports B2C only (lines 13–14, 39, 119–121, 127–147). FPX is single-use. Billing subscriptions support only `send_invoice`. Recurring payments are unsupported, and off-session payments are marked unsupported with a Private preview label (lines 11, 41, 100–118).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide listed Billing and Invoicing without attaching its `send_invoice` footnote to a specific row. The earlier wiki summary applied it to both. The December 29, 2026 guide explicitly limits Subscriptions to `send_invoice` and lists Invoicing separately. Both exclude recurring and off-session payments, with December adding a Private preview label to the unsupported off-session entry (November lines 42, 96–112, December lines 41, 100–118). November described instant provisional access and named merchant and Connect account types. December describes immediate activation subject to review and omits that account-type row. Both retain possible post-activation review, the BRN requirement and Connect product support (November lines 12, 18–24, 103, December lines 12, 18–23, 116). Domestic MYR limits and payment displays remain unchanged. B2C payments display success immediately, while B2B payments initially display pending and display success after asynchronous confirmation (November lines 36–40, 141, December lines 35–39, 147).

Approved in the independent source review.

## S3770 · Compare the Checkout Sessions and Payment Intents APIs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-sessions-vs-payment-intents.md` → `raw/stripe-payments-checkout-sessions-and-payment-intents-comparison-2026-12-29.md`.

**For Compare the Checkout Sessions and Payment Intents APIs, what is the concrete task and what limits, prerequisites or decision points affect it?**

For most payments during checkout, Stripe recommends the `Checkout Sessions API` with the Payment Element. When the customer is absent, use the `Off-Session Payments API` to charge a saved payment method without a checkout UI. Checkout supports Smart Retries or custom retries for failed off-session payments. Choose the `Payment Intents API` if you need to manage the payment flow yourself, including calculating the final amount, building checkout features and implementing retry logic (December 29, 2026, lines 9, 13–15, 23–31, 48).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the comparison was specific to Elements and had no failed-payment recovery row (lines 13–15, 34–46). On December 29, 2026, it directs readers charging a saved payment method while the customer is absent to the `Off-Session Payments API` and contrasts Checkout’s Smart Retries or custom retries with implementing retries in a direct `Payment Intents` integration (lines 13–15, 31, 48). Both captures recommend `Checkout Sessions` with the Payment Element for most integrations (line 9 in both).

Approved in the independent source review.

## S3932 · Link with Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-link.md` → `wiki/sources/source-stripe-checkout-link.md` → `raw/stripe-payments-link-checkout-link-2026-12-29.md`.

**For Link with Checkout, what is the concrete task and what limits, prerequisites or decision points affect it?**

For hosted or embedded Checkout, first build a Checkout payment integration. Enable Link in Dashboard and remove an existing `payment_method_types` list for dynamic methods. Currency restricts display. For cards collected for future use with Setup Intents, Stripe directs you to list methods manually. When manually creating a Checkout Session, include `link` and `card` in `allowed_payment_method_types` and use one currency for all line items. The list only filters enabled, eligible methods. The Ruby sample omits it (December 29, 2026, lines 11, 18–38, 51–77). A card-only list can still let Checkout offer Link for saving and autofilling card details, depending on eligibility and settings. Set `wallet_options.link.display` to `never` at Session creation to hide Link without changing Dashboard settings or removing other accepted methods. The example uses embedded `setup` mode. To disable Link across Sessions sharing a configuration, change each configuration separately in Dashboard and allow for a possible delay of a few minutes (lines 105–129).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the manual Checkout Session instructions used `payment_method_types` (lines 51–57). On December 29, 2026, they use `allowed_payment_method_types` and explicitly require enabling Link in Dashboard because the list only filters enabled, eligible methods (lines 51–58). Both require `link` and `card` and one currency across all line items. Both retain dynamic methods with a manual-listing exception for saving cards with Setup Intents (lines 26–38 in both captures). November described disabling Link per configuration in Dashboard, with a possible delay of a few minutes (lines 104–108). December retains that option and explains that a card-only allowlist can still permit Link autofill. Setting `wallet_options.link.display` to `never` when creating one Session hides Link while preserving other accepted methods. The embedded `setup` example illustrates the instruction (lines 105–129).

Approved in the independent source review.

## S1120 · Bank reconciliation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bank-reconciliation.md` → `wiki/sources/source-stripe-bank-reconciliation.md` → `raw/stripe-bank-reconciliation-2026-12-29.md`.

**For Bank reconciliation, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard Bank reconciliation report to check how much of each Stripe payout reached the bank and what remains outstanding. The December 29, 2026 guide limits access to direct US-based Stripe accounts on automated payout schedules, excluding Connect accounts, users outside the United States, and manual or instant payouts. Link the receiving account unless already linked and approve statement access so Stripe can match deposits automatically (lines 19–42). Check `reconciliation_status` separately from `payout_status`. The example shows 100 USD paid but unreconciled on February 4 (lines 112–115, 126–132). Data can be delayed, and users are responsible for checking accuracy and completeness (lines 136–138).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 daily automatic payout example used 2 business days, explained the missing February 4 bank credit by reference to Sunday and showed 120 USD in transit on February 5 (lines 50, 65, 92, 114). The December 29, 2026 example counts 2 calendar days including weekends and holidays, simply assumes the February 4 payout has not been credited and shows 110 USD in transit on February 5 (lines 50, 65, 92, 114). Both guides retain the direct US-based account and automated payout restrictions, automatic matching after statement access, and the February 4 example of 100 USD paid but unreconciled (both captures, lines 19–31, 115). The revised example does not establish a change to actual payout schedules or bank credit timing.

Approved in the independent source review.

## S1222 · Pause payment collection

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-pause.md` → `wiki/sources/source-stripe-subscriptions-pause-payment.md` → `raw/stripe-billing-subscriptions-pause-payment-2026-12-29.md`.

**For Pause payment collection, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Dashboard or update `pause_collection[behavior]` to pause collection while the subscription stays `active`, invoices continue and the customer retains access. Earlier invoices are retried unless voided. Choose `void`, `keep_as_draft` or `mark_uncollectible` for new invoices. Under `mark_uncollectible`, Stripe applies existing customer balance and marks fully covered invoices `paid`, otherwise `uncollectible` (2026-12-29, lines 9–30, 34–55). Set `pause_collection[resumes_at]` to a Unix timestamp or unset `pause_collection` to resume manually. Scheduled updates continue and phase changes do not clear a directly set pause (lines 71–77, 83–100). After resumption, set `auto_advance=true` on each draft to collect. Run the Workflows template with the subscription ID only if you kept invoices as drafts and want to charge for every paused period (lines 102–135).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the guide directed you to resume subscription collection, then enable `auto_advance=true` on each retained draft through the Dashboard or API (lines 107–136). On 2026-12-29, those instructions remained and the guide added a no-code Workflows template that takes the subscription ID after resumption and enables automatic collection on every draft. Use it only if you chose **Keep invoices as drafts** and want to charge for all paused periods (lines 102–135). Both captures instruct you to unset `pause_collection` for manual API resumption despite the revised curl example (2026-11-07, lines 95–105 and 2026-12-29, lines 92–100).

Approved in the independent source review.

## S0416 · The Invoice Item object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-invoiceitems-object.md` → `raw/stripe-api-invoiceitems-object-2026-12-29.md`.

**What exact operation does The Invoice Item object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 REST reference describes the `invoiceitem` response object. Callers can read the nullable, expandable `invoice` ID to identify the associated invoice. The non-live example shows an unattached item (lines 12, 20–21, 49–50, 83–84). Stripe can invoice the item only when all `invoicing_rules` are satisfied. A caller who tries to update a field listed in `frozen_fields` gets an error (lines 76–81, 86–87).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, `amount` was described as expected to equal `unit_amount * quantity`, and `livemode=false` was described for test mode (lines 52–53, 89–90). On December 29, 2026, the formula was absent and `livemode=false` explicitly covered all non-live objects, including sandboxes (lines 52–53, 89–90). Use the returned integer `amount` in the specified currency and avoid using `false` alone to distinguish test mode from a sandbox. The edits establish no change to request validation or runtime calculation.

Approved in the independent source review.

## S3737 · Bank redirects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bank-redirects.md` → `wiki/sources/source-stripe-bank-redirects.md` → `raw/stripe-payments-bank-redirects-2026-12-29.md`.

**For Bank redirects, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 Bank redirects tables to select a bank payment method for your integration. Customers normally authenticate and approve the transaction at their bank before returning to your site. BLIK requires no browser redirect, and redirecting methods may require `return_url` at confirmation (lines 16–18, 40–50). All seven API rows support `PaymentIntents`, none supports manual capture, and only BLIK and iDEAL | Wero support `SetupIntents` and `setup_future_usage` (lines 40–50). The matrix says cards and bank debits support both future usage values, while other types either lack support or allow only `off_session`. BLIK payments (December 29, 2026, lines 7–10, 153, 190) classifies BLIK as a bank debit and documents recurring payments using `setup_future_usage=off_session` on a `PaymentIntent` or `usage=off_session` on a `SetupIntent` without an initial payment. Request `blik_payments` before `blik_recurring_payments` on the platform and each connected account accepting recurring payments. Both capabilities must be active before using either recurring setup path. The guides establish neither exclusive `off_session` use nor confirmed `on_session` support for BLIK. For subscriptions, Bank redirects (lines 25–34) restricts Bancontact, EPS, FPX, P24 and iDEAL | Wero to `send_invoice`. EPS, FPX and P24 exclude Checkout subscription and setup modes. iDEAL | Wero requires Checkout subscription mode for subscriptions and customer authentication for each payment, with no `charge_automatically` for subscriptions or invoices.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Bank redirects marked Bancontact `setup_future_usage` supported by saving bank details as SEPA Direct Debit. On December 29, 2026, it marked that field unsupported and omitted the SEPA note. Bancontact `SetupIntents` remained unsupported (both captures, lines 42, 50). November’s BLIK Payment Element footnotes excluded collecting details before creating a `PaymentIntent` and using Elements with the Checkout Sessions API (lines 28, 34). Its separate API footnote excluded BLIK deferred intent creation (lines 43, 50). December omits these exclusions without establishing availability for those paths (lines 28, 34, 43, 50). Both dates retain BLIK support for `SetupIntents` and `setup_future_usage`, its no-redirect designation, the exclusion of manual capture across all seven API rows and the same future usage distinction between cards and bank debits and other methods (lines 40–50). BLIK payments (December 29, 2026, lines 7–10, 153, 190) classifies BLIK as a bank debit and documents `off_session` for recurring setup. Neither an exclusive BLIK value nor `on_session` support is established by these passages.

Approved in the independent source review.

## S1149 · Pause subscriptions after payment failure

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-revenue-recovery.md` → `wiki/sources/source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure.md` → `raw/stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure-2026-12-29.md`.

**For Pause subscriptions after payment failure, what is the concrete task and what limits, prerequisites or decision points affect it?**

In Dashboard Billing > Revenue recovery > Retries, configure Stripe to pause eligible flexible-mode subscriptions after the first failed renewal payment, the final failed attempt or both. First-failure pause excludes initial invoices, requires retries and requires a final action of cancel or pause. Failed pending-update invoices leave the subscription active. If Stripe cannot apply a configured pause, first failure leaves it `past_due` and final failure cancels it (December 29, 2026, lines 15–39). Pausing stops new subscription invoices but leaves the triggering invoice open. Choose manual resumption or automatic resumption on payment or manual marking as `uncollectible` of the triggering invoice and any resulting resumption invoice (lines 41–52, 58–86). For scheduled cancellation, use a fixed `cancel_at` date because `cancel_at_period_end=true` cancels at pause time (lines 95–101).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide ended at pause identification without addressing scheduled cancellation (lines 88–93). The December 29, 2026 guide now recommends a fixed `cancel_at` date when payment-failure pausing is enabled. It explains that pausing sets `current_period_end` to the pause time, so `cancel_at_period_end=true` cancels the subscription then instead of at the original period end (lines 95–101). Both captures retain the same flexible-mode eligibility, first-renewal and final-failure options, and invoice settlement rules for automatic resumption (November 7 and December 29, lines 15–39 and 58–86).

Approved in the independent source review.

## S3875 · Stripe Elements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-web-elements-overview.md` → `raw/stripe-payments-elements-2026-12-29.md`.

**For Stripe Elements, what is the concrete task and what limits, prerequisites or decision points affect it?**

Developers building a custom web checkout can use the Payment Element with `Checkout Sessions` for most integrations, from basic payments using `price_data` to checkout with tax, discounts and shipping. Adaptive Pricing and the Currency Selector Element require `Checkout Sessions`. Use `Payment Intents` to supply the final amount and build checkout logic yourself. The feature list links to `Payment Intents` guidance, while `Checkout Sessions` users should start with the Elements quickstart and Checkout guides (December 29, 2026, L9, L13, L31, L49, L55–57). With `ui_mode: "elements"`, the Checkout Session client secret initializes Checkout and the client requests confirmation through `checkout.confirm()` in React or `actions.confirm()` after `checkout.loadActions()` in the HTML example (L9).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the feature list had no explicit API routing note and the HTML example called `createPaymentElement()` twice (L9, L19–31). On December 29, 2026, the guide identifies the feature links as `Payment Intents` guidance, directs `Checkout Sessions` users to the Elements quickstart and Checkout guides, and removes the extra creation call from the example (L9, L19–33). Both captures recommend `Checkout Sessions` with the Payment Element for most integrations and show the same React and HTML confirmation paths (November L9, L53–55 and December L9, L55–57). The example edit establishes no SDK behavior change.

Approved in the independent source review.

## S4163 · Save and retrieve customer payment methods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-saved-payment-methods.md` → `wiki/sources/source-stripe-payment-element-saved-pms.md` → `raw/stripe-payments-save-customer-payment-methods-2026-12-29.md`.

**For Save and retrieve customer payment methods, what is the concrete task and what limits, prerequisites or decision points affect it?**

The 2026-12-29 guide shows businesses using the Payment Element with Payment Intents how to save and redisplay payment methods with GDPR-compliant customer consent for one-time or recurring transactions. Elements users with Checkout Sessions should follow the separate Checkout guide (L7–18). For recurring payments, selecting the future-purchases checkbox when shown at confirmation sets `allow_redisplay` to `always` for the subscription and future sessions. Leaving it unchecked sets `limited` for that subscription only. Removing a reusable method from **Saved** also removes it from an ongoing subscription using it, so Stripe recommends disabling removal there and managing changes on an account page showing subscriptions (L43–51). Existing customer-attached `unspecified` methods are hidden by default. Both redisplay options require a Customer Session. Update the method to `always` only with proper consent collected when saving, or include `unspecified` in the session filters (L53–63).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the Payment Element guide sent existing integrations to `payments/save-during-payment.md` without distinguishing APIs (L7, L16). On 2026-12-29 it explicitly scopes the guide to Payment Intents, selects `payment-ui=elements` for new integrations, routes existing Payment Intents integrations to `payments/advanced/save-during-payment.md` and sends Elements users with Checkout Sessions to `payments/checkout/save-customer-payment-methods.md` (L7, L16–18). Both captures retain the same recurring-payment checkbox outcomes, the warning that removal also affects an ongoing subscription using the method, and the Customer Session requirement for both ways to redisplay existing `unspecified` methods (2026-11-07 L41–61 and 2026-12-29 L43–63).

Approved in the independent source review.

## S3878 · EPS payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-eps.md` → `wiki/sources/source-stripe-eps.md` → `raw/stripe-payments-eps-2026-12-29.md`.

**For EPS payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept EPS from Austrian customers, enable it in Stripe front-end payment method settings or configure it in your manual list. Activation is immediate subject to review. The customer has up to one hour to authorize a single-use EUR payment of at least 1.00 EUR at their bank. They see success or failure immediately and may optionally return to your website. Settlement follows the standard payout schedule. Subscriptions require `send_invoice` collection, and recurring and off-session payments are unsupported. You can submit irreversible full or partial refunds through the Dashboard or Refunds API within 365 days of payment, up to the original amount in total. Verify refund webhook signatures and check `Refund.status` for `succeeded` or `failed`. On failure Stripe restores the funds to your Stripe balance and you must refund another way. (2026-12-29 lines 9–22, 35–41, 56–82, 100–118, 119–143, 151–155.)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide allowed EPS refund submission within 180 days of payment and listed Billing with an unassigned `send_invoice` footnote. The 2026-12-29 guide allows 365 days and explicitly limits Subscriptions to `send_invoice`. It adds signature verification guidance for refund webhooks and optional IP allowlisting. Both guides exclude recurring and off-session payments, with December adding a private preview label to the unsupported off-session entry. Both retain the 1.00 EUR minimum for Austrian customers, one-hour bank authorization limit, irreversible refund submission and obligation to refund another way after failure. (2026-11-07 lines 35–42, 57–78, 96–112, 127–137 and 2026-12-29 lines 35–41, 56–82, 100–118, 133–143.)

Approved in the independent source review.

## S3868 · Customize payment methods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-payment-element-customize-payment-methods.md` → `raw/stripe-payments-customize-payment-methods-2026-12-29.md`.

**For Customize payment methods, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure which eligible methods customers see in the Payment Element. The December 29, 2026 guide describes Dashboard dynamic methods as the default in the latest API version, without naming a version, or you can specify `allowed_payment_method_types` on PaymentIntent creation. Unsupported methods stay hidden. `paymentMethodOrder` prioritizes available choices and leaves the rest dynamically ordered. Stripe says Finland and Sweden require debit before credit at checkout (lines 18–40). Accordion layout shows up to five methods by default and `layout.visibleAccordionItemsCount` set to `0` shows all available methods (lines 110–125). Set `disallowedCardBrands` and `disallowedCardFundingTypes` on the Elements group without blocking every brand or every funding type. These browser filters exclude Link and Link-shared cards. Unresolved funding passes the funding filter, Apple Pay can’t filter prepaid cards and Google Pay can’t filter debit cards. Use Radar or check the ConfirmationToken’s card brand and funding on your server before confirming a permitted PaymentIntent. Decide whether to reject indeterminate funding. For Elements with Checkout Sessions, Checkout enforces blocked funding types at confirmation (lines 44–69, 99–108).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe explained that browser validation did not enforce server policy and advised deciding whether to reject indeterminate funding for strict enforcement. It did not specify how the funding filter handled those cards or whether the filters covered Link (lines 44–48, 93–102). On December 29, 2026, Stripe explicitly says both browser filters exclude Link and Link-shared cards, the funding filter allows cards whose funding it cannot determine, and you should decide whether to reject them on your server. It also directs Elements users with Checkout Sessions to restriction settings at Session creation (lines 44–54, 99–108). Both guides retain Radar or server-side ConfirmationToken checks, the Apple Pay prepaid and Google Pay debit filtering limits, and Checkout’s enforcement of blocked funding types at confirmation for Elements with Checkout Sessions (November lines 97–102, December lines 103–108). Eligibility, ordering and accordion count instructions also remain unchanged (November lines 18–40, 104–119, December lines 18–40, 110–125).

Approved in the independent source review.

## S3686 · Build an advanced integration with Elements and the Payment Intents API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-elements-advanced-payments.md` → `raw/stripe-payments-advanced-2026-12-29.md`.

**For Build an advanced integration with Elements and the Payment Intents API, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use `Stripe Elements` with the `Payment Intents API` when you need your own checkout components and infrastructure. Your systems calculate totals, discounts, taxes and shipping, manage checkout state and handle changing `PaymentIntent` status. Stripe recommends `Checkout Sessions` with the Payment Element for most integrations because `Payment Intents` requires significantly more code. `Adaptive Pricing` is exclusive to `Checkout Sessions` (December 29, 2026, L9–19).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, readers could compare both APIs in feature and payment scenario tables, including IC+ restrictions (L19–53). On December 29, 2026, the guide instead explains the checkout responsibilities of `Payment Intents` integrators and links to a dedicated quickstart (L13–25). It now explicitly distinguishes `Setup Intents` for saving details for later from `Payment Intents` for saving during payment (November L77–79, December L49–51). Both captures recommend `Checkout Sessions` for most integrations and identify `Adaptive Pricing` as exclusive to it (both L9). Removing the tables does not establish a change in support or pricing eligibility.

Approved in the independent source review.

## S0290 · Update a customer

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-customers-update.md` → `raw/stripe-api-customers-update-2026-12-29.md`.

**What exact operation does Update a customer document and what scope or prerequisite matters to a caller?**

Call `POST /v1/customers/:id` with the existing Customer’s required ID and the fields to change. Stripe leaves omitted parameters unchanged, returns the Customer on success and raises an error for invalid inputs. The example creates a test Customer first and updates only metadata (2026-12-29 lines 7, 11–25, 48–51, 64–65 and 151–153). When calculating taxes, supply `address` and consider the recommended `tax` details. Supply `source` if the Customer lacks a valid source and you are subscribing them to an automatically charged non-free plan. It deletes any previous default source. A new valid card supplied this way retries the latest open invoice with automatic collection enabled for each current automatically billed `past_due` subscription, without counting as an automatic retry or changing the next scheduled payment. Selecting an attached `default_source` does not trigger that retry (lines 7, 67–68, 81–86 and 134–142).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 Customer Update parameter list went directly from `invoice_settings` to `metadata` (lines 106–110). The 2026-12-29 list documents optional `marketing_attributions` as an array of objects (lines 106–113). Prepare up to 10 advertising attributions before setting the field because it can be set only once. The curl example adds a trailing colon to the secret-key argument and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 21–24). Neither example establishes a rollout date or minimum version. The success and invalid-parameter results are unchanged (2026-11-07 lines 148–150 and 2026-12-29 lines 151–153).

Approved in the independent source review.

## S2883 · Get started with custom objects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-custom-objects-get-started.md` → `raw/stripe-custom-objects-get-started-2026-12-29.md`.

**For Get started with custom objects, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the 2026-12-29 guide, a developer whose Stripe account has custom objects private-preview access defines a support ticket in a private Stripe app, uploads the app to a sandbox and creates records through the API or generated Node.js SDK. Use Node.js 22 or later, pnpm 10, Stripe CLI 1.52.1 or later, apps plugin 1.25.1 or later and generate plugin 0.13.0 or later. Match the CLI login to the sandbox for `STRIPE_SECRET_KEY` and use a restricted key with Write access to **Extend** → **Object Records** for record requests (lines 9–38). Each definition needs exactly one `@primaryField`. The first upload publishes `0.0.1` asynchronously. Use `--wait` or wait a few minutes and retry if the definition is missing or a record request returns `not_found` (lines 87–107). Set `2026-10-28.preview` or later on every request through `Stripe-Version`, CLI `--stripe-version` or SDK request option `apiVersion`. Record creation also needs `Stripe-Custom-Object-Versions`. The example uses `support_tickets@0.0.1` and a customer from that sandbox. The response includes an `objrec_` ID. The preview Dashboard is read-only, so use the API or SDK for writes (lines 19, 109–169).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the guide required apps plugin 1.22.0 or later and generate plugin 0.12.0 or later, said an uploaded app ID could not change and set `apiVersion` on the SDK client (lines 16–19, 48, 144–150). On 2026-12-29 it requires 1.25.1 or later and 0.13.0 or later respectively, says the app ID can change after upload and places `apiVersion` in SDK request options (lines 16–19, 48, 146–161). The November example disabled configurable retries with `maxNetworkRetries: 0` but warned that certain closed connections could still trigger one retry, create lacked idempotency keys and duplicates were possible. It advised storing an identifier for reconciliation (2026-11-07 lines 144–166). December omits the setting and warning without establishing that retry behavior or idempotency support changed (2026-12-29 lines 146–165). Both captures require a Stripe account with custom objects private-preview access and a sandbox. Both retain API minimum `2026-10-28.preview`, first definition version `0.0.1`, the record version header and the read-only Dashboard (2026-11-07 lines 17–19, 97, 111, 172 and 2026-12-29 lines 17–19, 97, 111, 169).

Approved in the independent source review.

## S0219 · Create a credit note

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-credit-notes-create.md` → `raw/stripe-api-credit-notes-create-2026-12-29.md`.

**What exact operation does Create a credit note document and what scope or prerequisite matters to a caller?**

To adjust a finalized invoice, call `POST /v1/credit_notes` with `invoice` and one of `amount`, `lines`, or `shipping_cost`. Specify `amount` in the smallest currency unit. The `2026-12-16.endive` example credits one unit of an invoice line and its setup omits finalization. Success returns a credit note object (2026-12-29 lines 7, 19–38, 100–106, 123–124, 156–161). The note first reduces `amount_remaining` and `amount_due` without going below zero. Allocate all excess across refunds, customer balance credit or outside credit. If also using the Refund API separately, keep combined credits and refunds within the invoice’s paid amount (lines 7–17).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 `2026-10-28.endive` curl example sent only `invoice` (lines 28–35). The 2026-12-29 `2026-12-16.endive` example adds a trailing colon to the curl credential and supplies `lines[0][type]=invoice_line_item`, the invoice line ID and quantity 1 (lines 28–38). For a finalized invoice, use the applicable line ID and quantity when following that example, or supply `amount` or `shipping_cost` as appropriate. Both captures require a credit input and return a credit note on success. The example revision establishes no rollout or new line-item requirement (2026-11-07 lines 7, 97–103, 156–158 and 2026-12-29 lines 7, 100–106, 159–161).

Approved in the independent source review.

## S0674 · The Refund object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-refunds.md` → `wiki/sources/source-stripe-api-refunds-object.md` → `raw/stripe-api-refunds-object-2026-12-29.md`.

**What exact operation does The Refund object document and what scope or prerequisite matters to a caller?**

This REST reference describes the returned Refund object. A caller can read `application` to identify the Connect application that created the refund or use `expand` to request the object. The creator can differ from the application on the associated Charge or PaymentIntent, and null does not rule out a Connect creator (2026-12-29, Attributes, lines 48–49).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 reference listed `amount` immediately before `balance_transaction` (lines 45–49). The 2026-12-29 reference adds the nullable, expandable `application` field between them (lines 45–52). Use the Refund’s own field for Connect creator attribution because the Charge or PaymentIntent application can differ, and treat null as inconclusive. The comparison establishes neither a new creation input nor a rollout date.

Approved in the independent source review.

## S0045 · How API versioning works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-node-sdk.md` → `wiki/sources/source-stripe-api-versions.md` → `raw/stripe-api-versions-2026-12-29.md`.

**For How API versioning works, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose the API version that determines which parameters you can send and which objects Stripe returns. Stripe uses an explicit `Stripe-Version` header, otherwise the server-side SDK’s pin when applicable, then the account default set on the first API request. Every organization API key request requires the header. You can set a sandbox default at creation or change it later without changing the live account’s default API version. If you omit the choice, a sandbox copying settings inherits the live default at setup and a blank sandbox uses the latest API version. Monthly API updates within a named release line are backward-compatible, but twice-yearly major releases can require code changes (2026-12-29 lines 9–19, 30–42, 48–50, 74–76).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe named `2026-10-28.endive` and described choosing a sandbox default at creation and inheriting the live default when copying settings (lines 11, 42–44). On 2026-12-29, Stripe named `2026-12-16.endive` and explicitly documented changing the sandbox default afterward without changing the live account’s default API version. It clarified that when you choose no version, sandboxes that copy settings inherit the live default at setup and blank sandboxes use the latest API version (lines 11, 42). Both guides retain the same request selection order of explicit header, server-side SDK pin and account default, with `Stripe-Version` mandatory for organization API keys (2026-11-07 lines 30–40, 50–52 and 2026-12-29 lines 30–40, 48–50).

Approved in the independent source review.

## S3768 · Build a payments page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-build-payments-page.md` → `raw/stripe-payments-checkout-2026-12-29.md`.

**For Build a payments page, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept one-time or subscription payments on your website, choose one of three `Checkout Sessions` UIs. Stripe describes more than 125 local payment methods for website payment acceptance and directs you to Checkout studio to build and manage the integration (December 29, 2026, lines 7–17). Recommended Full page lets customers enter payment details on an embedded page or through a Stripe-hosted redirect and includes a full order summary. Embedded form keeps customers on your site with a limited summary. Elements gives you full CSS control but no built-in summary and requires the most maintenance. For a custom Elements flow, Stripe also links to `Payment Intents` and an API comparison (lines 20–38).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the overview introduced prebuilt UIs and compared Full page, Embedded form and Elements using `Checkout Sessions` (lines 7, 15–34). On December 29, 2026, it names the three options upfront and explicitly directs readers considering a custom Elements flow to `Payment Intents` and an API comparison (lines 7, 15, 38). The Embedded form description and Elements column heading now link to quickstarts (November 7, lines 21, 26 and December 29, lines 23, 28). Both captures recommend Full page and give the same built-in features, order summaries, maintenance, hosting, complexity and customization options (November 7, lines 26–34 and December 29, lines 28–36).

Approved in the independent source review.

## S0399 · The Invoice Line Item object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-invoice-line-item-object.md` → `raw/stripe-api-invoice-line-item-object-2026-12-29.md`.

**What exact operation does The Invoice Line Item object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference describes the `line_item` response object. Callers reading its nullable `parent` should expect current subscription metadata when `parent.type` is `subscription_item_details` and `parent.subscription_item_details.invoice_item` is null, unless someone directly updated the line with different metadata after creation (lines 55–56 and 82–86). The non-live example has an `invoice_item_details` parent and does not illustrate that inheritance rule (lines 19–31).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, Stripe described subscription metadata inheritance using `type=subscription` and associated `livemode=false` with test mode (lines 79–83). On December 29, 2026, Stripe specifies that callers should check for `parent.type=subscription_item_details` and a null `parent.subscription_item_details.invoice_item` before relying on current subscription metadata, still subject to a direct update with different line metadata after creation. Treat `livemode=false` as non-live, including sandboxes (lines 79–86). These are documentation changes with no stated rollout date.

Approved in the independent source review.

## S0038 · Use your own checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-sellers-use-cases-retail-ucp.md` → `raw/stripe-agentic-commerce-sellers-use-cases-retail-ucp-2026-12-29.md`.

**For Use your own checkout, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept agent payments in your own UCP checkout, use a Stripe account with a profile and a checkout that accepts a payment instrument at completion. Declare `com.stripe.payments` with your Stripe profile ID in `config.business_profile` and `testmode` or `livemode` in `config.environment`. Each agent needs a confirmed commerce relationship in the same environment before tokenizing a card. Use `apple_pay` in this handler and `com.google.pay` for Google Pay completion. Wallet tokens are not SPTs (2026-12-29, lines 18–30).

For cards, the agent sends an SPT scoped to your checkout, profile and total in `credential.token`. On your server, create and confirm a `PaymentIntent` using `payment_method_data[shared_payment_granted_token]`, the checkout `total` as `amount` and a restricted key with PaymentIntents write permission stored outside your code. The example uses `2026-09-30.preview`. Complete checkout on success or return `payment_failed` with `recoverable` severity on failure (lines 34–78). Sandbox testing checks PaymentIntent success and a signature-verified `shared_payment.granted_token.deactivated` event. Live testing with a one-time Link SPT charges the selected payment method, so use a small amount (lines 80–96).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For sellers declaring `com.stripe.payments` in their own UCP profile, `config.environment` changed from `sandbox` or `production` on 2026-11-07 (line 28) to `testmode` or `livemode` on 2026-12-29 (line 28). Both captures retain the Stripe profile ID in `config.business_profile`, the same-environment commerce relationship required for card tokenization and the separate Google Pay handler (lines 22–30 in both). The heading changed from “Accept programmatic payments” to “Accept agentic payments” (line 32 in both). The card SPT flow, server-side PaymentIntent confirmation, `2026-09-30.preview` examples and warning that live tests charge the selected payment method stayed the same (lines 34–96 in both).

Approved in the independent source review.

## S1034 · Create an Event Destination

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-api-v2-core-event-destinations-create.md` → `raw/stripe-api-v2-core-event-destinations-create-2026-12-29.md`.

**What exact operation does Create an Event Destination document and what scope or prerequisite matters to a caller?**

Call `POST /v2/core/event_destinations` with `name`, `enabled_events`, `event_payload` and `type` to create and receive an Event Destination object. Choose Amazon EventBridge, Azure Event Grid or a webhook at creation because updates cannot change the transport. Use `events_from` to scope event types to source accounts or organizations. Snapshots contain versioned resource objects, while thin notifications identify a resource so you can fetch the complete event or current resource state. Omit `snapshot_api_version` for thin events. Live webhooks require HTTPS, and sandboxes also support HTTP. Public API clients must include `webhook_endpoint.signing_secret` in `include` at creation to receive it because later retrieval is unavailable. The example shows only a non-live thin webhook requesting the URL, with a null signing secret (2026-12-29, lines 11–60, 64–89, 100–116 and 127–132).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the create reference showed an `enabled` response but listed no initial `status` parameter (lines 51 and 115–121). On 2026-12-29, it documents optional `status` with an `enabled` default. Set `status` to `disabled` when creating the destination to prevent delivery attempts until enabled, then use the enable and disable actions for subsequent changes (lines 118–125). The example still returns `enabled` and changes its `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (lines 14 and 51 in both captures). These captures do not establish when support began.

Approved in the independent source review.

## S4091 · Control billing details collection

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-payment-element-billing-details.md` → `raw/stripe-payments-payment-element-control-billing-details-collection-2026-12-29.md`.

**For Control billing details collection, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure the Payment Element’s `fields.billingDetails` to choose what it collects from the customer. By default, `auto` lets Stripe choose per payment method without additional billing details at confirmation. Use `always` for the billing name, with method-specific settings taking precedence, or `if_required` for only the address fields needed to pay. The latter may raise network fees on network cost plus pricing and affect authorization rates (December 29, 2026, L11–16, L55–59, L71–100). If you collect details elsewhere, `never` hides all or selected fields across payment methods and your integration must supply omitted fields at confirmation. The `stripe.confirmPayment()` example covers a hidden address. For a full address, the Address Element in billing mode attaches collected details automatically at confirmation (L18–53, L102–104).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 `stripe.confirmPayment()` example placed the hidden address at `payment_method.billing_details.address` (L33–49). The December 29, 2026 example places it at `confirmParams.payment_method_data.billing_details.address` and includes `elements`, `confirmParams.return_url` and a sample `state` (L33–53). Both captures require manually supplying fields hidden with `never` at confirmation (L20–33 in both) and retain the same `auto`, `if_required` and `always` choices (L11–16 in both). The example revision does not establish a new SDK rule or make `state` universally required.

Approved in the independent source review.

## S0566 · List PaymentMethods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-api-payment-methods-list.md` → `raw/stripe-api-payment-methods-list-2026-12-29.md`.

**What exact operation does List PaymentMethods document and what scope or prerequisite matters to a caller?**

Call `GET /v1/payment_methods` to retrieve PaymentMethod objects in `data`. Both `customer` for a Customer ID and `customer_account` for an Account ID are optional. Creating a Customer is a prerequisite for the illustrated card request, which uses `limit=3`, rather than a general listing requirement. Without a `type` filter, results exclude `custom` (December 29, 2026, lines 9–25, 100–104, 115–116 and 178–180).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The November 7, 2026 reference omitted `vipps` from the `type` enum (lines 115–175). The December 29, 2026 reference lists it (lines 115–176), so callers seeking only Vipps PaymentMethods can specify `type=vipps` on `GET /v1/payment_methods`. The example moves from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the curl username argument (both dates, lines 19–24). Neither capture establishes a rollout date or a required version upgrade.

Approved in the independent source review.

## S0224 · Preview a credit note

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-credit-notes-preview.md` → `raw/stripe-api-credit-notes-preview-2026-12-29.md`.

**What exact operation does Preview a credit note document and what scope or prerequisite matters to a caller?**

Call `GET /v1/credit_notes/preview` with the invoice ID and one of `amount`, `lines`, or `shipping_cost` to obtain a credit note object without creating it. Use an integer in the smallest currency unit for `amount`. The `2026-12-16.endive` example sets up a customer and invoice and previews one invoice line with quantity 1. Its test response shows `issued`, which does not confirm issuance (2026-12-29 lines 5–28, 33–35, 68–79, 92–96, 113–114, 146–151).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 `2026-10-28.endive` request showed only `invoice` despite the documented credit-input requirement (lines 18–25, 89–93). The 2026-12-29 `2026-12-16.endive` request adds `lines[0][type]=invoice_line_item`, an invoice line ID and quantity 1 (lines 18–28, 92–96). For `GET /v1/credit_notes/preview`, continue supplying the invoice ID and one of `amount`, `lines`, or `shipping_cost`. The revised example resolves the omission without documenting a change to the parameters or preview result (2026-11-07 lines 7, 27–148, 2026-12-29 lines 7, 30–151).

Approved in the independent source review.

## S0435 · Approve an authorization

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-api-issuing-authorizations-approve.md` → `raw/stripe-api-issuing-authorizations-approve-2026-12-29.md`.

**What exact operation does Approve an authorization document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference documents `POST /v1/issuing/authorizations/{id}/approve` for a pending Issuing `Authorization`. Callers should use the required Authorization ID within the real-time authorization timeout window. Stripe deprecates this operation in favor of approving directly in the webhook response (lines 5–15, 146–149). When `pending_request.is_amount_controllable` is `true`, callers may supply a positive integer `amount` below `pending_request.amount`. For higher values, Stripe approves the requested amount except for fuel dispenser status checks. Use `decline` to decline (lines 151–152). The result is an approved Authorization. The test example shows `approved=true` with `status=pending` and no transactions, so it does not demonstrate capture (lines 27, 108, 134–135, 157–159).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Stripe described `amount` as controlling the hold without specifying the result of a higher value (lines 151–152). On 2026-12-29, Stripe explicitly documents approving less than `pending_request.amount` and says a higher value results in approval of the requested amount except for fuel dispenser status checks (lines 151–152). Both captures condition amount control on `pending_request.is_amount_controllable=true` and require a positive integer. Use `decline` for rejection and avoid relying on a higher value to increase approval. Both captures recommend direct webhook approval (line 7). The example version moved from `2026-10-28.endive` to `2026-12-16.endive` (line 14 in each), which does not establish when runtime behavior changed.

Approved in the independent source review.

## S1118 · Automated testing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-automated-testing.md` → `wiki/sources/source-stripe-automated-testing.md` → `raw/stripe-automated-testing-2026-12-29.md`.

**For Automated testing, what is the concrete task and what limits, prerequisites or decision points affect it?**

Developers can test application recovery in CI by mocking Stripe responses. Checkout and Payment Element security measures prevent automated testing of those interfaces, and Stripe APIs are rate limited (December 29, 2026, lines 9 and 87). For client declines, manually confirm a test PaymentIntent with a decline test card and mock the resulting `stripe.confirmPayment` error, whose `code` and `decline_code` vary by card and error type (lines 13–48). For server tests, mock manually generated responses. The off-session 3DS example illustrates testing whether the application asks the customer to return on-session to authenticate when a next action is required (lines 52–83). Use sandbox requests to check Stripe’s own API responses and run periodic checks infrequently to avoid rate limits (line 87).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the decline guidance named `error_code` while its example showed `code` and `decline_code` (lines 31–37). On December 29, 2026, the prose names `code` and `decline_code` to match the unchanged example (lines 31–37). Both captures say the values depend on the card and error type, recommend mocks for application tests in CI and advise infrequent periodic sandbox API checks to avoid rate limits (both dates, lines 31, 48, 52 and 87). The wording change does not establish an API behavior change.

Approved in the independent source review.

## S0564 · List a Customer's PaymentMethods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-saved-payment-methods.md` → `wiki/sources/source-stripe-api-payment-methods-customer-list.md` → `raw/stripe-api-payment-methods-customer-list-2026-12-29.md`.

**What exact operation does List a Customer's PaymentMethods document and what scope or prerequisite matters to a caller?**

Call `GET /v1/customers/{id}/payment_methods` with the required Customer ID to retrieve that Customer’s PaymentMethods. The 2026-12-29 example creates a Customer first and uses `2026-12-16.endive` with `limit=3` (lines 5–22 and 85–88). Specify `type` if you expect only one type, since the unfiltered list covers current and future types. The response contains up to `limit` objects in `data`, with an empty array when no more are available. The limit is 1–100 and defaults to 10 (lines 105–112 and 174–176).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For `GET /v1/customers/{id}/payment_methods`, the 2026-11-07 `type` values omitted `vipps` (lines 111–112 and 168–171). The 2026-12-29 reference lists it (lines 111–112 and 168–172). Use `type=vipps` to request only Vipps methods for that Customer. The curl example moved from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the secret-key argument (lines 19–22 in both captures). Neither capture establishes when Vipps became available or whether a particular Customer has a matching method.

Approved in the independent source review.

## S2785 · Stablecoin payouts for Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-stablecoin-payments.md` → `wiki/sources/source-stripe-connect-stablecoin-payouts.md` → `raw/stripe-connect-stablecoin-payouts-2026-12-29.md`.

**For Stablecoin payouts for Connect, what is the concrete task and what limits, prerequisites or decision points affect it?**

An eligible US Connect platform sends USD that Stripe converts into a connected account’s USDC balance. The account can hold USDC or pay out to a compatible wallet in USDC or a supported bank account in local currency. Before a wallet payout, verify that the wallet address and network match the intended destination. Submit your email for manual preview review. Submission alone does not enable access. Before going live, confirm supported destinations and complete any required onboarding with Stripe (December 29, 2026, lines 9–22, 148–150). Express and Custom accounts under the full service agreement support separate charges and transfers or destination charges without `on_behalf_of`. Direct charges and Instant Payouts are unsupported. For manual payouts, the platform can initiate through the API for Custom accounts and the Express account holder can use the Express Dashboard or an embedded payouts component (lines 24–36). Ask Stripe to enable starred onboarding countries and local currency for bank payouts. The bank column covers Stripe-hosted onboarding, Connect embedded components and the Express Dashboard. If using the API, confirm country coverage and enablement with Stripe even for a “Yes” entry (lines 40–49).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both November 7 and December 29, 2026 describe a US Connect private preview with Stripe handling conversion. November directed platforms to request access through sales, expect an initial reply in around two business days, then apply through the Dashboard and complete due diligence for approval. December directs eligible platforms to submit an email for manual review, confirm supported destinations and complete any required onboarding with Stripe before going live. Submission does not enable access (November lines 9–19, December lines 9–15, 148–150). November required the Transfers API, described Express wallet linking and limited recipients to individuals or sole proprietors in listed locations excluding New York and Hawaii (lines 23–38, 40–106). December documents Express and Custom accounts under the full service agreement, charge restrictions, who initiates manual payouts and separate wallet and local bank coverage (lines 19–36, 40–146). The bank column covers Stripe-hosted onboarding, Connect embedded components and the Express Dashboard. If using the API, confirm country coverage and enablement with Stripe even for a “Yes” entry (December line 49). The revised guide does not establish removal of earlier recipient restrictions or a rollout date.

Approved in the independent source review.

## S0070 · List all app installs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-api-apps-installs-list.md` → `raw/stripe-api-apps-installs-list-2026-12-29.md`.

**What exact operation does List all app installs document and what scope or prerequisite matters to a caller?**

`GET /v1/apps/installs` returns a `data` array of up to `limit` app installs. An app developer using its own key and filtering by its own app sees installs across installing accounts and can narrow them with `account`. Other lists accept only the authenticated account for `account`. With `Stripe-Account` and its app filter, a developer sees that connected account’s installs of the app. An embedding platform acting on a connected account sees only installs it created there. Other callers see their own account’s installs. Live and test keys list their respective modes. The app’s managed-sandbox key with an `app` filter lists its installs across every sandbox, plus its legacy test mode installs when the developer has no legacy test mode (2026-12-29, lines 7–16, 67–71 and 115–117).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For `GET /v1/apps/installs`, the 2026-11-07 reference documented the app’s managed-sandbox key with an `app` filter as listing that app’s installs across every sandbox (line 7). The 2026-12-29 reference adds that callers should also expect that app’s legacy test mode installs when the developer has no legacy test mode (line 7). Account for those installs when interpreting results. The curl example adds a trailing colon to the username argument and moves from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 13–14). Neither capture establishes a rollout date or required version migration. The parameters and return contract are unchanged (both dates, lines 65–117).

Approved in the independent source review.

## S0429 · Retrieve an invoice

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-invoices-retrieve.md` → `raw/stripe-api-invoices-retrieve-2026-12-29.md`.

**What exact operation does Retrieve an invoice document and what scope or prerequisite matters to a caller?**

Call `GET /v1/invoices/{id}` with the required string `id` of an existing invoice. Stripe returns the invoice for a valid ID and raises an error otherwise. Creating a customer and invoice sets up the `2026-12-16.endive` example only (December 29, 2026, lines 5–24 and 123–130).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For `GET /v1/invoices/{id}`, November 7, 2026 described line `amount` as the contribution to the total, `subtotal` before any discounts and `total` after coupons (lines 132–134). Follow the December 29, 2026 definitions when reconciling invoices. Read line `amount` before exclusive taxes and discounts in `discount_amounts`, `subtotal` after line item discounts but before invoice-level discounts and exclusive tax, and `total` after all discounts and taxes (lines 132–134). Both captures retain the required string `id` and valid-ID return or error rule (lines 123–130). The curl example adds a trailing colon to the credential and changes from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 21–23). The captures do not establish a rollout or required version migration.

Approved in the independent source review.

## S0464 · Update a card

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-api-issuing-cards-update.md` → `raw/stripe-api-issuing-cards-update-2026-12-29.md`.

**What exact operation does Update a card document and what scope or prerequisite matters to a caller?**

Call `POST /v1/issuing/cards/{id}` with the required Issuing Card ID and the fields you want to change. A valid ID returns the updated `Card`, and omitted fields stay unchanged. Past-due requirements on the linked Cardholder may prevent activation. Cancellation is permanent, and callers canceling for loss or theft should supply the corresponding `cancellation_reason`. The `2026-12-16.endive` example updates only metadata and shows a non-live card (2026-12-29, lines 7–15, 70–85, 100–112 and 129–143).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, `status` was optional but described as defaulting to `inactive`. On 2026-12-29, that default statement was removed. Both captures say omitted parameters stay unchanged, so set `status` explicitly to `inactive` when you intend to deactivate a card (both dates, lines 7 and 129–139). The curl example added a trailing colon to the secret key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 12–15). The documented inputs and return condition otherwise stayed the same, and the edits do not establish a runtime change or rollout (both dates, lines 100–143).

Approved in the independent source review.

## S0697 · The ReservePlan object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-plan-object.md` → `raw/stripe-api-reserve-plan-object-2026-12-29.md`.

**What exact operation does The ReservePlan object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference describes returned `reserve.plan` attributes. Only an `active` plan can reserve a percentage of eligible Charges. Stripe pauses collection at or above the configured threshold in the plan’s destination balance for that currency and resumes below it. The plan remains `active`, and collection can briefly exceed the threshold during propagation. The threshold uses the currency’s smallest unit and is omitted when unset (lines 34–38, 52–56 and 82–92).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the object listed no `collection_threshold`, described `active` as reserving funds and specified `livemode` false for test mode (lines 31–38, 70–71 and 85–89). On 2026-12-29, Stripe documents a threshold in the plan currency’s smallest unit, omitted when unset. Collection pauses at or above that currency’s destination balance threshold and resumes below it while the plan stays `active`. Allow for brief overcollection during propagation, avoid treating `active` as proof of collection and interpret `livemode` false as non-live, including sandbox objects (lines 37–38, 73–74 and 88–92).

Approved in the independent source review.

## S0037 · How selling through agents works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-sellers-use-cases-retail-how-it-works.md` → `raw/stripe-agentic-commerce-sellers-use-cases-retail-how-it-works-2026-12-29.md`.

**For How selling through agents works, what is the concrete task and what limits, prerequisites or decision points affect it?**

For the default retail flow, the seller uploads a catalog feed, Stripe shares it with connected agents, and the agent completes checkout after the customer confirms. Stripe receives the agent’s Shared Payment Token, processes payment and sends the seller `checkout.session.completed` when the agent completes the order. The seller fulfills it and handles refunds and disputes (2026-12-29, lines 9, 16–26, 35–36). Sellers can choose stages independently, use individual hooks to control checkout, capture later or use their own processor. A seller-run UCP checkout using only the Stripe Payments handler is one example (lines 33–38). Handling every checkout event through seller-hosted hooks is in US private preview (Stripe-managed checkout for agent purchases, 2026-12-29, line 64).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the guide introduced Agentic Commerce Suite and linked to general suite setup (lines 5, 9, 40). On 2026-12-29, it explicitly describes sharing products with connected agents and notifying sellers to fulfill orders, and labels the same setup destination for sellers who want Stripe to manage checkout and payments (lines 5, 9, 40). Both captures show the same purchase flow, four independently usable stages and seller options, including external checkout and payments or a seller-run UCP checkout with only the Stripe Payments handler (2026-11-07 and 2026-12-29, lines 13–38). The separate Stripe-managed checkout for agent purchases guide identifies handling every checkout event through seller-hosted hooks as US private preview (2026-12-29, line 64).

Approved in the independent source review.

## S0690 · The ReserveHold object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-hold-object.md` → `raw/stripe-api-reserve-hold-object-2026-12-29.md`.

**What exact operation does The ReserveHold object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference describes the `reserve.hold` object and its attributes. It specifies no request operation. An active Reserve Plan triggers automatic Hold creation on pay-in for `reason=charge`. For `standalone`, the Hold has no associated Charge. Read `created_by` to identify an application or Stripe as the creator (lines 32–38, 49–56 and 82–89). A false `is_releasable` can occur before release finishes (lines 73–74).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the reference described `livemode=false` for test mode and said an API call created a `standalone` Hold without an associated Charge (lines 76–77 and 88–89). On 2026-12-29, `false` explicitly includes sandbox objects and `standalone` retains only the absence of a Charge (lines 76–77 and 88–89). Treat `false` as non-live and avoid inferring an API call from `standalone`. Use `created_by` for the creating party (2026-12-29, lines 49–56). These wording changes establish no rollout or change to creation behavior.

Approved in the independent source review.

## S0381 · Idempotent requests

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-node-sdk.md` → `wiki/sources/source-stripe-api-idempotent-requests.md` → `raw/stripe-api-idempotent-requests-2026-12-29.md`.

**What exact operation does Idempotent requests document and what scope or prerequisite matters to a caller?**

For API v1, the client supplies a unique `Idempotency-Key` of up to 255 characters when creating or updating an object and reuses it with identical parameters for retries. All v1 `POST` requests accept keys, although the example only creates a Customer. Keys have no effect on v1 `GET` or `DELETE`. Once execution begins, Stripe saves the first status and body, including `500` errors, and replays them while the key is retained. Validation failures or concurrent conflicts that prevent execution leave no saved result and can be retried. Stripe automatically removes keys after they are at least 24 hours old, after which reuse starts a new request. API v2 instead skips successful operations and retries failed work where possible (2026-12-29, lines 7–12 and 14–26).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 reference said the reader could automatically remove API v1 keys after they were at least 24 hours old (line 22). The 2026-12-29 reference explicitly says Stripe automatically removes them once they meet that minimum age (line 22). Reuse after removal still starts a new request, so callers should avoid relying on replay beyond the first 24 hours. Neither capture specifies an exact removal time or establishes a rollout date. Key inputs, parameter matching, execution conditions and retry results are otherwise unchanged (both captures, lines 14–26).

Approved in the independent source review.

## S0424 · Finalize an invoice

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-api-invoices-finalize.md` → `raw/stripe-api-invoices-finalize-2026-12-29.md`.

**What exact operation does Finalize an invoice document and what scope or prerequisite matters to a caller?**

Call `POST /v1/invoices/{id}/finalize` with the required ID of a draft invoice to finalize it manually. Stripe normally returns `open` but marks the invoice `paid` at finalization if nothing is due after applying the customer’s credit balance or the amount due is below the minimum charge amount. Setting optional `auto_advance=false` requires explicit action for further state changes. The non-live example shows zero due and zero paid, so `paid` here does not establish money collection (December 29, 2026, lines 7, 21–23, 35–36, 85, 105–109, 123–133).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, Returns specified only `open` even though the example showed `paid` with zero due and zero paid (lines 35–36, 105–109, 133). On December 29, 2026, Returns clarified that Stripe marks an invoice `paid` at finalization if nothing is due after applying the customer’s credit balance or the amount due is below the minimum charge amount (lines 35–36, 105–109, 133). Handle both statuses without assuming funds were collected. The required `id` and optional `auto_advance` are unchanged. The curl example adds a trailing colon to the credential and moves from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 21–23, 123–129). These edits do not establish a rollout date or a required version upgrade.

Approved in the independent source review.

## S0689 · List ReserveHolds

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-hold-list.md` → `raw/stripe-api-reserve-hold-list-2026-12-29.md`.

**What exact operation does List ReserveHolds document and what scope or prerequisite matters to a caller?**

Use `GET /v1/reserve/holds` to list ReserveHolds on your own account or one of your connected accounts, newest first. The `2026-12-16.endive` request example targets a connected account with `Stripe-Account` and shows non-live results. It does not establish a header requirement for your own account. The response contains up to `limit` holds in `data`, with an empty array when none remain (2026-12-29, lines 7–15, 18–33, 81–82, 96–98).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the description said the holds were previously created and the `2026-10-28.endive` example already used `Stripe-Account` (lines 7–15). On 2026-12-29, the description explicitly includes your own account or one connected account, and the `2026-12-16.endive` example still targets a connected account (lines 7–15). Select the intended account and use the illustrated `Stripe-Account` header when targeting a connected account. Both captures retain newest-first ordering, the same filters, pagination and response semantics (lines 7, 18–98). The clarification establishes no rollout date or required version upgrade.

Approved in the independent source review.

## S0069 · Create an app install

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-api-apps-installs-create.md` → `raw/stripe-api-apps-installs-create-2026-12-29.md`.

**What exact operation does Create an app install document and what scope or prerequisite matters to a caller?**

`POST /v1/apps/installs` requires the `app` ID and returns an app install. An app developer can install or reinstall its app on a connected account through `Stripe-Account`. An embedding platform can do so once the developer approves the platform’s request to embed that app and the platform accepts the Embedding Platform Terms and Conditions in the Dashboard. An account installing its own private app uses its own key and a matching `private_test` or `private_live` channel. It gets the newest completed upload or the existing install if that version is already installed with nothing pending. The guide directs public and testing installs to the Dashboard and restricts the API’s default `public` channel to app developers and embedding platforms. The connected-account example shows `status` as `installing`, which does not establish completion (2026-12-29, lines 7–17, 49–55, 61–77 and 85–87).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, line 7 required the app developer to approve the embedding platform’s request to embed that app before the platform could install or reinstall it on a connected account. On 2026-12-29, line 7 additionally specifies that the platform must accept the Embedding Platform Terms and Conditions in the Dashboard. Confirm both prerequisites before using `Stripe-Account`. The curl example adds a trailing colon to the credential and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 13–15). The sample response, parameters and return description remain unchanged (both dates, lines 20–87). These captures establish no rollout date or required API version upgrade.

Approved in the independent source review.

## S0458 · Retrieve a card

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-api-issuing-cards-retrieve.md` → `raw/stripe-api-issuing-cards-retrieve-2026-12-29.md`.

**What exact operation does Retrieve a card document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference documents `GET /v1/issuing/cards/{id}`. The caller supplies the required string Card ID and receives an Issuing `Card` for a valid identifier. It specifies no result for a deleted Card ID (lines 5–15 and 97–104). The `2026-12-16.endive` example shows an active virtual Card with `livemode=false` (lines 14–22 and 64–82).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, Stripe documented a partial Issuing Card response with `deleted=true` for a deleted Card ID (line 104). On December 29, 2026, it omitted that case while retaining the required string `id` and valid-ID result (both captures, lines 97–104). Verify deleted-card handling before relying on the earlier response shape. The cURL example added a trailing colon to the secret key argument and moved from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 12–14). These edits do not establish a runtime change.

Approved in the independent source review.

## S0694 · Create a ReservePlan

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-plan-create.md` → `raw/stripe-api-reserve-plan-create-2026-12-29.md`.

**What exact operation does Create a ReservePlan document and what scope or prerequisite matters to a caller?**

Call `POST /v1/reserve/plans` for the connected account with an integer `percent` of each Charge and a `type` of `fixed_release` or `rolling_release`. Omit `currency` for all currencies or supply a supported lowercase three-letter ISO code for one. The call returns a ReservePlan object. The `2026-12-16.endive` example uses `Stripe-Account` and shows an active, non-live rolling USD plan reserving 15% for 30 days after each Charge (2026-12-29, lines 7–20, 23–43 and 45–73).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 description said a given account, while the 2026-12-29 description explicitly says a connected account. Target the intended connected account as both requests illustrate with `Stripe-Account` (both captures, lines 7 and 12–15). The example version moved from `2026-10-28.endive` to `2026-12-16.endive`, with no documented change to plan inputs, release behavior or the returned object (both captures, lines 14–20, 23–43 and 45–73). The wording change does not establish a rollout or a new eligibility restriction.

Approved in the independent source review.

## S0688 · Create a ReserveHold

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-hold-create.md` → `raw/stripe-api-reserve-hold-create-2026-12-29.md`.

**What exact operation does Create a ReserveHold document and what scope or prerequisite matters to a caller?**

The caller uses `POST /v1/reserve/holds` to reserve funds on a connected account and receives a `ReserveHold` object. The 2026-12-29 `2026-12-16.endive` example identifies the account with `Stripe-Account` and illustrates `release_schedule[release_after]` (lines 7–18). Supply a positive integer `amount` in the smallest currency unit, a supported lowercase three-letter ISO `currency` code and a `release_schedule` object. Optional `source_type` selects `bank_account`, `card` or `fpx` and defaults to `card` (lines 46–69).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the description did not specify the account, though the `2026-10-28.endive` example already sent `Stripe-Account` (lines 7–18). On 2026-12-29, the description explicitly says to create the `ReserveHold` on a connected account, and the `2026-12-16.endive` curl example adds a trailing colon to the secret key argument (lines 7–18). Target the intended connected account as illustrated. Both captures retain the same response example, input requirements, supported values, defaults and return type (lines 21–69), so the clarification establishes no new rollout or parameter migration.

Approved in the independent source review.

## S0340 · Create an application fee refund

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-refunds.md` → `wiki/sources/source-stripe-api-fee-refunds-create.md` → `raw/stripe-api-fee-refunds-create-2026-12-29.md`.

**What exact operation does Create an application fee refund document and what scope or prerequisite matters to a caller?**

The caller uses `POST /v1/application_fees/{id}/refunds` with the original application fee ID to return funds to the Stripe account from which the fee was collected. For repeated partial refunds, supply a positive integer `amount` in the smallest currency unit up to the remaining unrefunded amount. A fully refunded fee cannot be refunded further. An excessive `amount` or invalid ID raises an error, and success returns an `Application Fee Refund` object (2026-12-29, lines 7–11, 16, 38–42 and 47–49).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, Returns named an already-refunded fee and an invalid ID as errors, while the introduction also covered excessive amounts (lines 9–11, 47–49). On 2026-12-29, Returns names an `amount` above the unrefunded balance and an invalid ID, and the introduction still prohibits further refunds after exhaustion (lines 9–11, 47–49). Continue to cap each application fee refund at the remaining balance. The inputs and success result are unchanged (both dates, lines 38–49). The curl example adds a trailing colon after the secret key and moves from `2026-10-28.endive` to `2026-12-16.endive` (both dates, lines 16–18). These edits establish no new runtime rule or required version migration.

Approved in the independent source review.

## S0699 · Update a ReservePlan

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-plan-update.md` → `raw/stripe-api-reserve-plan-update-2026-12-29.md`.

**What exact operation does Update a ReservePlan document and what scope or prerequisite matters to a caller?**

A caller uses `POST /v1/reserve/plans/{id}` with the required ReservePlan ID to update configuration, percentage or metadata and receive the updated object. Stripe-created plans cannot be updated. The `2026-12-16.endive` example uses a connected-account header and shows a non-live, application-created rolling plan (2026-12-29, lines 5–7, 11–19, 26–42 and 46–65).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

Check who created the ReservePlan before submitting an update. The 2026-11-07 description omitted a creator restriction (line 7), while the 2026-12-29 description explicitly prohibits updating Stripe-created plans (line 7). The inputs and return contract stayed the same (both dates, lines 46–65). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (both dates, line 14), which does not establish when the restriction took effect.

Approved in the independent source review.

## S0701 · Create a ReserveRelease

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-release-create.md` → `raw/stripe-api-reserve-release-create-2026-12-29.md`.

**What exact operation does Create a ReserveRelease document and what scope or prerequisite matters to a caller?**

Callers use `POST /v1/reserve/releases` with the required `reserve_hold` ID to manually release funds and receive a `ReserveRelease` object. Stripe-created Holds are excluded. An optional positive integer `amount` specifies the smallest currency units to release, and omission releases the full releasable amount. The connected-account header appears in the `2026-12-16.endive` example (2026-12-29, lines 7, 11–18, 42–46, 54–56).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 reference described manual release without a creator restriction (line 7). The 2026-12-29 reference explicitly says callers cannot release funds from Stripe-created Holds (line 7), so check who created the Hold before requesting release. The documented parameters and return description are unchanged (both dates, lines 40–56). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (both dates, line 14), which does not establish when the restriction took effect.

Approved in the independent source review.

## S0692 · Update a ReserveHold

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-hold-update.md` → `raw/stripe-api-reserve-hold-update-2026-12-29.md`.

**What exact operation does Update a ReserveHold document and what scope or prerequisite matters to a caller?**

Callers can use `POST /v1/reserve/holds/{id}` with the required ReserveHold ID to update its release schedule or metadata and receive the updated object. They can’t update a Stripe-created ReserveHold (2026-12-29, lines 5–7 and 47–60). The `2026-12-16.endive` example uses a connected-account header and shows a non-live, application-created standalone hold (lines 11–45).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 reference described schedule and metadata updates without specifying a creator restriction (line 7). The 2026-12-29 reference explicitly says callers can’t update Stripe-created ReserveHolds, so exclude those holds from update requests (line 7). The inputs and return description remain unchanged (both dates, lines 47–60). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (both dates, line 14), which does not establish when the restriction took effect.

Approved in the independent source review.

## S0854 · The TerminalHardwareProduct object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-hardware-orders.md` → `wiki/sources/source-stripe-api-terminal-hardware-products-object.md` → `raw/stripe-api-terminal-hardware-products-object-2026-12-29.md`.

**What exact operation does The TerminalHardwareProduct object document and what scope or prerequisite matters to a caller?**

The 2026-12-29 reference defines the `terminal.hardware_product` object. It documents no request operation. A caller checking a product for a new order should read `status`. An `available` product is available for new orders, while an `unavailable` product can no longer be used for order creation (lines 19–34). Product `unavailable_after` is the latest SKU Unix timestamp if every SKU has a cutoff, otherwise null (lines 94–95). The WisePOS E example shows only one product with a null cutoff (lines 9–17).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On 2026-11-07, the product `type` attribute was a documented string (lines 36–37). On 2026-12-29, the reference lists 19 enum values for `type` (lines 36–92). Check product-type mappings against that list. The captures establish no new request validation or hardware rollout. New-order status and SKU-derived cutoff rules stayed the same (2026-11-07 lines 27–34 and 39–40, 2026-12-29 lines 27–34 and 94–95).

Approved in the independent source review.

## S0695 · Disable a ReservePlan

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-api-reserve-plan-disable.md` → `raw/stripe-api-reserve-plan-disable-2026-12-29.md`.

**What exact operation does Disable a ReservePlan document and what scope or prerequisite matters to a caller?**

A caller supplies the required string `id` to `POST /v1/reserve/plans/{id}/disable` to permanently transition a `ReservePlan` to `disabled`. Stripe-created plans are excluded. The operation returns the updated plan and all associated holds release asynchronously. The non-live `2026-12-16.endive` connected-account example shows an application-created plan still `disabling` with `disabled_at` null, so the response does not establish completion (2026-12-29 lines 7–13, 15–44, 46–53).

PASS · Q1 covers disabling a ReservePlan through POST /v1/reserve/plans/{id}/disable. The caller must supply the required string id and cannot disable a Stripe-created plan. Disablement is irreversible, all associated ReserveHolds release asynchronously, and the operation returns the updated plan. The non-live connected-account example shows disabling with disabled_at null, which does not establish completion. Supported by 2026-12-29 lines 7–13, 15–44 and 46–53.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The 2026-11-07 reference stated no creator restriction (lines 5–13). The 2026-12-29 reference explicitly says callers cannot disable Stripe-created plans (lines 5–15). Check the creator before requesting irreversible disablement. Both captures require the same string `id` and return the updated plan (2026-11-07 lines 44–51, 2026-12-29 lines 46–53). The example version changed from `2026-10-28.endive` to `2026-12-16.endive` (2026-11-07 line 18, 2026-12-29 line 20), which does not establish when the restriction took effect.

PASS · Q2 correctly identifies the newly documented exclusion of Stripe-created ReservePlans. The 2026-11-07 capture states no creator restriction at lines 5–13, while the 2026-12-29 capture explicitly excludes those plans at lines 5–15. Callers should check the creator before requesting irreversible disablement. The required string id and updated plan return remain unchanged at 2026-11-07 lines 44–51 and 2026-12-29 lines 46–53. The example version changed from 2026-10-28.endive to 2026-12-16.endive at the respective lines 18 and 20. Neither capture establishes when the restriction took effect.
