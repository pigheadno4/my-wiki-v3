# Stripe S64 answer checks

Two questions per capture. Each answer was checked in full source review or raw coverage review. The fixed sample and any targeted repair after four attempts received an additional independent answer and navigation audit.

## S3798 · Accept a payment with the Express Checkout Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-payments-checkout-express-checkout-element.md` → `raw/stripe-payments-checkout-express-checkout-element-2026-12-29.md`

**For “Accept a payment with the Express Checkout Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows web developers how to accept one-click payments through Checkout Sessions. Serve checkout over HTTPS in development and production, register the domain in sandbox and live mode, and configure a browser payment method. Apple Pay and PayPal need additional setup. The server creates a Session with `ui_mode` set to `elements` and returns its client secret to the client. Dashboard settings govern payment methods by default, with optional Session allowlists or exclusions. Button display depends on country, device and browser. When the customer finalizes payment, pass the Element’s `confirm` event as `expressCheckoutConfirmEvent` to the Checkout confirmation action after `loadActions()` succeeds in JavaScript or `useCheckoutElements()` returns a success state in React. This initiates confirmation without establishing final payment success (lines 7–16, 33–37, 59–89, 119–145, 192–278).

Approved in the independent source review.

**What is a consequential limit or exception in “Accept a payment with the Express Checkout Element” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 Checkout Sessions guide distinguishes the Stripe account’s country from the user’s IP address. Stripe accounts based in India do not support Google Pay. For accounts based outside India, users with Indian IP addresses can test Google Pay in a sandbox but cannot use it live. Apple Pay never displays for Indian IP addresses in either mode. For eligible wallet tests, use a registered domain, a supported browser, an active wallet card and Stripe test API keys. Stripe returns a test token without charging the live card. Google Pay also offers its own test card suite (lines 380–382, 399–415).

Approved in the independent source review.

## S3805 · Let customers pay in their local currency

`wiki/stripe-index.md` → `raw/stripe-payments-checkout-localize-prices-2026-12-29.md`

**For “Let customers pay in their local currency”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Checkout overview says businesses can present prices and charge customers in more than 100 currencies (line 7). It describes Adaptive Pricing for customers paying in their local currency (line 9), the FX Quotes API for choosing currencies, locking exchange rates and deciding whether to pass fees to customers (line 11), and manual prices for static pricing with greater exchange risk (line 13). The overview gives no account-specific eligibility conditions or currency count for each option.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Let customers pay in their local currency”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, line 9 described Adaptive Pricing for “customers of your connected accounts.” On December 29, 2026, line 9 says “your customers.” The link destination stayed the same. The revised description addresses readers more generally without establishing expanded eligibility or removal of connected-account support. Both captures retain the more-than-100-currencies statement and the same FX Quotes API and manual pricing choices (lines 7, 11 and 13).

Approved in the independent raw coverage review.

## S3823 · Add discounts, upsells, and optional items

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-discounts.md` → `raw/stripe-payments-checkout-promotions-2026-12-29.md`

**For “Add discounts, upsells, and optional items”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe Checkout directory describes how merchants with private-preview access can compare two prices for one product to see which earns more revenue in Checkout. Interested merchants can enter their email to request early access through the waitlist. The example registration request does not establish approval or start an experiment (lines 19–33). The directory also points merchants to coupons and promotion codes for subtotal discounts, subscription free trials, customer plan upgrades at checkout, optional complementary purchases and no-cost orders. It describes 100% discounts in payment mode (lines 9–17).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Add discounts, upsells, and optional items”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Checkout promotions directory ended after five links covering discounts, subscription trials and upsells, optional items and no-cost orders, including 100% discounts in payment mode (lines 5–17). On December 29, 2026, all five entries remained unchanged (lines 5–17). Stripe added a private-preview experiment comparing revenue from two prices for one product and an email waitlist with an example registration request (lines 19–33). Merchants now have a documented way to request early access. The edit does not establish when the preview launched, whether a particular merchant qualifies or whether a request grants access.

Approved in the independent source review.

## S3826 · Save and retrieve customer payment methods

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-checkout-save-customer-payment-methods.md` → `raw/stripe-payments-checkout-save-customer-payment-methods-2026-12-29.md`

**For “Save and retrieve customer payment methods”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide covers businesses using the Payment Element with the Checkout Sessions API. They can prompt customers to save payment methods for future purchases and control redisplay and removal. If the business collects consent through its own UI, it passes `savePaymentMethod` to `confirm` to indicate that the customer consented. By default, only methods with `allow_redisplay` set to `always` appear. To show an existing `unspecified` method, the business can update it to `always` if it obtained proper consent when saving it, or configure `saved_payment_method_options.allow_redisplay_filters` at Checkout Session creation. These filters replace the default, so include `always` to keep those methods visible. (L7–17, L34, L36–47)

Approved in the independent source review.

**What is a consequential limit or exception in “Save and retrieve customer payment methods” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 Checkout Sessions guide warns that when a customer removes a reusable payment method from the Payment Element’s **Saved** section, it also disappears from an ongoing subscription using that method. The business can control removal through `saved_payment_method_options.payment_method_remove` when creating the Checkout Session. To avoid removing a method from an active subscription, Stripe recommends managing payment methods on an account settings page or similar page that shows existing subscriptions. (L7–9, L32–34)

Approved in the independent source review.

## S3845 · The FX Quotes API

`wiki/stripe-index.md` → `wiki/concepts/stripe-fx-quotes-api.md` → `wiki/sources/source-stripe-fx-quotes-api.md` → `raw/stripe-payments-currencies-localize-prices-fx-quotes-api-2026-12-29.md`

**For “The FX Quotes API”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells merchants how to localize prices and create a `PaymentIntent` using a valid FX quote. Use the current public preview API version for both requests, the same Stripe account and mode, and a restricted key with Payment Intents write access. If a restricted key cannot be used, use an unrestricted secret key. The examples use `2026-12-16.preview`. SDK users should install the public preview release shown for their language. Ruby reads `STRIPE_SECRET_KEY` on the server (L22–47, L106–129). Divide the home price by `exchange_rate` to pass the FX fee to the customer or `base_rate` to absorb it. Set `fx_quote` to the returned quote ID and express `amount` in charge currency minor units, such as `12500` for 125 USD (L51–53, L88, L119–136). Check supported currencies, regional usage and terms. All 18 listed regions support five-minute and one-hour payment locks. Only CA, EU, GI, NO, CH, GB and US also list day-long payment locks. BR, IN, JP, MY and TH lack transfer support. Other listed regions permit five-minute and one-hour transfer locks. `none` follows supported usage types. Ordinary lock premiums vary by pair and duration. Instant currency conversion allows only five minutes at the standard conversion fee without an extra lock fee (L146–188). Use the quote before `lock_expires_at`. Exceeding the 3.5% payment or 1% transfer rate threshold invalidates it early. Either cause triggers `fx_quote.expired`. Attaching an expired quote returns HTTP 400. Stripe recommends refreshing the quote and prices. The mid-market fallback applies to some non-card payments taking over 24 hours if expiry or significant market changes prevent quote use. Refunds and disputes use the current rate (L94–102, L134–144). The preview table and request examples do not establish account approval or payment completion.

Approved in the independent source review.

**What changed from November 7 to December 29 in “The FX Quotes API”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026 the currencies guide directed SDK users to preview configuration and direct callers to a preview API version. It showed Ruby `20.1.0-beta.1`, used `2026-09-30.preview` and illustrated `fx_quote` with a sample ID (L24–49, L109–132). On December 29, 2026 it explicitly tells merchants to use the current public preview version for both the quote and `PaymentIntent`, set `fx_quote` to the returned ID and keep both requests on the same Stripe account and mode. It specifies a restricted key with Payment Intents write access, allowing an unrestricted secret key if a restricted key cannot be used. It directs SDK users to the public preview release for their language and Ruby users to server-side `STRIPE_SECRET_KEY`. Examples now use `2026-12-16.preview` (L24–46, L106–129). Both captures already requested `hour` and sent `amount=12500` for 125 USD. December clarifies that the charge currency determines the minor unit (November L109–139, December L106–136). December separately documents a five-minute limit for instant currency conversion at the standard conversion fee without an additional lock fee. The ordinary premium table and regional payment and transfer matrix remain unchanged (November L149–185, December L146–184). The 3.5% payment and 1% transfer invalidation thresholds, HTTP 400 on expired attachment, limited mid-market fallback for some non-card payments exceeding 24 hours and current-rate refund and dispute conversion also remain unchanged (November L97–105, L137–147, December L94–102, L134–144). The edits clarify integration requirements and examples without establishing a new rollout, account eligibility or retirement of previous preview versions.

Approved in the independent source review.

## S3877 · Contact Details Element

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-elements-link.md` → `raw/stripe-payments-elements-contact-details-element-2026-12-29.md`

**For “Contact Details Element”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Web Elements guide tells developers to register their domain before using the Contact Details Element, formerly the Link Authentication Element. Businesses that don’t accept Link can use the single field to collect email without authentication. Stripe recommends it for adding Link to a Payment Element integration when the business accepts Link (L7–11, L28–34). Place Contact Details before the Address and Payment Elements. Customers with a Link account see an authentication prompt. Once they authenticate, the Payment and Address Elements prefill their saved payment method and shipping address. New customers can sign up and save information through the Payment Element (L87–92, L159–164). Developers can read `event.value.email` on `change` after an edit or autofill. With Link, supplying `defaultValues.email` starts authentication on arrival without establishing that it succeeded (L94–114).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Contact Details Element”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide described a combined email and Link authentication field and said Contact Details interacted only with the Payment Element, even though the example also displayed the Address Element (L7–11, L152–157). On December 29, 2026, it explicitly allows email collection without authentication when the business doesn’t accept Link. For businesses accepting Link with the Payment Element, Stripe recommends Contact Details and directs developers to place it before both the Address and Payment Elements. Returning Link customers must authenticate before those Elements prefill saved shipping and payment details. New customers can sign up through the Payment Element (L7–11, L87–92, L159–164). Both captures direct developers to register their domain first (L28–30 in each). December describes `change` instead of naming React’s `onChange`, retaining the same edit and autofill triggers and JavaScript listener (November L87–95, December L94–102). The revised guidance does not establish when behavior became available or that React support changed.

Approved in the independent source review.

## S3894 · Accept a gift card payment

`wiki/stripe-index.md` → `raw/stripe-payments-gift-cards-accept-a-payment-2026-12-29.md`

**For “Accept a gift card payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide introduces gift card acceptance through the Payment Intents API. Businesses must already have a relationship with a supported third-party gift card provider to use the integration. To discuss private-preview eligibility, contact your Account Executive or email terminal-gift-cards@stripe.com. Include your in-person or online use case, Terminal device and integration type, provider, acceptance countries and estimated annual gift card transaction volume (L5–15). The capture gives no payment execution steps or assurance of access.

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Accept a gift card payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the notice invited readers to request private-preview access through their Account Executive or the listed email address (L9). On December 29, 2026, it explicitly required an existing relationship with a supported third-party gift card provider to use the integration and directed readers to discuss eligibility through the same channels (L9). The Payment Intents API introduction and requested information stayed the same (both captures, L7 and L11–15). The edit makes the prerequisite explicit on this page. It does not establish that Stripe introduced the requirement in December or changed payment processing.

Approved in the independent raw coverage review.

## S3999 · Collect taxes (Android)

`wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-collect-taxes-variant-446e168219.md` → `raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-446e168219-2026-12-29.md`

**For “Collect taxes (Android)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows Android developers with Mobile Checkout Elements private-preview access how to collect tax automatically through Checkout Sessions. Stripe Tax collects only where the business has an active registration. The server sets `automatic_tax[enabled]=true` at Session creation and supplies product tax codes and price tax behavior or uses Dashboard defaults. The app collects the customer’s shipping or billing location and renders totals from the latest Session whenever it changes. The one-time purchase example uses API `2026-12-16.preview` without specifying a minimum version (lines 9–13, 26–48, 51–65, 75–109).

Approved in the independent source review.

**What is a consequential limit or exception in “Collect taxes (Android)” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 Android Mobile Checkout Elements private-preview guide limits Stripe Tax collection to jurisdictions with an active registration. Add a registration once per country or state where you must collect tax, through the API or Dashboard. For shipping-based tax, set `shipping_address_collection.allowed_countries`. If you use the Shipping Address Element, configure it before use. If your app uses a custom address form, call `CheckoutElementsController.updateShippingAddress()` when the customer saves, use `Session.shippingAddress` for the UI and show the customer any update error. For billing-based tax, `billing_address_collection=auto` collects only the minimum details through the Payment Element. Set `billing_address_collection=required` if you need the full billing address (lines 13, 26–39, 75–105).

Approved in the independent source review.

## S4000 · Collect taxes (iOS)

`wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-collect-taxes-variant-32408288dc.md` → `raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-32408288dc-2026-12-29.md`

**For “Collect taxes (iOS)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows iOS developers with Mobile Checkout Elements private-preview access how to use Stripe Tax for purchases. Developers can request access by submitting their email address. The merchant needs an active registration in each jurisdiction where Stripe Tax should collect tax. The server sets `automatic_tax[enabled]=true` when creating the Checkout Session and supplies product tax codes and price tax behaviors or uses Dashboard presets and defaults. The integration collects the customer’s shipping or billing location, and the app renders totals from the latest Session whenever it changes. The one-time payment example uses API `2026-12-16.preview` without specifying a minimum version (lines 7–23, 26–48, 50–65, 75–91).

Approved in the independent source review.

**What is a consequential limit or exception in “Collect taxes (iOS)” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 iOS Mobile Checkout Elements private-preview guide limits Stripe Tax collection to jurisdictions where the merchant has an active registration. Add each required registration once through the API or Dashboard (lines 13, 23–45). For shipping-based tax, set `shipping_address_collection.allowed_countries` on the Checkout Session for both collection methods. Configure the Shipping Address Element before using it. If using a custom UI instead, call `CheckoutElementsController.updateShippingAddress()` and always use `Session.shippingAddress` as the UI’s source of truth. If the update fails, show the customer the error (lines 75–83). For billing-based tax, `billing_address_collection=auto` lets the Payment Element collect the minimum required details. Set `billing_address_collection=required` if the full billing address is needed (lines 85–87).

Approved in the independent source review.

## S4001 · Collect taxes (React Native)

`wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-collect-taxes-variant-59bf2e349f.md` → `raw/stripe-payments-mobile-checkout-sessions-collect-taxes-variant-59bf2e349f-2026-12-29.md`

**For “Collect taxes (React Native)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows React Native developers with Mobile Checkout Elements private-preview access how to enable automatic Stripe Tax calculation. Request access by submitting an email address. Add an active registration for each jurisdiction where you must collect tax. On the server, create the Checkout Session with `automatic_tax[enabled]=true`, provide product tax codes and price tax behavior or use Dashboard defaults, and collect the customer’s location. The one-time purchase example uses `2026-12-16.preview` and `ui_mode=mobile_elements`. In the app, render totals from the latest Session whenever it changes. Check the calculated tax in `total_details.amount_tax` or the Dashboard (lines 7–13, 23–48, 50–73, 75–91 and 111–116).

Approved in the independent source review.

**What is a consequential limit or exception in “Collect taxes (React Native)” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 React Native private-preview guide limits Stripe Tax collection to jurisdictions where you have an active registration. Add each required registration once through the Dashboard or API and enable `automatic_tax[enabled]=true` when creating the Checkout Session. The example uses `2026-12-16.preview` (lines 13–23, 26–45 and 50–65). For shipping-based tax, set `shipping_address_collection.allowed_countries`. The guide describes a preconfigured Shipping Address Element, but the same-date React Native appearance and build guides disagree about its support. The documented custom UI alternative calls `checkout.updateShippingAddress({ name, address })`, reads `checkout.session?.shippingAddress` for display and shows the customer any update error. For billing-based tax, `billing_address_collection=auto` collects only the minimum tax details through the Payment Element. Set `billing_address_collection=required` for a full billing address (lines 75–87).

Approved in the independent source review.

## S4008 · Accept a payment with the Express Checkout Element (Android)

`wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-446e168219.md` → `raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-446e168219-2026-12-29.md`

**For “Accept a payment with the Express Checkout Element (Android)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows Android developers with a Stripe account and Mobile Checkout Elements private-preview access how to accept one-time payments through eligible Google Pay and Link buttons. Payment Intents users must migrate to Checkout Sessions first. Explicitly select `2026-03-25.preview` or a later preview API version on the server, create a `mobile_elements` Session with at least one `one_time_price` item and ensure it has a valid customer email before confirmation (lines 17–21, 36, 138–142, 197). The Android app must initialize its publishable key before controller configuration, configure the Express Checkout Element and render it only after configuration succeeds. Google Pay requires manifest setup (lines 60–72, 97–114, 199–207, 288–292). When the customer completes the wallet flow, the Element confirms the Session without an app call to `presenter.confirm()`. Use verified server webhooks and fulfill only after payment succeeds (lines 11, 332, 354–356, 383).

Approved in the independent source review.

**What is a consequential limit or exception in “Accept a payment with the Express Checkout Element (Android)” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 Android guide warns that even a configured Express Checkout Element can render no buttons. For one-time Checkout Sessions in the Mobile Checkout Elements private preview on API `2026-03-25.preview` or a later preview version, eligibility depends on payment method settings, Element configuration and the customer’s device and wallet. Developers must enable the Google Pay API in `AndroidManifest.xml` before offering Google Pay. Google Pay and Link display by default when eligible (lines 97–134, 138–142, 197–201). Link is unavailable if the Session requires a shipping address or calculates automatic tax from the billing address. A required billing address also rules out the web-based Link fallback (line 132). After the initial Session load, check `availableExpressCheckoutPaymentMethods`. If the set is empty, provide another way to pay or explain why express payment is unavailable. Test this case on a device without an eligible wallet (lines 334, 383–385, 404–408).

Approved in the independent source review.

## S4009 · Accept a payment with the Express Checkout Element (iOS)

`wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-32408288dc.md` → `raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-32408288dc-2026-12-29.md`

**For “Accept a payment with the Express Checkout Element (iOS)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows iOS developers with a Stripe account and Mobile Checkout Elements private-preview access how to accept one-time express payments. The SDK supports apps targeting iOS 13 or later. Payment Intents users must migrate to Checkout Sessions first (lines 17–21, 36–50). Explicitly set the server API version to `2026-03-25.preview` or a later preview, create a `mobile_elements` Session with at least one item of the only supported type, `one_time_price`, and ensure it has a valid customer email before confirmation. The app loads the Session with the returned client secret (lines 183–189, 240–244). Button eligibility depends on settings, configuration, device and wallet setup. When the customer completes the wallet flow, the Element confirms the Session and calls the app’s completion handler without requiring `checkout.confirm()`. The server should verify webhook signatures and fulfill only after payment succeeds (lines 11–13, 100–118, 332–351, 378).

Approved in the independent source review.

**What is a consequential limit or exception in “Accept a payment with the Express Checkout Element (iOS)” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 iOS guide for one-time Mobile Checkout Elements payments in private preview on API `2026-03-25.preview` or later preview versions documents limits on wallet availability (lines 185–189, 244). Link appears by default when eligible, but a required shipping address or automatic tax calculated from the billing address excludes it. A required billing address also rules out the web-based Link fallback (lines 114–118). Developers must complete Apple Pay setup and configure a shared merchant identifier to enable Apple Pay for eligible devices and wallets. Omitting that identifier disables Apple Pay across Checkout Elements, so developers cannot hide it only in Express Checkout while retaining it in the Payment Element (lines 106–110, 252–254, 394). After the initial Session load, check `checkout.session.availableExpressCheckoutPaymentMethods`. If the set is empty, the Element displays no buttons. Offer another checkout path or explain why express payment is unavailable (lines 330, 396–400).

Approved in the independent source review.

## S4010 · Accept a payment with the Express Checkout Element (React Native)

`wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-59bf2e349f.md` → `raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-59bf2e349f-2026-12-29.md`

**For “Accept a payment with the Express Checkout Element (React Native)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows React Native developers with a Stripe account and Mobile Checkout Elements private-preview access how to accept one-time payments through eligible Apple Pay, Google Pay and Link buttons. Payment Intents users must migrate to Checkout Sessions first. The server must explicitly use `2026-03-25.preview` or a later preview version, create a `mobile_elements` Session with at least one `one_time_price` item and ensure the Session has a valid customer email before confirmation (lines 9–21, 36–40, 223–227, 282). The app uses the returned client secret, configures `expressCheckoutElement.onResult` through `useCheckoutElements` and renders the Element when available. Button display depends on payment settings, configuration, device and wallet eligibility. Apple Pay requires iOS setup and `merchantIdentifier`, and Google Pay requires the Android manifest entry (lines 114–153, 278–290, 354–379). When the customer completes the wallet payment, the Element confirms the Session. The app must leave `checkout.confirm()` to the separate Payment Element flow if present. The server should verify webhook signatures and fulfill only after payment succeeds (lines 410–436, 469).

Approved in the independent source review.

**What is a consequential limit or exception in “Accept a payment with the Express Checkout Element (React Native)” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 React Native guide limits Link in one-time Mobile Checkout Elements private-preview Sessions on `2026-03-25.preview` or later preview versions. Although Link displays by default when eligible, the Express Checkout Element cannot offer it if the Session requires a shipping address or calculates automatic tax from the billing address. A required billing address also prevents the web-based Link fallback (lines 151–157, 223–227, 282). Developers cannot force an ineligible method to appear. Wait for the initial Session load and check `checkout.session.availableExpressCheckoutPaymentMethods`. If all availability flags are false, offer another payment path or explain why express payments are unavailable. The hook can also return a null Element during loading or when configuration is missing (lines 286, 379, 486–492).

Approved in the independent source review.

## S4036 · Save payment details during an in-app payment (Android)

`wiki/stripe-index.md` → `wiki/concepts/stripe-inapp-payments.md` → `wiki/sources/source-stripe-payments-mobile-save-during-payment-variant-48618a550f.md` → `raw/stripe-payments-mobile-save-during-payment-variant-48618a550f-2026-12-29.md`

**For “Save payment details during an in-app payment (Android)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows Android merchants how to take an in-app payment and save a method for future purchases, recurring charges or a later balance. Card-present transactions follow a separate process. The merchant must comply with applicable rules, state the intended use in the terms, obtain explicit consent, retain the written agreement and use the method only as agreed (lines 13–37). For this saving flow, Payment Sheet supports only `Customer` objects. The server creates a `CustomerSession` and a `PaymentIntent` for the same `Customer`, specifying amount, currency and `setup_future_usage`. The guide limits that mobile Payment Element setting to cards and US bank accounts, subject to currency and business-country support (lines 9–11, 96–115 and 182). The Android SDK 24.2.0 examples include Financial Connections for US bank accounts. The app receives both client secrets, the Customer ID and publishable key and uses CustomerSession credentials with `PaymentSheet` or `FlowController` (lines 74–81, 104–109, 233–243, 373–383 and 692–711). With delayed methods enabled, client completion can leave payment pending. Use server events and normally fulfill on `payment_intent.succeeded`. The table allows consideration of early digital fulfillment during `payment_intent.processing`, which can still end in `payment_intent.payment_failed` (lines 433–447). For a later off-session charge, the server can use `customer` or `customer_account` with the saved method on a new `PaymentIntent`, setting `off_session=true` and `confirm=true`. Authentication can still prevent success. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for others, requiring preview access and a preview version for participants (lines 449–514).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Save payment details during an in-app payment (Android)”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the Android URL described saving payment details during a mobile purchase and linked to three Payment Sheet platform variants. It supplied no Android implementation (lines 5–15). On December 29, 2026, the same purpose remained, and the capture supplied Android SDK 24.2.0 examples and an actionable server and client flow (lines 5–24 and 74–81). Merchants must obtain and record purpose-specific consent, comply with applicable rules and limit reuse to the agreed purpose. Card-present saving remains outside this guide’s flow (December lines 22–37). The server uses the same `Customer` for the `CustomerSession` and `PaymentIntent`. Payment Sheet excludes customer-configured Accounts, and the guide limits mobile `setup_future_usage` to cards and US bank accounts supported for the currency and business country. Both ordinary Android checkout and optional `FlowController` show CustomerSession credentials (December lines 9–11, 96–111, 182, 233–243, 373–383 and 692–711). The later server charge separately permits `customer_account` or `customer`. Accounts v2 is described as generally available for Connect and Global Payouts and in public preview for others, with preview access and version requirements. An off-session attempt can fail if authentication cannot be exempted (December lines 449–514). For delayed methods, server events establish success or failure after sheet completion. The table suggests possible early digital fulfillment while processing remains pending (December lines 433–447). November’s index cannot establish an earlier implementation contract, so the added detail proves neither a service launch nor a new SDK minimum or change in account eligibility.

Approved in the independent source review.

## S4037 · Save payment details during an in-app payment (iOS)

`wiki/stripe-index.md` → `wiki/concepts/stripe-inapp-payments.md` → `wiki/sources/source-stripe-payments-mobile-save-during-payment-variant-fd597f397d.md` → `raw/stripe-payments-mobile-save-during-payment-variant-fd597f397d-2026-12-29.md`

**For “Save payment details during an in-app payment (iOS)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows merchants how to take an in-app payment and save a card or US bank account for an agreed future use. It describes the Stripe iOS SDK for apps supporting iOS 13 or later, a Stripe account, server endpoints and methods compatible with the currency and business country. Card-present saving follows a different process (lines 13–24, 39–61, 93–95, 118 and 189). Before saving or charging, the merchant must explain the intended use, obtain explicit consent, retain the written agreement and restrict reuse to that purpose. The merchant remains responsible for compliance (lines 26–37). The server uses the same `Customer` for a `CustomerSession` and a `PaymentIntent` with amount, currency and `setup_future_usage`. Initial Payment Sheet setup excludes customer-configured Accounts. The app uses both client secrets, the Customer ID and publishable key to configure the sheet (lines 9–11, 103–118 and 199–244). For delayed methods, sheet completion can leave payment pending. Normally fulfill on the server’s `payment_intent.succeeded` event. The guide allows considering early digital delivery during `payment_intent.processing` and recommends another payment opportunity if processing fails (lines 430–432 and 502–514). A later server-side charge uses a new `PaymentIntent` with the saved method, customer identity, amount, currency, `off_session=true` and `confirm=true`. Authentication can still cause failure if exemption conditions are unmet. This later operation separately shows Customers v1 and Accounts v2. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for others with a preview version required (lines 516–580).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Save payment details during an in-app payment (iOS)”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, this iOS URL stated the purpose of saving details during an in-app payment and directed readers to iOS, Android and React Native Payment Sheet variants. It contained no implementation steps (lines 5–15). On December 29, 2026, the same purpose remained, and the URL supplied an iOS guide for merchants with a Stripe account, server endpoints and an app supporting iOS 13 or later (lines 5–24 and 39–61). Readers can now see that the merchant must obtain and document purpose-specific consent, the server must use the same `Customer` for the `CustomerSession` and initial `PaymentIntent`, and `setup_future_usage` is limited to cards and US bank accounts compatible with the currency and business country (lines 9–11, 26–37, 103–118 and 189). For delayed payment methods, `PaymentSheet` can complete before the payment succeeds or fails. Merchants normally wait for `payment_intent.succeeded` to fulfill orders, although the event table allows considering early fulfillment of digital goods during `payment_intent.processing` (lines 430–432 and 502–514). The later off-session charge examples include customer-configured Accounts only in that separate server operation. Accounts v2 is described as generally available for Connect and Global Payouts and in public preview for others requiring a preview version. Immediate confirmation can still encounter authentication errors if exemption conditions are unmet (lines 516–580). November’s selector provides no earlier implementation contract against which to establish a rollout, changed eligibility or removal of support.

Approved in the independent source review.

## S4038 · Save payment details during an in-app payment (React Native)

`wiki/stripe-index.md` → `wiki/concepts/stripe-inapp-payments.md` → `wiki/sources/source-stripe-payments-mobile-save-during-payment-variant-dac5c9962b.md` → `raw/stripe-payments-mobile-save-during-payment-variant-dac5c9962b-2026-12-29.md`

**For “Save payment details during an in-app payment (React Native)”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows merchants with a Stripe account, server endpoints and the React Native SDK how to charge for an in-app purchase and save a customer’s card or US bank account for future use. Card-present saving follows a separate process. The method must support the payment currency and business country. Before saving or charging, the merchant must explain the intended use, obtain explicit consent, retain the written agreement and restrict reuse to that purpose (lines 16–45, 59–84, 141 and 212). The server creates a `CustomerSession` and a `PaymentIntent` with the same `Customer`, amount and currency on the Intent, and `setup_future_usage` for reuse. Payment Sheet excludes customer-configured Accounts. The app initializes the sheet with the customer ID and both client secrets (lines 9–11, 126–139 and 237–260). For delayed methods, sheet completion can leave payment pending. Normally fulfill on the server’s `payment_intent.succeeded` event. The guide allows for possible early digital delivery during `processing`, which can still end in failure (lines 320–322 and 396–408). For a later charge without the customer present, the server creates a new Intent with the saved method, identity, amount, currency, `off_session` and `confirm` both true. Authentication can still prevent payment. Only this later server section also shows customer-configured Accounts, with Accounts v2 described as generally available for Connect and Global Payouts and in public preview for other users requiring a preview version (lines 410–475).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Save payment details during an in-app payment (React Native)”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, this URL stated the goal of saving payment details during an in-app payment and supplied only an index of iOS, Android and React Native Payment Sheet links (lines 5–15). On December 29, 2026, the same goal is followed by a React Native implementation. Merchants can now trace how to obtain purpose-specific consent, retain the written agreement and configure `setup_future_usage` for cards or US bank accounts supported in the business country and payment currency. The server uses the same `Customer` for the `CustomerSession` and `PaymentIntent`, and both client flows use `customerSessionClientSecret` (lines 5–37, 126–141, 212, 237–260 and 738–763). Payment Sheet excludes customer-configured Accounts. The later server charge examples separately include Accounts v2, described as generally available for Connect and Global Payouts and in public preview for others requiring a preview version. Off-session confirmation can fail if authentication exemptions are unavailable (lines 9–11 and 410–475). Delayed payments normally require a success webhook before fulfillment, although the event table suggests possible early digital delivery while payment is still pending (lines 322 and 396–408). The earlier index gives no basis for dating a rollout or inferring a change in SDK requirements or account eligibility.

Approved in the independent source review.

## S4066 · How Off-Session Payments work

`wiki/stripe-index.md` → `wiki/concepts/stripe-off-session-payments.md` → `wiki/sources/source-stripe-off-session-payments-api.md` → `raw/stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-12-29.md`

**For “How Off-Session Payments work”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide documents how a server can create an off-session payment using Stripe JSON API v2 `2026-12-16.preview` or later. Obtain the customer’s consent and attach the saved payment method to the customer in the request. For Accounts v2, use `customer_account` with that account’s attached method. The guide lists saved cards including Apple Pay and Google Pay cards, plus ACH, SEPA, Bacs, Australia BECS and New Zealand BECS direct debits. Connect supports direct charges only. The capture does not establish account eligibility or live availability. (L11–18, L168)

Supply `raw_amount` or eligible one-time Price `items`. Itemized payments exclude custom unit amounts, recurring Prices, application fees, destination transfers and `on_behalf_of`. Use `Stripe-Context` for direct itemized payments on a connected account and complete the tax setup before enabling automatic tax. For cards, classify regular or irregular use with `payment_method_options.card.stored_credential_usage`. Omit it for non-cards. It does not schedule payments. Optional `target_date` must be 3–15 calendar days ahead inclusive. It schedules initial card authorization, while debit processing can begin earlier and funds availability remains uncertain. (L63–91, L124–170)

Configure a separate HTTPS v2 destination and verify signatures with its own secret. Creation does not establish success. Wait for `v2.payments.off_session_payment.succeeded` before fulfillment. Bank-debit submission can mean `processing`, with success only after guarantee and possible later returns or disputes. Smart Retries requires `retries.enabled=true` at creation. Monitor eligible retries through events. Pausing `pending_retry` does not stop the retry window. Terminal failure ends authorization attempts but still permits retrieval and description or metadata updates. Use Payment Intents or Checkout Sessions for on-session recovery. (L20–61, L174–180, L241, L285–291, L330–359, L443–449)

Cancel only in `pending_initial_attempt`, `pending_retry` or `paused`. Authorization can win the race, and successful payments require separate refunds. Use a distinct idempotency key per operation, reuse it for the same request and check payment status before repeating a pause, resume or cancel with an uncertain result. (L363, L429–433)

Approved in the independent source review.

**What changed from November 7 to December 29 in “How Off-Session Payments work”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe specified `2026-08-26.preview` for payment requests and showed `2026-10-28.preview` for event destination creation. On December 29, 2026, the integration guide requires JSON API v2 `2026-12-16.preview` or later and illustrates that version for both operations. It explicitly directs the integration to obtain consent, attach the saved method to the customer and restrict Connect use to direct charges. It adds Bacs, Australia BECS and New Zealand BECS to the named debit methods. Separate v2 event setup remains necessary, with December adding HTTPS and verification using the destination’s own secret. (November L11–37, December L11–45)

November’s examples used `amount`, `cadence`, `retry_details.retry_strategy=best_available` or an explicit retry policy and returned `pending`. December documents `raw_amount` or itemized one-time Prices excluding custom unit amounts, card-only stored credential classification without scheduling, and `retries.enabled=true` as a prerequisite for Smart Retries. The example returns `pending_initial_attempt`. December adds itemized payment and tax limits, `customer_account` for Accounts v2 customers with attached methods and a `target_date` 3–15 calendar days ahead inclusive. Cards use that initial authorization date, debits may start earlier and availability of funds is unguaranteed. These edits do not establish a retry default, removal of older fields, a compulsory migration or live rollout. (November L55–135, December L63–176, L449)

Both guides use asynchronous outcomes. December aligns the previously plural success prose with the singular `v2.payments.off_session_payment.succeeded` event and drops November’s capture-specific timing from the table. It explains that bank-debit submission is insufficient for success, which follows guarantee and can still be followed by a return or dispute. November already described guarantee timing for the US bank test method. Both examples retain a mismatched GET ID. (November L47–49, L135–171, L441, December L55–58, L174–211, L533)

November said terminal payments allowed no more operations. December expressly allows retrieval and metadata or description updates while ending authorization attempts. It distinguishes missing customers from invalid payment methods, adds cancellation eligibility and race conditions, and calls for a status check before repeating uncertain pause, resume or cancel requests even with the same idempotency key. Cancellation does not refund a success. The 4–8 Smart Retries over 1 week to 2 months and failure on paused-window expiry remain unchanged. December adds event-based tracking without a next-retry timestamp and explains sandbox clock inheritance, precedence and verification. (November L296–330, L374–382, December L330–363, L403–433, L443–470)

Approved in the independent source review.

## S4067 · Migrate from Payment Intents to the Off-Session Payments API

`wiki/stripe-index.md` → `wiki/concepts/stripe-off-session-payments.md` → `wiki/sources/source-stripe-off-session-payments-api.md` → `raw/stripe-payments-off-session-payments-migrate-from-payment-intents-2026-12-29.md`

**For “Migrate from Payment Intents to the Off-Session Payments API”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, Stripe directs businesses with direct Payments integrations using `off_session=true` for recurring or unscheduled business-initiated transactions to replace `POST /v1/payment_intents` with JSON `POST /v2/payments/off_session_payments` using `2026-12-16.preview` or later. The guide excludes Stripe Billing subscriptions and invoices. If capture must be delayed, use `Payment Intents` with `capture_method=manual`. The preview instructions do not establish account eligibility. (December L9–13, L33–45)

Collect and save the customer’s method on-session through `Checkout Sessions` or continue directly with `Setup Intents` to save without charging or `Payment Intents` to charge and save. Later declines or authentication requests remain possible. Pass the customer and saved method IDs with `raw_amount.amount.value` in the smallest currency unit and `raw_amount.amount.currency`, or use `items` for Stripe Prices. `on_behalf_of` and `transfer_data` each require separate private preview access and cannot accompany `items`. For cards, set `payment_method_options.card.stored_credential_usage` to `recurring` or `unscheduled` according to the schedule. Omit it for non-cards. `installment` is unsupported. Explicitly set `retries.enabled` to `true` for eligible retries or `false` to disable them. (December L17–23, L45, L99–128, L177–191)

Before migrating, set up a separate v2 thin-event destination and verify signatures with its own secret. `pending_initial_attempt` acknowledges creation. Under `v2.payments.off_session_payment.*`, `succeeded` confirms success, `attempt_failed` can precede a retry and `failed` means retries are exhausted or impossible. Fetch the payment using `related_object` and follow `payment_record` when available. Charge-based workflows apply to Stripe attempts creating a `Charge`, with access to the Charge ID property also required for lookup. Other processors reached through Orchestration use payment and attempt records. (December L25–29, L47–75, L124, L132–169)

Test signatures, event handling and both failure paths in the sandbox. Send `Idempotency-Key` and reuse the key, API and account or sandbox for the same operation within 30 days. Keys do not deduplicate across APIs. Keep old payments and retries with their existing handlers, exclude new v2 obligations from old jobs and reconcile by ID before replacing any payment. On rollback, redirect future obligations, continue handling existing v2 payments and retries, and cancel unresolved v2 payments if eligible before moving them back. Confirm the outcome before creating a replacement. (December L130, L193–209)

Approved in the independent source review.

**What changed from November 7 to December 29 in “Migrate from Payment Intents to the Off-Session Payments API”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 migration guide requires direct integrations to choose `retries.enabled=true` for eligible failures or `false` to disable retries. On November 7, 2026, omitting `retry_details` defaulted to `none`, and `retry_details.retry_strategy=best_available` enabled automatic retries. December’s example explicitly disables retries and establishes no new default. November’s required `cadence` becomes guidance to set `payment_method_options.card.stored_credential_usage` to `recurring` or `unscheduled` for saved cards, exclude `installment` and omit the field for non-cards. December moves `amount.value` and `amount.currency` under `raw_amount.amount`, specifies the smallest currency unit for value and offers `items` for Stripe Prices. Previously listed as unchanged, `on_behalf_of` and `transfer_data` now expressly require separate private preview access and exclude `items`. (November L113–119, L166–180, December L45, L104–128, L177–191)

Both dates cover direct `off_session=true` integrations for recurring and unscheduled business-initiated payments and exclude Stripe Billing subscriptions and invoices. November required `2026-04-22.preview` for payments and showed `2026-10-28.preview` for destination creation. December specifies `2026-12-16.preview` or later for payments and shows that version for both operations. The SDK reference changes from private to public preview without establishing rollout or account access. December adds `Checkout Sessions` while retaining direct on-session collection and warns explicitly that delayed capture requires `Payment Intents` with `capture_method=manual`. Neither capture guarantees a later charge after authentication. (November L9–23, L33–43, L52–54, L98–100, December L9–23, L33–45, L54–56, L100–102)

The immediate v2 status changes from `pending` to `pending_initial_attempt`. Both guides require a separate thin-event destination with its own signing secret. `succeeded` confirms success, `attempt_failed` can precede a retry, and `failed` is terminal. November described a `Charge` on every attempt and outcome data in `payment_record`. December limits Charge-based workflows to Stripe attempts that create a `Charge`, conditions Charge ID lookup on property access and identifies `payment_record` as the associated record ID when available. Other processors reached through Orchestration use `PaymentRecord` and `PaymentAttemptRecord`. (November L25–29, L45–51, L113, L144–158, December L25–29, L47–51, L124, L155–169)

November advised using an idempotency key and moving production traffic after sandbox validation. December specifies reusing the key, API and account or sandbox for the same operation within 30 days. It adds that keys cannot prevent duplicates across APIs. After testing signatures, event receipt and both failure paths, separate obligations at cutover, keep existing payments and retries with their original integration and reconcile by ID before replacing payments. On rollback, redirect future obligations and continue handling existing v2 payments. Cancel an unresolved v2 payment if eligible and confirm its outcome before moving the obligation back. (November L119, L182–190, December L130, L193–209)

Approved in the independent source review.

## S4068 · Route off-session payments with Orchestration

`wiki/stripe-index.md` → `wiki/concepts/stripe-off-session-payments.md` → `wiki/sources/source-stripe-payments-off-session-payments-orchestration.md` → `raw/stripe-payments-off-session-payments-orchestration-2026-12-29.md`

**For “Route off-session payments with Orchestration”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows how an integration with access to both the Off-Session Payments and Stripe Orchestration private previews can route off-session card payments across supported processors. Onboard the destination processor and activate a routing configuration. Connect, requests containing raw card data and Smart Retries are excluded (L9–21). Configure sandbox rules in the Dashboard to select a main processor and optionally a retry processor (L23–25). On the server, set `payments_orchestration.enabled=true` for each `POST /v2/payments/off_session_payments` request. Active rules select the processor, so omit processor and routing-rule IDs. The `2026-12-16.preview` example sets `retries.enabled=false` (L27–58). After a test attempt, check **Processor** and **Recent activity** in the Dashboard for the selected processor and matching configuration, or retrieve the `PaymentRecord` referenced by `payment_record` and inspect `processor_details.type`. Confirm the intended routing and check processor-specific limitations. Routing verification alone does not establish payment success or live account eligibility (L60–64).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Route off-session payments with Orchestration”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe told users to test with sandbox rules and test payment methods and confirm the intended rule and processor. On December 29, 2026, it added specific post-attempt checks for **Processor** and **Recent activity** in the Dashboard and an alternative lookup of `processor_details.type` on the `PaymentRecord` identified by `payment_record`. These instructions make routing easier to verify without establishing payment success (November L50–52, December L60–64). The server-side creation example moved from `2026-04-22.preview` with `amount`, `cadence=recurring` and empty `metadata` to `2026-12-16.preview` with `raw_amount.amount`, `payment_method_options.card.stored_credential_usage=recurring` and `retries.enabled=false`, omitting `metadata` (November L29–46, December L31–56). Both guides require access to both private previews, an onboarded destination processor, active routing configuration and per-request `payments_orchestration.enabled` opt-in without processor or rule IDs. Both remain card-only and exclude Connect, raw card data and Smart Retries while allowing an optional retry processor in routing rules (November L9–25, L48, December L9–27, L58). The edits establish neither a mandatory migration nor a new retry default, removal of earlier fields or broader availability.

Approved in the independent source review.

## S4069 · Smart Retries on Off-Session Payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-off-session-payments.md` → `wiki/sources/source-stripe-off-session-payments-api.md` → `raw/stripe-payments-off-session-payments-smart-retries-2026-12-29.md`

**For “Smart Retries on Off-Session Payments”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells merchants using Off-Session Payments to select Smart Retries in Dashboard Payment retries and set `retries.enabled=true` on `POST /v2/payments/off_session_payments` for eligible failures. Set `false` to disable retries. The recurring card example uses `2026-12-16.preview`. The private-preview interest form does not confirm account access. (L9–21, L35–67)

Stripe uses AI to schedule Smart Retries within 1, 2 or 3 weeks or 1 or 2 months and recommends 8 tries within 2 weeks as the default. A custom schedule replaces AI scheduling with up to 3 retries per payment and up to 9 days between attempts. For heuristic Direct Debit retries, enable the methods you use in the Dashboard and pass a Direct Debit `PaymentMethod`. Both alternatives use `retries.enabled=true`. By default, Stripe skips automatic retries for the listed issuer hard declines, including `authentication_required`. (L23–39, L69–83, L111–122)

Set up destinations for the required v2 events and subscribe to `v2.payments.off_session_payment.attempt_started` for Smart Retries and custom schedules. Track authorization attempts in `retries.attempts` and inspect the linked `PaymentRecord.failure_details` using a preview API version. A `pending_retry` payment can be paused, but expiry while paused causes `exceeded_retry_window`. Monitor `succeeded` for success and `failed` for failure without further retries, potentially on the first attempt if disabled or non-retryable. Retrieve the `OffSessionPayment` for `failure_reason`. A missing customer produces `customer_invalid`, distinct from `no_valid_payment_method` for a missing method or card or an inactive mandate. (L85–109)

Approved in the independent source review.

**What changed from November 7 to December 29 in “Smart Retries on Off-Session Payments”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe instructed integrators to request `retry_details.retry_strategy=best_available` and inspect the response for `smart`, `scheduled` or `heuristic`. On December 29, 2026, it directs them to set `retries.enabled=true` for eligible failed Off-Session Payments or `false` to opt out. The creation example changes from `2026-04-22.preview` to `2026-12-16.preview`. The guide does not establish removal of the earlier fields, a default if omitted or a mandatory upgrade. (November L29–45, L53–61, December L41–67, L75–83)

The Dashboard link changes from Revenue Recovery to Payment retries at the same URL. November referred to subscriptions, invoice recovery and an ACH Direct Debit toggle. December describes payment recovery and enabling retries for the Direct Debit methods used. It retains heuristic retries with a Direct Debit `PaymentMethod` but omits November’s explicit AI exclusion. Neither AI support for Direct Debit nor broader eligibility follows from that omission. The Smart Retry windows of 1, 2 or 3 weeks or 1 or 2 months, recommended 8 tries within 2 weeks and custom limits of 3 retries with up to 9 days between attempts remain unchanged. December adds a private-preview interest form without confirming access. (November L9–25, L47–61, December L9–39, L69–83)

November directed readers to `retry_details.attempts` and `last_authorization_attempt_error`. December directs them to `retries.attempts` and the linked `PaymentRecord.failure_details` retrieved with a preview API version. It retains the required event list and manual pause from `pending_retry`, including failure if the window expires while paused. It clarifies that `v2.payments.off_session_payment.failed` can occur on the first attempt when retries are disabled or impossible, beyond November’s exhaustion description. It adds `customer_invalid` for a missing customer, `payment_method_currency_invalid` for an unsupported payment currency and `rejected_by_partner` for partner rejection or an unrecoverable processing error. A missing method or card or inactive mandate remains `no_valid_payment_method`. December changes the issuer hard-decline prohibition to a default and drops `transaction_not_allowed` from the list without establishing retry eligibility for that code. (November L63–98, December L85–124)

Approved in the independent source review.

## S4071 · Online payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-accept-a-payment.md` → `raw/stripe-payments-online-payments-2026-12-29.md`

**For “Online payments”, which action or information is documented, who can use it and under what conditions?**

On December 29, 2026, Stripe directs businesses without a website to Payment Links. Businesses with a website can embed or redirect to the recommended full Checkout page, embed a separate form or build a custom Elements page with `Checkout Sessions` support for tax, discounts, shipping and currency conversion (lines 11–27). Businesses choosing advanced `Payment Intents` integrations build and maintain those features themselves, using web Elements or the Mobile Payment Element for iOS, Android or React Native (lines 57–63). Native Mobile Checkout Elements is separately marked private preview. Checkout studio supports no-code Dashboard management, with payment-method configuration marked public preview (lines 17, 31 and 39). Those labels do not establish individual account access. Customers can reuse saved cards or US bank accounts at Link-enabled businesses (line 49).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Online payments”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe recommended `Checkout Sessions` for most integrations and compared it with `Payment Intents` in detailed tables. Both supported Elements, with merchants responsible for their own checkout logic on the `Payment Intents` path (lines 35–62). On December 29, 2026, the guide starts with hosted Checkout and gives businesses separate Elements routes by API. The full page remains recommended for embedding or redirecting, and the division of checkout responsibilities remains intact (November lines 19 and 37–45, December lines 11–27 and 57–63). Removing the tables does not establish changes to expiry or webhook behavior. November marked Checkout studio and its payment-method configuration private preview (lines 27 and 70). December leaves the general studio description unlabeled and marks payment-method configuration public preview (lines 17 and 39). December also adds Managed Payments for digital products and private-preview Mobile Checkout Elements, while retaining November’s Mobile Payment Element for iOS, Android and React Native under advanced `Payment Intents` integrations (November line 25, December lines 29–31 and 57–63). The revised descriptions do not establish general availability or eligibility for a particular business.

Approved in the independent source review.

## S4092 · Add custom payment methods

`wiki/stripe-index.md` → `wiki/concepts/stripe-custom-payment-methods.md` → `wiki/sources/source-stripe-payment-element-custom-payment-methods.md` → `raw/stripe-payments-payment-element-custom-payment-methods-2026-12-29.md`

**For “Add custom payment methods”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows merchants with a Stripe account and a completed deferred payments integration how to display externally processed methods in web Elements using the Payment Intents API. Create the method with a name and logo in the Dashboard and obtain its `cpmt_` type ID. The merchant must comply with its provider agreement and applicable laws (lines 9–32). For the Payment Element, supply that ID and `payment.type` in `customPaymentMethods`. When the customer submits the form, await `elements.submit()` and route a matching `selectedPaymentMethod` to the external payment flow (lines 34–53, 148–169). For Express Checkout Element custom buttons, supply the Dashboard ID and an `expressCheckout` object in `customPaymentMethods`. This preview requires Payment Intents and excludes Checkout Sessions (lines 195–233). Embedded Payment Element content and Express Checkout buttons have separate preview access requests. Render only trusted content in either `handleRender` container because uncontrolled markup can introduce XSS (lines 56–66, 136–146, 295–315). Both Elements place custom methods last by default. Set `paymentMethodOrder` to change the order. For Express Checkout, detect rendered buttons by method ID in `availablepaymentmethodschange` and replace the array through `elements.update()`. Stripe calls `handleDestroy` before button removal (lines 171–193, 297–303). The external provider’s result establishes completion. Stripe reporting is optional. The server example uses `2026-12-16.endive` with `invoice_partial_payments_beta=v3` and reports `guaranteed` for a successful payment (lines 13–15, 317–368).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Add custom payment methods”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the page directed readers to Checkout Sessions API and Payment Intents API variants and supplied no implementation body (lines 7–14). On December 29, 2026, it still directs Checkout Sessions users to separate guidance, while merchants with a Stripe account and a completed deferred integration can find the Payment Intents implementation on the base page. It shows how to create a Dashboard `cpmt_` ID, configure `payment.type` for the Payment Element and route the selected method when the customer submits the form. The merchant processes and finalizes the payment externally, remains responsible for its provider agreement and applicable laws, and can optionally report the actual result to Stripe (lines 9–53, 148–169, 317–368). The December guide explicitly limits the Express Checkout Element custom-button preview to Payment Intents, excluding Checkout Sessions. It shows the Dashboard ID alongside an `expressCheckout` object, separate preview access requests for embedded Payment Element content and Express Checkout buttons, trusted rendering for both, and last-place ordering by default with `paymentMethodOrder` overrides (lines 56–66, 136–146, 171–233, 295–315). Developers can now find how to detect rendered buttons by method ID in `availablepaymentmethodschange` and replace the array through `elements.update()`, with `handleDestroy` called before removal (lines 297–303). November’s index cannot establish earlier implementation behavior. The expanded instructions establish neither a rollout nor account eligibility, and the December server example’s `2026-12-16.endive` with `invoice_partial_payments_beta=v3` does not establish a mandatory upgrade (lines 317–326).

Approved in the independent source review.

## S4093 · Design a custom integration

`wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-payment-element-design-integration.md` → `raw/stripe-payments-payment-element-design-an-integration-2026-12-29.md`

**For “Design a custom integration”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide helps developers choose a custom web Payment Element flow. Stripe recommends Checkout Sessions for most integrations, including basic payment collection and full line-item checkout. Adaptive Pricing requires Checkout Sessions in this comparison. With `ui_mode: "elements"`, initialize Checkout with the Session secret and confirm on the client using React’s `checkout.confirm` or HTML’s `actions.confirm()` after `checkout.loadActions()` (lines 9–13). Developers choosing Payment Intents maintain checkout features themselves. Use a `PaymentIntent` for payment or a `SetupIntent` for future use. Create the Intent before loading static checkout and supply its secret to Elements. Collect payment details first and defer Intent creation and confirmation until submission for multi-page flows that collect details before review or submission, or when changing amounts can affect method eligibility (lines 21–44). Client confirmation through a Stripe SDK handles next actions and localizes errors. If server business logic must run first, confirm immediately afterward on the server to prevent intervening client changes and handle required next actions manually or with an SDK. Confirmation transfers payment details and can still require customer action (lines 46–56).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Design a custom integration”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the canonical page introduced custom Payment Element design and offered only two documentation links, Checkout Sessions with `payment-ui=embedded-components` and Payment Intents with `payment-ui=elements` (lines 5–14). On December 29, 2026, it retained the same purpose and directly recommended Checkout Sessions for most integrations, explained client confirmation with a Checkout Session secret and described the checkout features Payment Intents developers must maintain (lines 5–15). Developers can now use the captured diagram to select two-step confirmation for multi-page checkout, Intent-first collection for static checkout, or collecting payment details before creating the Intent for dynamic checkout. For dynamic checkout, defer Intent creation and confirmation until submission and use server finalization if business logic must precede confirmation (lines 21–44). The guide also explains automatic SDK handling of next actions on the client and the server integrator’s responsibility to confirm immediately after business logic runs and handle any required next actions (lines 46–56). The April wiki chapter already covered the main design choices. The comparison establishes expanded guidance at this URL without dating a product rollout, establishing an SDK version change or showing that either linked variant was removed.

Approved in the independent source review.

## S4099 · Migrate to the Payment Intents API

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-legacy-apis.md` → `raw/stripe-payments-payment-intents-migration-2026-12-29.md`

**For “Migrate to the Payment Intents API”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide describes how developers can migrate an existing cards and Charges integration incrementally while running both APIs in parallel. Stripe recommends upgrading the API version and directs SDK users to upgrade the library. Versions before `2019-02-11` use `requires_source` and `requires_source_action` for `requires_payment_method` and `requires_action` respectively (lines 11–28). For one-time web Elements payments, the server creates a `PaymentIntent` and makes it accessible to the client. The browser calls `confirmCardPayment` to initiate the charge. With automatic confirmation, the server fulfills after `payment_intent.succeeded` (lines 43–90). To save during checkout, supply the Customer ID and `setup_future_usage`, using `on_session` for customer-present reuse only and `off_session` for off-session or mixed reuse. Saving follows confirmation and any required customer actions. The example omits the Customer ID (lines 187–207). To save without charging, create a `SetupIntent` on the server, confirm with `confirmCardSetup` on the client and use the returned PaymentMethod ID for attachment after success. For later payments, explicitly select the Customer and saved instrument and flag off-session use when applicable. List saved methods through the Payment Methods API (lines 242–273).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Migrate to the Payment Intents API”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

December 29, 2026 adds cURL comparisons showing developers where to create a `PaymentIntent` on the server and which separate server-side Charge request to remove from existing Elements, historical Payment Request Button and checkout-saving flows. November 7, 2026 already explained that `confirmCardPayment` initiates the charge and that automatic confirmation requires server fulfillment on `payment_intent.succeeded` (November lines 43–63, 82–104 and 133–155, December lines 43–90, 109–158 and 187–238). The examples do not establish Endive compatibility for the Payment Request Button Element. The separate Integration Upgrade Map records support through Dahlia and an error when creating that Element starting with Endive. For saving outside checkout, December contrasts the former absence of server code at that step with `POST /v1/setup_intents`. November already called for server creation and client confirmation without an initial payment (November lines 159–169, December lines 242–263). December’s checkout example sets `setup_future_usage=off_session` but omits the Customer ID. Both captures still specify the Customer ID and future usage for automatic saving after confirmation and required customer actions (November line 133, December lines 187–207). The link for pre-`2019-02-11` status names changed to the changelog, while the mappings stayed the same (both dates, lines 23–26). The examples establish neither a new default nor a change in live availability.

Approved in the independent source review.

## S4100 · Charges versus Payment Intents APIs

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-legacy-apis.md` → `raw/stripe-payments-payment-intents-migration-charges-2026-12-29.md`

**For “Charges versus Payment Intents APIs”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 comparison recommends that developers migrating multiple payment flows incrementally update `Charge` readers first. For Charges created through either API, `charge.payment_method_details` and `charge.billing_details` are available across API versions. Read the method ID from `charge.payment_method` and the card brand from `charge.payment_method_details.card.brand` (lines 31–35, 43–51 and 58–67). New integrations cannot create payments through Charges. Stripe deprecates card payment creation through Charges and plans to remove support without specifying a date. Charges does not support businesses in India, bank-requested card authentication or Strong Customer Authentication. Stripe directs developers to Checkout or Payment Intents, which supports custom flows and triggers additional authentication when required by regulation, custom Radar rules or redirect-based methods (lines 13–29).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Charges versus Payment Intents APIs”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the comparison listed seven brands each for `charge.source.brand`, `charge.source.card.brand` and `charge.payment_method_details.card.brand` (lines 51 and 67). On December 29, 2026, both legacy lists add `Cartes Bancaires`, `Eftpos Australia`, `Girocard` and `Unknown`, while the common field adds `cartes_bancaires`, `eftpos_au`, `link` and `unknown` (lines 51 and 67). Developers migrating `Charge` readers should account for the expanded response values without assuming `Girocard` maps to `link`. The edit establishes no service rollout or new acceptance eligibility. Both dates retain the advice to update readers first when migrating multiple flows incrementally, the cross-version availability of `payment_method_details` and `billing_details` on Charges from either API, the deprecation of creating card payments through the Charges API and the bar on new integrations creating payments through Charges (both dates, lines 21–35).

Approved in the independent source review.

## S4160 · Save a customer's payment method without making a payment

`wiki/stripe-index.md` → `wiki/concepts/stripe-setup-intents.md` → `wiki/sources/source-stripe-save-and-reuse-elements.md` → `raw/stripe-payments-save-and-reuse-2026-12-29.md`

**For “Save a customer's payment method without making a payment”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows businesses how to save a customer’s payment method without charging it for recurring payments or a one-time payment whose amount is determined later. Card-present Terminal transactions use a separate process. Manual server-side confirmation or separate presentation of methods leads to an alternative guide (lines 9–17 and 34). Obtain explicit consent for the intended uses, including offline charges and future redisplay. Keep written agreement covering authorization, payment timing and frequency, amount determination and subscription cancellation terms where applicable (lines 19–32). Enable at least one payment method and use a method eligible for saving. On the server, create a `SetupIntent` with `customer` for a Customers v1 `Customer` or `customer_account` for a customer-configured Accounts v2 `Account`. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version (lines 56–72 and 83–110). In the browser, use the Payment Element and `stripe.confirmSetup`, then check the SetupIntent status. `succeeded` confirms saving to the supplied owner, `processing` is pending and `requires_payment_method` calls for another method (lines 235–250, 579–581 and 673–725). A later off-session charge requires a separate payment attempt. The guide creates and confirms a `PaymentIntent` with the same owner and saved method. On the documented HTTP 402 failure, bring the customer back to authenticate the declined PaymentIntent for `authentication_required` or provide replacement details for other failures (lines 821–892).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Save a customer's payment method without making a payment”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the page said to save a payment method and charge it later, then offered links to the Checkout Sessions API embedded-components variant and the Setup Intents API Elements variant (lines 5–14). On December 29, 2026, the goal stayed the same, but the page itself showed businesses how to obtain consent, enable a supported method, create a customer-linked `SetupIntent`, confirm it with the web Payment Element and verify `succeeded` before treating the method as saved. A later off-session `PaymentIntent` can still require authentication (lines 5–34, 56–110, 579–581, 673–725 and 821–892). December describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users, with a preview version required for participants. Its manual setup examples send `allowed_payment_method_types[]` and its recommended Dashboard path uses automatic selection (lines 64–72 and 83–135). December also distinguishes account location from IP location. India-based accounts lack Google Pay support. With an account outside India, users with Indian IP addresses can test Google Pay in a sandbox only. Apple Pay does not display for Indian IP addresses in any mode (lines 994–1003). November’s selector cannot establish when these rules took effect, whether a request field changed or whether Stripe removed the Checkout Sessions option.

Approved in the independent source review.

## S4196 · Find your use case

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-use-cases-get-started.md` → `raw/stripe-payments-use-cases-get-started-2026-12-29.md`

**For “Find your use case”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide helps businesses choose how to accept payments. It directs businesses without a website or that prefer no code to Payment Links, businesses with a website and coding capability to hosted or embedded full-page Checkout, and those needing fully custom checkout to Elements with the Checkout Sessions API. It directs businesses to register for a Stripe account. The registration exception applies to anonymous coding-agent sandboxes (lines 9–22). Managed Payments is listed for digital products only when Stripe acts as merchant of record (lines 24–33). For no-code in-person payments, the guide lists phone-based Tap to Pay or ready-made apps for existing S700, S710 or Verifone V660p readers. Connecting a reader to your own app or point of sale requires the Terminal SDK and code (lines 35–42). No-code subscriptions use Payment Links with recurring prices, SaaS website subscriptions use Checkout with Billing, and merchant-scheduled charges against saved methods use off-session payments. Platform operators enabling other businesses to accept payments are directed to Connect. Businesses getting paid through another company’s platform follow its setup without building a Stripe integration (lines 44–53). These recommendations do not establish individual eligibility or live availability.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Find your use case”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 listed Checkout, Elements, Payment Links, mobile and private-preview Checkout studio alongside general no-code guides (lines 5–7 and 13–37). December 29, 2026 makes website access and coding capability the initial decision, specifies hosted or embedded full-page Checkout for a coded website and Elements with Checkout Sessions for fully custom checkout, and limits its Managed Payments recommendation to digital products (lines 5–7 and 13–33). It adds a no-code reader list covering existing S700, S710 and Verifone V660p devices, distinguishes custom Terminal SDK integration, and separates recurring-price Payment Links, SaaS Checkout with Billing, scheduled off-session charges and Connect platform operators from businesses paid through another platform (lines 35–53). The missing studio link does not establish withdrawal or a preview-status change. Both dates direct businesses to register while describing registration-free anonymous coding-agent sandboxes. December changes CLI installation guidance from npm to an operating-system script and a new terminal (November lines 11 and 15, December lines 11 and 22). Both dates recommend Checkout Sessions with the Payment Element for most integrations and identify Adaptive Pricing as exclusive to Checkout Sessions in that comparison. December removes an extra `checkout.createPaymentElement()` call from the HTML example. This edit establishes no API change or removal of Payment Intents (line 9 on both dates).

Approved in the independent source review.

## S4213 · Instant Payouts for Stripe Dashboard users

`wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payouts-instant.md` → `raw/stripe-payouts-instant-payouts-2026-12-29.md`

**For “Instant Payouts for Stripe Dashboard users”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells Stripe Dashboard users how to check eligibility and request an Instant Payout. The Balances API omits `instant_available` for users who are not yet eligible. Eligible users with no eligible funds see `amount` of zero. Neither response indicates that a payout has been requested. New users aren’t immediately eligible. Check the Dashboard for individual eligibility in the 36 listed account countries. Platforms offering payouts to users have separate Connect guidance. (L9–11, L21–60, L81–124, L135–139)

With a positive eligible balance and an eligible destination for the account country, use **Balances → Pay out** or call the Payout API with `method=instant` and the debit card or bank account ID as `destination`. The Dashboard prompts users to add a method if needed. Mobile users must qualify for both the app and Instant Payouts. Requests can be made any day, including holidays, and funds typically settle within 30 minutes. (L11, L62–75, L124–133, L195–203, L209–221)

Stripe calculates eligibility across the balance. Completed card payments, including cards used through Link, can qualify immediately. ACH and SEPA debits must fully settle. Supported payment methods, local currencies and a roughly six-business-day availability window apply. Multi-currency settlement is unsupported. Stripe withholds pending recovery debits and Capital repayments and pre-deducts the fee. Each request must fit the currency-specific transaction limits and remaining daily amount allowance, with at most 10 payouts per day. The request time determines the day, with regional resets. (L15–19, L141–169, L171–193)

Approved in the independent source review.

**What changed from November 7 to December 29 in “Instant Payouts for Stripe Dashboard users”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe’s Dashboard guide said the Balances API showed `amount` of zero for users who were not yet eligible. On December 29, 2026, it says the response omits `instant_available` for those users and shows zero for eligible users without eligible funds. Check for the field before reading its amount and distinguish the two cases. Creating a payout still requires a separate request with `method=instant` and an eligible destination. (November L81–133, L195–202, December L81–133, L197–203)

November specified midnight Paris time for the EU. December specifies midnight Bucharest time for Romania and midnight Paris time for the rest of the EU. Use the applicable local reset when assigning requests to a day. Both guides count payouts by request time and retain the daily amount limit and maximum of 10 payouts per day. (November L141–157, December L141–158)

November described eligible funds by payment method. December explicitly says Stripe calculates `instant_available` across the entire balance and applies the card rules to card payments through Link. Both allow eligible card funds on charge completion, require full settlement for ACH and SEPA debits and retain the supported-currency, availability-window, deduction, fee and daily allowance restrictions. The comparison establishes revised documentation without identifying an API version change or when service behavior changed. (November L15–19, L159–168, December L15–19, L160–169)

Approved in the independent source review.

## S4214 · Institution support for Instant Payouts

`wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payouts-instant.md` → `raw/stripe-payouts-instant-payouts-banks-2026-12-29.md`

**For “Institution support for Instant Payouts”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe guide directs eligible users to select their account country to check whether their institution supports Instant Payouts. It names Australia, Canada, supported EU countries, Hong Kong, Malaysia, Monaco, New Zealand, Norway, Singapore, the United Arab Emirates, the United Kingdom and the United States. Only listed institutions qualify, and payouts must use local currency, such as CAD for a Canadian business (L7–11, L15). Businesses interested in another country can notify Stripe (L15). The 37 country links do not themselves establish support for a particular card or account or confirm individual eligibility (L17–91).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Institution support for Instant Payouts”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The December 29, 2026 capture provides country-specific links where November 7, 2026 included institution tables and rail guidance. November distinguished all versus some debit cards or accounts, covered Canadian Visa or PLUS debit cards and required UK account institutions to use Faster Payments (November L17–21, L5672–5676, L6569–6582, L6797). December’s country links alone cannot verify those details or establish that support changed (December L17–91). November’s overview and other-country notice said “the European Union” and omitted Monaco despite an existing Monaco Accounts section (November L9, L7963–7967, L8639–8641). December explicitly names Monaco and says “supported European Union countries” (December L9, L15, L65). Both retain eligibility, local currency and listed-institution restrictions (both L9–11). The revised wording does not establish when service began in Monaco or whether any market lost support.

Approved in the independent source review.

## S4230 · How products and prices work

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-products-prices.md` → `raw/stripe-products-prices-how-products-and-prices-work-2026-12-29.md`

**For “How products and prices work”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide lists tiered Prices as supported for merchants using Payment Links, while decimal amounts and usage-based Prices remain disallowed there. Customers can choose an amount for a single payment through Checkout or Payment Links, but recurring payments do not support that option (lines 41–48, 148–163). Merchants can create Products and Prices in the Dashboard or import them through the APIs. Use separate Products for distinct customer choices and Prices for interval or currency variants. For Checkout, specify a Price ID per line item or use API-only inline pricing. Checkout calculates the total and displays the associated Product's name and image (lines 70–96, 100–114). Subscriptions require recurring Prices with intervals of at most three years. Both `recurring.interval` and `recurring.interval_count` must match across Prices unless flexible billing mode is used for mixed intervals (lines 122, 169–172). To change an amount, create a new Price and archive the existing one with `active=false` to preserve transaction history (lines 136–140).

Approved in the independent source review.

**What changed from November 7 to December 29 in “How products and prices work”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe's catalog table disallowed tiered Prices with Payment Links (lines 146–159). On December 29, 2026, it marks them supported while still disallowing decimal amounts and usage-based Prices with Payment Links (lines 148–163). Merchants can now find explicit support for tiered pricing in the overview, consistent with the earlier Payment Links guide's recurring tiered option. The edit establishes neither a rollout date nor support for every pricing combination. December also adds instructions for AI agents to verify exact tax-code identifiers and categories, disclose unverified matches, link to the list and leave legal classification to the user. It adds a link for collecting subscription taxes without changing the explanation of `tax_behavior` (November lines 27–29, 62–64 and December lines 27–31, 64–66). Both captures tell merchants to create a replacement Price for a new amount and archive the old one with `active=false`. December makes the instruction against editing `unit_amount` more explicit and retains the same Dashboard and API archive options (November lines 134–138 and December lines 136–140).

Approved in the independent source review.

## S4231 · Manage products and prices

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-products-prices.md` → `raw/stripe-products-prices-manage-prices-2026-12-29.md`

**For “Manage products and prices”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide tells merchants to delete all associated Prices before permanently deleting a Product in the Dashboard. Only never-used Prices can be deleted. If a Price cannot be deleted, archive the Product instead. The API supports Price archival through `active=false` and cannot delete a Price. Archiving a Product or Price blocks its use on new invoices and subscriptions, leaves existing subscriptions active until canceled and deactivates existing Payment Links using the Product (lines 106, 143–156, 433, 451, 471–483).

Merchants can create and update their catalog in the Dashboard or through the API. A Dashboard Product needs at least one Price to save. Flat-rate and package pricing allow one-time or recurring Prices. Graduated, volume and usage-based pricing require recurring Prices. Although the introduction broadly describes variable pricing as requiring the API, the December 29 catalog overview distinguishes merchant-defined inline Prices, which require the API, from customer-chosen amounts. Merchants can configure customer-chosen amounts in the Dashboard for one-time payments through Checkout or Payment Links only (management guide lines 9–14, 38–46, 171–179 and How products and prices work lines 41–48).

Stripe Tax users can override the preset Product tax code. A Product statement descriptor overrides the charge type’s default unless an invoice descriptor is set (lines 32–33). API callers must create a new Price to change `currency`, `unit_amount` or `recurring`. For amount changes, Stripe recommends switching to the replacement ID and deactivating the old Price. Adding currency options to an existing single-currency Price remains possible in the Dashboard (lines 167, 349, 407–409).

For decimal invoice pricing, multiply by quantity, round each line to the nearest minor unit with halves up, then sum. Automatic exclusive taxes use invoice-level rounding including invoice discounts. Manual tax rounding is configurable (lines 390–392).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Manage products and prices”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe required a Product to have no associated Prices before deletion, yet its Dashboard instructions allowed deleting or archiving an associated Price first. On December 29, 2026, the Dashboard instructions resolve that ambiguity. Merchants must delete associated Prices first and archive the Product instead if a Price cannot be deleted. Both dates restrict Price deletion to never-used Prices and exclude API Price deletion. Archival still prevents new invoice and subscription use, preserves existing subscriptions until cancellation and deactivates existing Payment Links using the Product (November lines 115, 152–156, 450, 488–500 and December lines 106, 143–147, 433, 471–483).

November listed only `metadata`, `nickname` and `active` as editable while also demonstrating a `lookup_key` update. December instead states that API callers must create a new Price to change `currency`, `unit_amount` or `recurring`. Both dates recommend switching to a replacement ID and deactivating the old Price for an amount change. Both allow adding currencies to an existing single-currency Price in the Dashboard (November lines 176, 366, 424–428, 440–445 and December lines 167, 349, 407–409, 423–428).

December explicitly groups Dashboard pricing models by billing frequency. Flat-rate and package pricing allow one-time and recurring Prices, graduated, volume and usage-based pricing require recurrence, and customer-chosen amounts are one-time only. Both captures offer customer-chosen amounts in the Dashboard exclusively for Checkout and Payment Links, despite the unchanged broad introduction about variable pricing. The December 29 catalog overview distinguishes this payer choice from merchant-defined inline pricing, which requires the API (November lines 11, 39–50, 182–191 and December lines 11, 38–46, 171–179, plus December 29 How products and prices work lines 41–48).

November said a Product descriptor overrides account descriptors for recurring payments. December says it overrides the charge type’s default unless the invoice sets a descriptor. December also explains that Stripe Tax users can select a code when overriding the preset (November lines 33–34 and December lines 32–33).

November said to round each invoice line up. December says to round each to the nearest minor unit, rounding halves up. Multiplication still precedes rounding and summation follows it. The separate tax rounding rules remain unchanged (November lines 407–409 and December lines 390–392). The renamed live-copy section still permits repeated Dashboard copies of a sandbox Product with its Prices. Each creates a separate live Product that receives no subsequent sandbox edits (November lines 591–595 and December lines 574–578). The captures establish revised guidance without establishing when runtime behavior changed.

Approved in the independent source review.

## S4233 · Stripe Projects CLI

`wiki/stripe-index.md` → `wiki/concepts/stripe-projects.md` → `wiki/sources/source-stripe-cli-projects.md` → `raw/stripe-projects-2026-12-29.md`

**For “Stripe Projects CLI”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide says developers and coding agents can provision third-party resources and sync credentials through Stripe Projects. `link` associates or creates a provider account without provisioning. `add` provisions a resource for the active environment. A provider association remains authorized until removed and must be made again for a different Stripe account (lines 49–65, 215–233, 384–411). Ordinary `remove` deprovisions the resource, removes the resource from project state and deletes its credentials from the vault and output files of environments that contained it. `--untrack` only stops tracking and leaves environment file credentials for manual removal. `env remove` only changes membership (lines 69–72, 439–455). Non-interactive destructive commands require `-y` or `--yes`, and non-interactive paid provisioning requires `--confirm-paid-service`. Missing required input causes failure (lines 671–676). For paid upgrades, the provider charges using a Shared Payment Token after payment-method setup. Country support is linked separately (lines 263–267). The CLI agent workflow specifies Stripe CLI 1.40.0 or later, the Projects plugin, catalog verification and initialization if needed. Agents must pause for browser sign-in until the user confirms and show only variable names. Agents connected to Stripe MCP can also provision services, deploy to Vercel and add custom domains without the CLI (lines 17–33, 695–739). Local credential sync does not configure a production host (lines 366–372). The guide establishes neither current provider availability nor individual eligibility or plugin preview status.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Stripe Projects CLI”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide said `projects remove` deprovisioned the resource and removed it from project state but left `.env` and vault credentials for manual removal or `env --pull` (line 70). On December 29, 2026, those resource and state effects remain, but ordinary removal also deletes credentials from the vault and the output files of environments that contained the resource. With `--untrack`, the CLI only stops tracking and users must manually clean up existing environment file credentials (line 72). Both guides distinguish `env remove`, which changes membership only (November lines 437–453, December lines 439–455). November listed `--auto-confirm` and `--quiet`. December specifies `-y` or `--yes` for destructive commands and `--confirm-paid-service` for paid provisioning in non-interactive mode. Both say missing required input causes non-interactive commands to fail (November lines 671–673, December lines 673–675). November showed provider-only upgrades and one combined LLM context file. December shows a provider/service or resource name with optional `[<new_service>]` and describes per-provider skill files, guidance URLs, inline `--fetch` and filtering with `--provider` (November lines 258, 544, December lines 260, 546). December adds a CLI-free route for Stripe MCP-connected agents to provision services, deploy to Vercel and add custom domains. For CLI agents, the minimum remains Stripe CLI 1.40.0, the maintenance link changes from `/cli/upgrade` to `/cli/update`, and the installed skill moves in the instructions from `.skills/stripe-projects-cli/` to `.agents/skills/stripe-projects-cli/` with a `.claude/skills/stripe-projects-cli/` link (November lines 17–33, 701–730, December lines 17–35, 703–732). The edits guide script and agent configuration updates without establishing a plugin release date, removal of omitted syntax or flags, or live availability.

Approved in the independent source review.

## S4243 · Create and send a quote

`wiki/stripe-index.md` → `wiki/concepts/stripe-billing-quotes.md` → `wiki/sources/source-stripe-quotes-create.md` → `raw/stripe-quotes-create-2026-12-29.md`

**For “Create and send a quote”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows how a Stripe Dashboard or API user prepares a quote for a prospective or existing customer, emails the finalized PDF and records acceptance after the customer agrees. It describes sandbox testing. In live mode, finalizing, downloading or accepting one-time invoice quotes requires Invoicing Plus through either channel. Stripe Billing includes subscription quotes (lines 9–15, 150–162 and 178–184). A restricted API key needs `quote_write` for creation, updates, finalization, acceptance or cancellation. PDF downloads alone need `quote_read`, without `quote_write` (lines 52 and 164–173). An API draft can omit the recipient and items, but finalization requires at least one line item and either a customer-configured Account or a Customer. Accounts v2 is generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version in code (lines 54–72). Finalization opens the quote for review and emits `quote.finalized`. A draft preview does not finalize it. After agreement, the user converts the open quote in the Dashboard or accepts it through the API, emitting `quote.accepted` (lines 139–162 and 178–211). One-time prices alone produce a draft invoice with `auto_advance=false`. With a recurring price, a future effective date produces a subscription schedule. Otherwise Stripe creates a subscription and a draft first invoice with `auto_advance=true`. Trials start in `trialing`, and invoice finalization timing depends on settings and webhook responses. Automatic charging requires separately collected payment details and a default payment method before payment is due. Acceptance does not confirm payment (lines 115–131 and 184–211). Canceled or expired quotes cannot be accepted (line 215).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Create and send a quote”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, “Create and send a quote” stated the goal of creating, sending and accepting quotes, then directed readers to separate Dashboard and API variants (lines 5–14). On December 29, 2026, the same page retained that goal and supplied the implementation steps directly (lines 5–19, 139–162 and 178–211). Readers can now distinguish sandbox testing from live-mode access. Invoicing Plus is required to finalize, download or accept live one-time invoice quotes through either channel, while Stripe Billing includes live subscription quotes (December 29, lines 11–15). The guide distinguishes restricted-key `quote_write` operations from PDF-only `quote_read` access (lines 52 and 166). It explicitly allows a customer-configured Account or a Customer before finalization, alongside at least one line item, even though an API draft can omit both recipient and items. It does not specify precedence if both recipient fields are supplied. Accounts v2 is generally available for Connect and Global Payouts and in public preview for other Stripe users, with a preview version required in preview participants’ code (lines 54–72). The user keeps the finalized quote open during customer review and records acceptance only after agreement. One-time prices alone produce a draft invoice with `auto_advance=false`. Recurring prices produce a subscription with a draft first invoice and `auto_advance=true` unless a future effective date selects a schedule (lines 115–131, 150–162 and 178–211). The November selector provides no implementation text for comparison, so the expanded capture establishes documentation coverage, not a new rollout, changed defaults or removal of earlier restrictions.

Approved in the independent source review.

## S4259 · Fraudulent merchant signal

`wiki/stripe-index.md` → `wiki/concepts/stripe-signals.md` → `wiki/sources/source-stripe-radar-account-risk-signals.md` → `raw/stripe-radar-fraudulent-merchant-2026-12-29.md`

**For “Fraudulent merchant signal”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide says Connect platforms and marketplaces on Radar Standard or higher can assess fraud risk for connected accounts where the platform bears losses. Accounts where Stripe bears losses are ineligible. Stripe starts evaluating after creation and completed onboarding. Expect the first signal within a couple of minutes. Later activity produces a new signal only if the assessment changes enough, with no fixed schedule or on-demand evaluation (lines 9–15, 51–61). Verify each webhook signature before processing the thin `v2.signals.account_signal.fraudulent_merchant_ready` event and use `related_object.id` to fetch the signal. Reads return stored results without triggering evaluation. Fetch and list examples use `2026-12-16.preview`. Retrieval lasts up to 180 days after creation. The list example uses `account_details[account]` with a connected account accessible to the key in the same environment and filters for `fraudulent_merchant` (lines 57–69, 104–118). The preview requires `account_details.account` or `account_details.customer`. Listing defaults to the latest signal per requested type. Set `latest_per_type=false` to include history and optionally filter by `created`. Lists always omit signals older than 180 days (December preview update S2506 lines 11 and 29–31). The separate `2026-12-16.endive` GA release confirms the default, history option and age limit (S2473 line 20). `highest` means at least 90% fraud probability and `elevated` at least 50%. Only Plus and Pro provide the 0–100 `probability` and indicators. Both are absent for `unknown`, and indicators require `elevated` or `highest` (merchant guide lines 17–37, 102). For an eligible sandbox account, one active suffix on Accounts v1 `business_profile.name` or Accounts v2 `defaults.profile.doing_business_as` simulates a signal and webhook. The platform chooses any Radar response (lines 152–193). The capture does not verify individual access or live availability.

Approved in the independent source review.

**What changed from November 7 to December 29 in “Fraudulent merchant signal”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 described new or existing accounts and retrieval for up to 90 days. December 29, 2026 explicitly limits eligibility to Connect accounts where the platform bears losses, excludes accounts where Stripe bears losses and documents retrieval for up to 180 days after creation. Both guides specify Radar Standard or higher, omit older signals from lists and illustrate the latest result per requested type (November lines 9–15, 89–97, December lines 9–15, 104–118). Fetch and list examples advance from `2026-10-28.preview` to `2026-12-16.preview`. December specifies a connected account accessible to the key in the same environment (November lines 48–52, 91–97, December lines 63–69, 110–118). The December preview requires `account_details.account` or `account_details.customer` and clarifies that latest-per-type is the default. Set `latest_per_type=false` to include history, optionally filter by `created` and expect signals older than 180 days to remain excluded (S2506 lines 11 and 29–31). The separate `2026-12-16.endive` GA release confirms the same default and history boundary (S2473 line 20). The December releases do not establish history support for November’s example version. December changes `highest` and `elevated` from approximately 90% and 50% to at least 90% and 50%, explains impact values and restricts indicators to those two levels. Both reserve the 0–100 probability and indicators for Plus and Pro and omit both for `unknown` (November lines 19–30, 85, December lines 19–37, 102). Both describe automatic evaluation and thin-event retrieval using `related_object.id`. December adds an expected first signal within a couple of minutes after creation and onboarding, subsequent updates only for sufficient assessment changes, no fixed schedule and no reevaluation on reads. It instructs platforms to verify signatures before processing each event. November explicitly said `data` was always empty. December retains the thin-event description without repeating that guarantee (November lines 44–52, December lines 51–69). December adds Accounts v2 `defaults.profile.doing_business_as` alongside v1 `business_profile.name` for sandbox simulation and specifies platform loss responsibility. The one-active-suffix restriction remains (November lines 131–147, December lines 152–189). These documentation changes establish neither a mandatory version migration nor a payload change or live rollout date.

Approved in the independent source review.

## S4260 · Fraudulent website signal

`wiki/stripe-index.md` → `wiki/concepts/stripe-signals.md` → `wiki/sources/source-stripe-radar-account-risk-signals.md` → `raw/stripe-radar-fraudulent-website-2026-12-29.md`

**For “Fraudulent website signal”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide describes how a platform can request a website fraud assessment for a business with or without a Stripe account. Live use requires Radar Pro. Radar subscriptions include 10, 40, 100, 300 or 1,000 monthly evaluations by tier. Additional live requests incur a country-specific fee, shown as 110.72 JPY per evaluation in this capture. Any Radar plan can test with a sandbox key. Reserved URLs simulate specific results and other URLs return `normal`. Live mode evaluates the actual website, so sandbox results cannot establish live content or completion times (December lines 9–15, 167–202 and 204–218).

The `2026-12-16.preview` examples request `fraudulent_website` in `requested_signals` through `POST /v2/signals/account_evaluations`. Supply an accessible account ID in `account_details.account` with its main URL set in `business_profile.url` for Accounts v1 or `defaults.profile.business_url` for Accounts v2. Without an account, supply `account_details.data.defaults.profile.business_url`. Product description and business names are optional, with the registered name used when the trading name is absent (December lines 31–93).

Most evaluations take a few minutes and some take longer. Verify webhook signatures before processing the thin events. Use `related_object.id` from `v2.signals.account_signal.fraudulent_website_ready` for the signal or `v2.signals.account_evaluation.complete` for the evaluation once all requested signals finish, including a website-only request. The creation response also gives the evaluation ID. For this single signal, completion clears `pending_signals` and populates `evaluated_signals.fraudulent_website` with the result and signal ID. Each resource is retrievable for up to 180 days after its own creation. Retrieval does not start another evaluation (December lines 95–165).

Use `risk_level` together with the LLM-generated `additional_details.explanation` to decide how to handle the business. The levels are `low`, `normal`, `elevated`, `highest` and `unknown`. An `elevated` result can reflect a serious warning sign, several smaller concerns or major unverifiable claims. An `unknown` result explains why Stripe could not assess the website, such as inability to inspect it (December lines 17–29, 124–128 and 152–159).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Fraudulent website signal”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 documented live use for Radar Plus or Pro with a limit of 4,000 requests per month. December 29, 2026 requires Radar Pro and describes 10, 40, 100, 300 or 1,000 included monthly evaluations by subscription tier, then a country-specific fee per excess evaluation. The capture shows 110.72 JPY per excess request. The omission of the earlier cap does not establish unlimited use. Any Radar plan still qualifies for sandbox testing (November line 11, December lines 11 and 204–218).

Platforms could already evaluate a business before account creation or use an existing connected account. December specifies an accessible Stripe account, its `business_profile.url` for Accounts v1 or `defaults.profile.business_url` for Accounts v2, and optional business context. The direct-data route still requires `account_details.data.defaults.profile.business_url`. The same `POST /v2/signals/account_evaluations` operation requests `fraudulent_website`. Examples change from `2026-10-28.preview` to `2026-12-16.preview`. Both signal and evaluation examples now place the explanation in `additional_details.explanation` instead of `details`. Check both response readers. December defines all five retained risk levels and describes `unknown` when evaluation cannot run or lacks essential information. November specifically identified invalid or unreachable URLs (November lines 13–59, 73–90 and 95–130, December lines 13–93, 109–128 and 138–159).

November described `v2.signals.account_evaluation.complete` for multiple signals. December explicitly says it also applies when only `fraudulent_website` was requested. The separate `v2.signals.account_signal.fraudulent_website_ready` still identifies the individual result. December directs handlers to verify signatures and use each thin event’s `related_object.id` for the corresponding resource. It no longer explicitly says `data` is always empty. For the website-only request, completion clears `pending_signals` and puts the result and signal ID in `evaluated_signals.fraudulent_website`. Retrieval does not rerun the assessment. The documented retrieval window rises from 90 to 180 days from each resource’s creation (November lines 61–70 and 95–121, December lines 95–106 and 133–165).

Both captures reserve test URLs for sandbox simulations and describe real evaluations in live mode. December shows the direct-data test, omits the existing-account test examples and cautions that mocks cannot establish live timing or website content. December also omits November’s closing link to Radar actions for connected accounts. These changes do not establish removal of the earlier testing or response options, a changed webhook payload, a required upgrade or an actual rollout date (November lines 132–214, December lines 167–218).

Approved in the independent source review.

## S4265 · Merchant delinquency risk

`wiki/stripe-index.md` → `wiki/concepts/stripe-signals.md` → `wiki/sources/source-stripe-radar-account-risk-signals.md` → `raw/stripe-radar-merchant-delinquency-risk-2026-12-29.md`

**For “Merchant delinquency risk”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows Connect platforms how to fetch a specific merchant delinquency signal or list the latest assessment for a connected account. Platforms can request early access by email. A request does not establish entitlement. The signal predicts whether a negative balance might last more than 90 days. That duration describes the balance condition, and the guide gives no signal retention period (lines 7–25 and 103–150). The result includes `risk_level` (`highest`, `elevated`, `normal` or `low`) and explanatory indicators. Radar Plus and Pro also include a 0–100 `probability` score (lines 27–58). Verify webhook signatures before processing `v2.signals.account_signal.merchant_delinquency_ready`. This thin event always has `data` set to `{}`. Fetch the notified signal using `related_object.id`. For the latest assessment, the list example uses `account_details[account]` and `type[0]=merchant_delinquency`. Listing defaults to the most recent signal per requested type. Both examples use `2026-12-16.preview` (lines 60–150). In a sandbox only, append one test suffix at a time to the connected account’s `business_profile.name`. Stripe creates the simulated signal and sends the webhook without waiting for a real evaluation. After receiving a signal, the platform can choose a Radar action for the connected account (lines 152–177).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Merchant delinquency risk”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 told Connect platforms to listen for `v2.signals.account_signal.merchant_delinquency_ready` when a delinquency signal was evaluated and linked to `2026-07-29.preview` for the latest connected-account assessment. It left the event body and retrieval parameters unspecified (November lines 23–25 and 60–66). December 29, 2026 links to `api-version=preview` and tells platforms to verify signatures before processing the thin event, whose `data` is always `{}`. Use `related_object.id` to fetch the exact signal that triggered the notification. For the latest assessment, the list example supplies `account_details[account]` and `type[0]=merchant_delinquency`. The default is the most recent signal per requested type. Fetch and list examples use `2026-12-16.preview` (December lines 23–25 and 60–150). December also adds sandbox-only testing through `business_profile.name`, with one active suffix per account. Stripe creates the simulated signal and sends the webhook (November lines 60–66, December lines 152–173). Both guides retain email requests for early access, the prediction of a negative balance lasting more than 90 days, four risk levels, 15 indicators and the 0–100 probability score on Radar Plus and Pro (both lines 7–58). The added instructions distinguish the notified signal from the latest assessment without establishing a payload change, a new listing default, a required upgrade or live availability.

Approved in the independent source review.

## S4301 · Connect report

`wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-report-types-connect.md` → `raw/stripe-reports-report-types-connect-2026-12-29.md`

**For “Connect report”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Connect report reference tells Connect platforms how to retrieve financial reports for one or more connected accounts. The API defaults to platform activity, so platforms must select a Connect-specific report type for connected-account data. The Dashboard uses a report setting. The reference lists version-specific parameters and CSV columns for balances, payouts, fees, negative balances and tax transactions (L9–60). For itemized date-ranged payout reconciliation versions 1–7 and failed payouts versions 1–2, use `interval_start <= payout_balance_transaction.available_on < interval_end`, subject to other report eligibility conditions. The effective time comes from the payout balance transaction, independently of the itemized transaction’s availability. Where supported, `timezone` changes display only and defaults to UTC. The timestamp neither predicts bank arrival nor confirms receipt (L976–978, L1012, L1048, L1118–1122, L1257–1259, L1328–1332, L1417–1421, L1491–1493, L1563–1567). Single-payout itemized versions 1–4 require `connected_account` and `payout` and select by ID. Ending balance reconciliation itemized version 4 requires only `interval_end` and describes the associated automatic payout when present (L35–39, L45, L787, L823, L859, L908–912, L1181–1185). Other activity and earlier ending balance schemas retain expected-arrival wording (L68, L113, L182–183, L371, L441–442, L610, L655, L725–726). Date-ranged version 7 offers optional `terminal_location_id` and `terminal_reader_id` when the payment was created with a Terminal reader (L1559, L1633–1634).

PASS · Pass. December L9–60 establishes platform scope, account selection and version-specific inputs. L787, L823, L859 and L908–912 support payout ID selection. L976–978, L1012, L1048, L1118–1122, L1257–1259, L1328–1332, L1417–1421, L1491–1493 and L1563–1567 establish the qualified interval, balance-impact timestamp and display rules. L1181–1185 supports the ending balance exception. L1633–1634 confirms both optional Terminal identifiers and their condition.

**What changed from November 7 to December 29 in “Connect report”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described automatic payout effective time as expected bank arrival and balance deduction in connected-account itemized single-payout reconciliation versions 1–4, date-ranged reconciliation versions 1–7, failed payouts versions 1–2 and ending balance reconciliation version 4 (L787, L823, L859, L908–909, L976, L1012, L1048, L1118–1119, L1181–1182, L1257, L1328–1329, L1417–1418, L1491, L1563–1564). On December 29, 2026, the same rows define the effective time using the payout balance transaction’s `available_on`, separate from the itemized transaction’s `available_on`, and exclude expected arrival and proof of bank receipt. Connect platforms should apply `interval_start <= payout_balance_transaction.available_on < interval_end` alongside other eligibility conditions for the date-ranged and failed-payout versions. Supported `timezone` settings format output without changing API interval timestamps. Single-payout reports still require `connected_account` and `payout` and select by ID. Ending balance version 4 still requires only `interval_end` and gives the associated payout time when present (December L35–51, L787, L823, L859, L908–909, L976, L1012, L1048, L1118–1119, L1181–1182, L1257, L1328–1329, L1417–1418, L1491, L1563–1564). Activity and earlier ending balance rows retain the earlier wording (December L68, L113, L182–183, L371, L441–442, L610, L655, L725–726). Date-ranged version 7 newly lists optional `terminal_location_id` and `terminal_reader_id` for payments created with a Terminal reader (November L1628–1635, December L1628–1637). The run parameters stayed the same (both dates L13–60). This documents a revised interpretation and additional CSV options without establishing when service behavior changed.

PASS · Pass. Both captures at L787, L823, L859, L908–909, L976, L1012, L1048, L1118–1119, L1181–1182, L1257, L1328–1329, L1417–1418, L1491 and L1563–1564 support the revised timing interpretation and selection distinctions. December L68, L113, L182–183, L371, L441–442, L610, L655 and L725–726 retain the earlier wording. November L1628–1635 and December L1628–1637 confirm the version 7 additions. Both dates L13–60 show unchanged run parameters. The evidence establishes documentation changes only.

## S4386 · Set a Stripe API version

`wiki/stripe-index.md` → `wiki/concepts/stripe-api-operations.md` → `wiki/sources/source-stripe-api-versioning.md` → `raw/stripe-sdks-set-version-2026-12-29.md`

**For “Set a Stripe API version”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide lets developers select a sandbox’s default API version at creation or change it later independently of the live account. Without a selection, copied settings inherit the live default during setup and blank sandboxes use the latest version. The first API request establishes the ordinary account default. Requests without `Stripe-Version` use that default, while retrieved events reflect the default when the event occurred (lines 9–13). Ruby v9+, Python v6+, PHP v11+ and Node.js v12+ default to the release-time API version and earlier releases use the account default. All four support per-request overrides. Ruby documents client-level selection, Python a global setting and Node.js an initialization option. PHP calls its constructor setting global but shows only one client. Ruby, Python and PHP return response objects in the overridden version (lines 19–103, 111–132). Java, Go and .NET cannot target another version with the installed SDK. Missing required parameters in SDK types can cause failures. TypeScript types reflect the Node.js release-time version (lines 15, 105–109, 134–157). Developers can explicitly select a version with `Stripe-Version` in cURL or `--stripe-version` in the CLI. Before upgrading the account default, review the changelog and existing request versions (lines 159–175).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Set a Stripe API version”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described choosing a sandbox default at creation and inheriting the live default when copying settings (lines 11–13). On December 29, 2026, it explicitly documented changing the sandbox default afterward without affecting live settings. If developers make no selection, copied sandboxes inherit the live default during setup and blank sandboxes use the latest version (line 11). November named `Stripe.api_version` and `\Stripe\Stripe::setApiVersion()` as global setters while showing client constructors (lines 23–50, 82–106). December specifies Ruby `stripe_version` per client or request and shows the request option after an empty parameters argument. PHP now directs developers to the constructor’s `stripe_version` option but still calls it global, leaving cross-client scope unproven (lines 21–47, 79–103). The TypeScript example replaced a publishable-key placeholder with a secret key from `STRIPE_SECRET_KEY`. Examples advanced from `2026-10-28.endive` to `2026-12-16.endive` (November lines 141–147, 162–174, December lines 138–144, 159–171). Both captures keep Java, Go and .NET fixed to the SDK release-time version and warn of failures from incompatible types (November lines 17, 110–112, 152–160, December lines 15, 107–109, 149–157). The edits establish neither a service rollout nor removal of older setters, a mandatory example version or an automatic account upgrade.

Approved in the independent source review.

## S4516 · Design patterns for Stripe Apps

`wiki/stripe-index.md` → `wiki/concepts/stripe-apps-ui.md` → `wiki/sources/source-stripe-stripe-apps-patterns.md` → `raw/stripe-stripe-apps-patterns-2026-12-29.md`

**For “Design patterns for Stripe Apps”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide directs Stripe Apps developers to offer sign-in from the app’s settings page when the app has neither a drawer nor a full-page view. For a drawer or full-page app, it points to `SignInView` for sign-in or sign-up (L33–37). It identifies `OnboardingView` for required setup after installation and `SettingsView` for the settings page (L17–18). Most patterns apply across placements, with individual guides explaining drawer and full-page differences (L20).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Design patterns for Stripe Apps”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe recommended sign-in or sign-up as the first onboarding step and directed developers of back-end-only apps to build onboarding in Stripe settings (L20–22). On December 29, 2026, the overview gives developers a view-based criterion for settings sign-in. Use the app’s settings page when it has neither a drawer nor a full-page view. For drawer and full-page apps, it names `SignInView` for sign-in or sign-up (L33–37). The new placement section also identifies the views for settings and required post-install setup (L11–20). Both captures describe `Chip` for table filtering, but December omits November’s reference to `Select` for chart views (November 7 L16, December 29 L29). These edits clarify pattern selection without establishing a change in app eligibility or removal of chart controls.

Approved in the independent source review.

## S4594 · Automatically collect tax on invoices

`wiki/stripe-index.md` → `raw/stripe-tax-invoicing-2026-12-29.md`

**For “Automatically collect tax on invoices”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows businesses using Stripe Tax how to calculate sales tax, VAT and GST per line on one-off and subscription-generated invoices at the published rate when the invoice is finalized (lines 9–17). Supply the customer’s location. Outside the US, provide at least the country. US addresses require a five-digit postal code and Canadian addresses require a province or postal code (lines 19–25). For a customer-configured Account v2, request `automatic_indirect_tax`. An unresolved address leaves the capability `restricted`. Both Accounts v2 location examples, using a physical address or an IP address, show `2026-12-16.preview` (lines 35–88, specifically 42 and 78). For Customer v1, set `tax.validate_location=immediately` at creation and optionally expand `tax` to check the result. This flow also shows an IP-address alternative (lines 90–146). Configure inclusive or exclusive tax behavior or use a configured default. An omitted product tax code uses the preset. To change the tax behavior of a Price already set to inclusive or exclusive, create a replacement Price with the desired behavior and archive the old one (lines 148–174). Without an active registration in the customer’s jurisdiction, the calculation returns zero tax (line 187). The Dashboard default covers new Dashboard invoices. For an existing invoice, edit it to create a draft, remove any applied manual rates, enable automatic collection and save (lines 189–204). The API examples use `customer_account` for Accounts v2 or `customer` for Customer v1 on invoice item and invoice creation, with `automatic_tax[enabled]=true` on invoice creation or update. These invoice API examples show no version header (lines 206–262). With automatic tax, Stripe-generated PDFs show tax in both currencies when the filing currency differs and converted tax is positive. They omit the filing-currency taxable amount and exchange rate. Stripe’s rate can differ from the prescribed rate, so check local requirements with a tax advisor (lines 264–272).

Approved in the independent raw coverage review.

**What changed from November 7 to December 29 in “Automatically collect tax on invoices”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide already documented Accounts v2 customer location setup, but its invoice API examples covered only Customer v1 using `customer` (lines 35–88 and 206–234). On December 29, 2026, it added Accounts v2 examples using `customer_account` to create an invoice item and invoice, and retained the Customer v1 examples using `customer`. Both show `automatic_tax[enabled]=true` on invoice creation and update (lines 206–262). The Accounts v2 address and IP-address examples changed their Stripe-Version headers from `2026-10-28.preview` to `2026-12-16.preview` (lines 42 and 78 in both captures). Readers now have an explicit invoice example for each customer model. The edits do not establish a rollout, a required migration or a preview-version requirement for the invoice calls. The finalization-time rate and active-registration rules stayed the same (lines 17 and 187 in both captures).

Approved in the independent raw coverage review.

## S4621 · Collect taxes for recurring payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-billing-taxes-collect.md` → `raw/stripe-tax-subscriptions-2026-12-29.md`

**For “Collect taxes for recurring payments”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows merchants setting up Stripe Tax and Billing for the first time how to preview tax and create an automatic-tax subscription. Existing subscription updates have a separate guide. Merchants must register with each applicable government and add the registration to Stripe. Collection requires an active registration. Without registration in the customer’s jurisdiction, Stripe calculates and collects no tax and returns no error. (L9–16, L64–80, L121–123)

The server previews an invoice using IP location only as an initial estimate, then uses address or shipping details. The client collects details through Elements without an Intent and must await `elements.submit()` before proceeding. A valid tax location is required. The Accounts v2 creation example on `2025-11-17.preview` requests the customer’s `automatic_indirect_tax` capability. Check the response for `configuration.customer.automatic_indirect_tax.status=restricted` with address validation details, which indicates an invalid location that blocks automatic-tax subscription creation. Account updates use `configuration.customer.automatic_indirect_tax.validate_location=immediately` on the same preview. Customer v1 creation and updates use `tax.validate_location=immediately`. Failed immediate validation returns `customer_tax_location_invalid`. Address updates can change future totals on other automatic-tax subscriptions. (L83–117, L125–190, L209–328)

The server sets `automatic_tax.enabled=true` using `customer_account` in the `2025-04-30.preview` subscription example or `customer` for Customer v1. With a default payment method, check `latest_invoice.status` for automatic first-invoice payment. To use newly collected details, set `payment_behavior=default_incomplete` at creation and confirm the PaymentIntent on the client with `stripe.confirmPayment()`. Protect the client secret with TLS, never store or log it and share it only with the customer. The examples establish no payment outcome. (L190–205, L330–363)

Refunding an invoice payment automatically reduces tax liability. Preview line-item credits first and use the preview’s `total` for a manual refund. Reference an existing refund by ID without `refund_amount`. On `invoice.finalization_failed` with `automatic_tax.status=requires_location_inputs`, ask the customer to correct their address because Stripe cannot calculate tax, finalize the invoice or collect payment. (L371–449, L452–458)

Approved in the independent source review.

**What changed from November 7 to December 29 in “Collect taxes for recurring payments”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

November 7, 2026 showed first-time Stripe Tax and Billing integrations using Customer v1, `tax.validate_location=immediately` and `customer` on subscription creation (L20–42, L187–249). December 29, 2026 keeps that route and adds an Accounts v2 alternative. The merchant’s server uses `2025-11-17.preview` in the Account examples. On creation it requests `configuration.customer.capabilities.automatic_indirect_tax.requested=true` and checks the response. An invalid address yields `configuration.customer.automatic_indirect_tax.status=restricted` with validation details and blocks automatic-tax subscription creation. On update the server sets `configuration.customer.automatic_indirect_tax.validate_location=immediately`, with `customer_tax_location_invalid` on failure. The separate subscription example uses `customer_account` and `automatic_tax.enabled=true` on `2025-04-30.preview`. These examples document a second integration path without establishing a rollout date, account eligibility or a required migration. (December L20–64, L209–363)

Both dates retain active registration for collection, the requirement to await `elements.submit()` and the distinction between automatic first-invoice payment with a default method and `payment_behavior=default_incomplete` plus client confirmation for newly collected details. Both instruct merchants to request a corrected address when `invoice.finalization_failed` carries `automatic_tax.status=requires_location_inputs`, which blocks tax calculation, finalization and payment collection. (November L46–58, L101, L147, L245–249, L341, December L68–80, L123, L169, L359–363, L456)

December adds `amount=1000` to the full-invoice automatic Credit Note example alongside `refund_amount=1000`. The edit does not establish a new API requirement. Both guides still require a preview before line-item refunds and direct merchants to omit `refund_amount` when referencing an existing refund. The revised preview link fragments and webhook definition leave the operational instructions intact. (November L65–95, L267–295, L324, L339–341, December L87–117, L381–410, L439, L454–456)

Approved in the independent source review.

## S4626 · Update existing subscriptions

`wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-billing-taxes-migration.md` → `raw/stripe-tax-subscriptions-update-2026-12-29.md`

**For “Update existing subscriptions”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide explains how businesses can update existing subscriptions to calculate tax on future invoices. Activate Stripe Tax first using the separate setup guide linked on line 15. The Dashboard migration tool is live-mode only and excludes sandboxes, test subscriptions and legacy test mode for existing users. For sandbox testing, edit each subscription and turn on **Collect tax automatically**. Automated migration requires active subscriptions without automatic tax, configured price tax behavior and sufficient address information or eligible inference. Manually update subscriptions with schedules and subscriptions using destination charges or separate charges and transfers. Stripe removes manual rates and applies automated changes without proration at the next billing cycle (lines 11–48). Including subscriptions without billing addresses is optional and enabled by default. Inference requires an active customer portal allowing address updates, a first-party email match and missing or empty higher-priority sources. It cannot replace an invalid or incomplete nonempty address and applies only when otherwise no tax would be collected (lines 24–25, 230–258). For Accounts v2, the `2026-12-16.preview` retrieval example requests `include[0]=configuration.customer` because the default response omits that configuration. Read the computed location from `configuration.customer.automatic_indirect_tax.location`. Check capability readiness separately at `configuration.customer.capabilities.automatic_indirect_tax.status`. `active` supports automatic tax. Wait on `pending`, review `status_details` and `requirements` on `restricted` for possible address or registration action, and inspect `status_details` on `unsupported`. For Customer v1, expand `tax` and inspect `tax.automatic_tax`. A recognized `not_collecting` location yields no assessment without an active registration there (lines 82–155, 157–226). For manual API migration, enable `automatic_tax.enabled=true`. When clearing existing subscription and item rates, set `proration_behavior=none`. Remove schedule overrides disabling automatic tax, enable it in the schedule defaults and pass all current and future phases (lines 315–349, 372–396). Create a preview invoice for each subscription. `complete` confirms tax assessment without proving payment. For `requires_location_inputs`, collect more information and update v1 `customer.address` or the v2 account’s identity or customer configuration address. Eligible inference might resolve the failure. Retry `failed` or contact Stripe support (lines 459–471).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Update existing subscriptions”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, the guide told businesses migrating existing subscriptions to retrieve a Customer with `tax` expanded and correct `customer.address` when an invoice preview returned `requires_location_inputs` (lines 82–150, 386–396). On December 29, 2026, it retains that Customer v1 path and adds Accounts v2 examples using `2026-12-16.preview`. Request `include[0]=configuration.customer` because the default response omits that configuration. The account’s computed location appears in `configuration.customer.automatic_indirect_tax.location`. Check `configuration.customer.capabilities.automatic_indirect_tax.status` separately for automatic tax readiness. `active` supports automatic tax, `pending` calls for waiting, `restricted` calls for reviewing `status_details` and `requirements` for possible address or registration action, and `unsupported` calls for checking `status_details`. For missing preview location inputs, collect more information and update the v2 account’s identity or customer configuration address (December lines 82–155, 157–226, 459–471). Both dates require prior Stripe Tax activation, limit automated migration to live mode and direct businesses to edit individual subscriptions for sandbox testing. Both permit inference only when higher-priority sources are missing or empty and otherwise no tax would be collected, with a first-party email match and an active customer portal allowing address updates (November lines 15–43, 157–166 and December lines 15–41, 232–241). December changes **Calculate tax automatically** to **Collect tax automatically** for sandbox and no-rate instructions, while retaining the earlier wording for existing rates (November lines 17, 248, 266 and December lines 17, 323, 341). The Ruby example now gives the next phase an explicit one-month duration instead of `iterations: 1`. Scheduling remains API-only (November lines 324–328, 377 and December lines 399–403, 452). These edits document account-specific instructions and revised examples without establishing a service rollout, Customer v1 retirement, a universal Dashboard rename or a required one-month phase.

Approved in the independent source review.

## S4643 · Product tax codes

`wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-tax-codes.md` → `raw/stripe-tax-tax-codes-2026-12-29.md`

**For “Product tax codes”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 catalog lets sellers using Stripe Tax identify product categories for tax calculation. It lists `txcd_50022001` for a membership fee, typically covering a fixed period, that grants customers future discounts on taxable goods sold by the membership seller. The fee is a service with an optional performance location, listed as supported since November 1, 2026 (L7–15, L723). Sellers can assign a product code directly or set a Tax Settings preset for products without their own code. Neither Product `tax_code` nor Tax Settings `defaults.tax_code` accepts codes requiring `performance_location` (L19–33). Verify the exact code and category against the catalog or Tax Codes API, allowing for codes documented only in a preview. Use a General category if no specific code fits (L17, L35–47). Stripe calculates tax only where the seller has an active tax registration and returns zero tax without registration in the customer’s location (L15).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Product tax codes”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

The November 7, 2026 catalog moved directly from sport instruction fees to cash donations (L722–723). The December 29, 2026 catalog adds `txcd_50022001` for sellers charging membership fees that grant customers future discounts on taxable goods sold by that same seller. It lists the fee as a service with an optional performance location (L722–724). Sellers now have a specific documented category for that arrangement. The stated support date of November 1, 2026 predates the November capture, so the edit does not establish a December rollout or first acceptance date. The clothing and school uniforms example moved unchanged from November L17 to December L9. Both captures retain the product-level override of the preset and prohibit codes requiring `performance_location` on Product `tax_code` and Tax Settings `defaults.tax_code` (both L19–33).

Approved in the independent source review.

## S4661 · Example applications

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-example-applications.md` → `raw/stripe-terminal-example-applications-2026-12-29.md`

**For “Example applications”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide shows developers how to test a JavaScript, iOS, Android or React Native Terminal point-of-sale app without physical reader hardware. It points API-only server-driven users to a separate quickstart (L7–14, L24–93, L129). Create or select a Dashboard sandbox and configure the Sinatra backend with its secret key. Keep the key exclusively on the backend, which can run locally or on Render with a free account. Use that key for connection tokens and the same sandbox and account context for `PaymentIntent` objects and any persisted readers or locations. An SDK-simulated reader needs no persisted reader record (L18–22). React Native uses the project’s Expo CLI. Select **Use simulator** in JavaScript or **Simulated** in the other apps. Enable a simulated location in Xcode when using the iOS Simulator (L78–93, L99–122). The event log shows the app creating a `PaymentIntent`, the simulated reader receiving a card and the app and backend finalizing the payment. Separate authorization and capture permit optional reconciliation, and automatic capture is also an option (L133–139).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Example applications”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, developers were directed to the Sinatra backend README and could run it locally or deploy it to Render with a free account (L18). December 29, 2026 retains both options and explicitly directs developers to create or select a sandbox, keep its secret key exclusively on the backend, use it for connection tokens and create `PaymentIntent` objects and any persisted readers or locations in the same sandbox and account context. An SDK-simulated reader needs no persisted reader record (L18–22). React Native developers can omit the November global Expo CLI installation because the example uses its own dependency through `npx expo`. The launch commands remain unchanged (November L74–95, December L78–93). November described **Create payment** as SDK payment method collection. December says the app creates a `PaymentIntent` first. The simulated reader still receives a card next, and the app and backend finalize the payment. Separate authorization and capture remain optional, and automatic capture remains available (November L135–141, December L133–139). These edits clarify example setup and event order without establishing a new SDK release, capture default or live payment outcome.

Approved in the independent source review.

## S4669 · Submit your app

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-apps-on-devices.md` → `wiki/sources/source-stripe-terminal-apps-on-devices-submit.md` → `raw/stripe-terminal-features-apps-on-devices-submit-2026-12-29.md`

**For “Submit your app”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide directs Android app developers to enable Apps on Devices for their account before upload or submission if they haven’t already. Check the review guidelines and confirm the APK is a release build, not a debug build, within the linked size limit. The submission guide gives no numeric limit (lines 9–14). Once you finalize the app, you must submit it to Stripe. In **Terminal → Software → Create app**, enter the app and package names, choose compatible devices, upload the APK, add reviewer instructions if review is required, enter one or more email addresses and select **Submit for review** (lines 16–30). Monitor results by email, Dashboard or webhook. Approval permits deployment as a separate step. Rejection requires you to fix the problem and resubmit (lines 32–44).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Submit your app”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

December 29, 2026 explicitly tells developers to enable Apps on Devices for their account before uploading or submitting if needed, verify guideline compliance and check that the APK is a release build within the linked size limit (lines 9–14). November 7, 2026 began with mandatory submission after finalizing the app and gave guideline advice for apps requiring review (lines 9–11). Both versions retain Dashboard upload, reviewer instructions only when review is required, and monitoring by email, Dashboard or webhook. Approval permits deployment and rejection requires correction and resubmission (November 7, lines 13–38, December 29, lines 16–40). The next-step link now directs readers to Dashboard deployment instead of API deployment (November 7, line 42, December 29, line 44). These edits clarify preparation and navigation without establishing when Stripe began enforcing the checks or whether API access changed.

Approved in the independent source review.

## S4745 · Accept in-person payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-quickstart.md` → `raw/stripe-terminal-quickstart-2026-12-29.md`

**For “Accept in-person payments”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 Stripe Terminal quickstart shows developers how to test in-person payments in their own POS application without physical hardware. Assign a Location at reader registration. For server-driven testing, retain the reader and server-created PaymentIntent IDs, request processing, simulate card presentment separately and retrieve the Intent because the reader’s expanded status can be stale. Capture `requires_capture`, treat `succeeded` as complete and obtain another payment method for `requires_payment_method`, checking `last_payment_error` for decline details (L9–11, L181–225, L1471–1492). SDK integrations need an authenticated ConnectionToken endpoint that issues tokens only to trusted clients. Scope Connect tokens to the relevant connected accounts. Token `location` restricts access only to internet-connected readers and does not restrict Bluetooth discovery (L406–408, L1397–1403, November 7, 2026 Terminal Connection Token object L21–22). JavaScript uses separate collection and processing calls. Native iOS and Android create and process the Intent through the SDK. React Native retrieves the server-created Intent by client secret before combined processing. Send the ID for backend capture only when `requires_capture`, checking and adjusting `application_fee_amount` if needed for connected accounts before manual capture (L434–458, L718–734, L999–1015, L1283–1307). The guide specifies iOS 16 or later and illustrates Android SDK 6.2.0. Android and React Native check coarse location on Android 12 or later and fine location on Android 11 or earlier, although native snippets retain mixed checks (L645–656, L934–973, L1218–1221, L3773–3780). Physical hardware changes server-driven registration or SDK discovery. The guide lists US P630 and UX700 general availability and US and Canadian V660p and M425 public preview. Additional previews vary by market and model. Verifone ordering and preview participation require Sales contact. Simulation establishes no live eligibility or payment outcome (L9–17).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Accept in-person payments”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described simulated card presentment as successfully confirming the PaymentIntent and said it could then be captured. On December 29, 2026, the server-driven guide tells developers to retrieve the Intent separately because the expanded reader response may be stale. Capture only `requires_capture`, recognize `succeeded` as complete and obtain another method for `requires_payment_method`, consulting `last_payment_error`. The Node.js sample now returns the reader and freshly retrieved Intent and marks processing errors HTTP 500 (November L199–205, L1367–1430, December L215–221, L1424–1492). December aligns iOS initialization with the existing Swift `Terminal.initWithTokenProvider` example, replacing the prose’s `setTokenProvider` while retaining the once-only call before `Terminal.shared`. Android examples advance from 6.0.0 to 6.2.0 and add `LocaleConfig`. Android and React Native guidance changes from fine location throughout to coarse on Android 12 or later and fine on Android 11 or earlier, though native snippets still mix checks (November L656, L870–918, L1135, L3350, December L704, L934–985, L1218–1221, L3773–3780). React Native replaces the prose’s split calls and the sample’s direct client-secret processing with `retrievePaymentIntent` followed by `processPaymentIntent` on the returned object. Its provider now explicitly requires `localeConfig` alongside `tokenProvider`, and capture sends the actual Intent ID. Despite broad success wording, manual capture remains conditional on `requires_capture`, with connected-account fee inspection and adjustment if needed before capture. JavaScript retains separate calls (November L412–426, L1175–1179, L1207–1221, L3150–3155, L3227–3240, December L444–458, L1261–1265, L1293–1307, L2994–2999, L3085–3105). Both guides retain trusted-client and Connect account scoping instructions. Token Location restrictions apply only to internet-connected readers and leave Bluetooth discovery unaffected (November quickstart L376, December quickstart L408, November 7 Terminal Connection Token object L21–22). Japanese Location data, JPY and `card_present` replace placeholders. The edits do not establish new universal defaults, mandatory SDK upgrades or live availability. Both captures list US P630 and UX700 general availability, US and Canadian V660p and M425 public preview and mandatory Sales contact for Verifone orders or preview participation (November L13–17, L1242–1282, L1347–1364, December L13–17, L1328–1353, L1404–1421).

Approved in the independent source review.

## S4863 · Upgrade your integration

`wiki/stripe-index.md` → `wiki/concepts/stripe-api-operations.md` → `wiki/sources/source-stripe-api-versioning.md` → `raw/stripe-upgrades-2026-12-29.md`

**For “Upgrade your integration”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 guide helps developers upgrade Stripe API requests and event handling. Check Workbench and the changelog, specify the target in code and adapt responses. API calls can be tested with `Stripe-Version` in live mode or a sandbox. Java, Go and .NET use fixed release-time versions. Ruby v9+, Python v6+, PHP v11+ and Node.js v12+ default to release-time versions, earlier releases use the account default, and all four document per-request overrides (lines 13–163, 179–183). Existing thin destinations need no version changes. New integrations without destinations can create thin destinations directly. Stripe recommends migrating snapshots unless event-time state or changed fields without another API call are needed. Verify thin equivalents first. Related-object fetches use the SDK’s API version and return latest state (lines 185–197). Migration requires endpoint code access, destination creation permission, a sandbox, monitoring, signature verification and Stripe-only IP filtering. Use a restricted key with destination `Write` and relevant resource `Read` access. Complete the migration in a sandbox before live mode (lines 199–209). Deploy a separate route and signing secret, enable the initially disabled thin destination and compare logs without thin writes for at least 24–48 hours. After clean testing, overlap writes for a few hours to at most a day. Deduplicate using the snapshot ID shared through `snapshot_event` when present, otherwise the thin event ID. Save the key before processing and remove it on failure before returning an error. Disable thin writes if problems appear. Disable snapshot delivery once reliable and retain the old code through a successful full cycle of the slowest event before cleanup (lines 211–213, 277–342, 458–548). Retained snapshot versions are independent of the SDK and set only at creation. Test a replacement before deletion. For snapshot webhook upgrades, initially acknowledge ignored new deliveries with `200`, then process new deliveries and consider `400` for old deliveries to allow rollback retries. Disabling the old endpoint after success stops those retries (lines 550–605).

Approved in the independent source review.

**What changed from November 7 to December 29 in “Upgrade your integration”? Distinguish the earlier and current wording, and explain the practical impact or what the edit does not establish.**

On November 7, 2026, Stripe described thin payloads as unversioned and focused on replacing snapshot destinations and switching webhook versions with rollback support (lines 186–241). On December 29, 2026, Stripe recommended thin destinations for new setups and migration for existing snapshots unless the integration needs event-time object state or changed fields without another call. Existing thin destinations need no upgrade. Developers must check event equivalents because thin handlers fetch the latest related object using the SDK’s API version (lines 185–197). December adds a full sandbox rehearsal before live migration, restricted-key permissions, separate signed delivery, at least 24–48 hours of shadow testing without thin writes, then a few hours to at most a day of overlapping writes. Both handlers deduplicate using the snapshot ID when available. Remove a saved key on processing failure before returning an error so retries can proceed. Keep snapshot code through a successful full cycle of the slowest event after reliable thin processing allows snapshot delivery to be disabled (lines 199–213, 277–342, 458–548). The creation-only snapshot version and staged webhook rollback remain. December adds the Dashboard option to create the replacement disabled (November lines 188–204, 211–241, December lines 550–605). November named global Ruby and PHP setters despite client examples. December specifies Ruby client or request scope and separates request options from parameters. PHP now names the constructor option but still calls it global, leaving cross-client scope unresolved. TypeScript changes from a publishable-key placeholder to an environment secret. Example versions change from `2026-10-28.endive` to `2026-12-16.endive` (November lines 25–54, 84–110, 141–151, 166–178, December lines 25–53, 83–109, 140–151, 165–177). The edits do not establish automatic account upgrades, removal of older setters, universal thin-event coverage or a snapshot shutdown.

Approved in the independent source review.

## S2388 · Adds the ability to specify the intended submission method for Disputes

`wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes.md` → `raw/stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes-2026-12-29.md`

**For “Adds the ability to specify the intended submission method for Disputes”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe release note for `2026-10-28.endive`, captured December 29, 2026, documents `intended_submission_method` as a `Dispute` property and an update parameter. With Smart Disputes access, set `manual` to submit evidence yourself or `prefer_manual` to have Smart Disputes respond only if you provide no evidence. With `prefer_smart_disputes` or `smart_disputes`, Smart Disputes submits if it detects Stripe evidence. Only `prefer_smart_disputes` calls for you to submit manually otherwise. Accounts without access receive `null` (lines 2, 9–18, 26–30). To use this API version, upgrade to the corresponding SDK or include `Stripe-Version: 2026-10-28.endive` in direct requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable (lines 76–83).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds the ability to specify the intended submission method for Disputes” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The October 28, 2026 Stripe release note for `2026-10-28.endive`, captured December 29, 2026, gives `smart_disputes` no manual fallback. For an account with Smart Disputes access, that setting calls for Smart Disputes to submit only if it detects Stripe evidence, and you do not submit manually. If you want to submit evidence yourself when Stripe evidence is absent, set `intended_submission_method` to `prefer_smart_disputes` when updating the dispute. Without Smart Disputes access, the property is `null`. The intended method alone does not establish that a response was submitted (lines 2, 9, 15–18, 22, 26–30).

Approved in the independent source review.

## S2389 · Adds payment intent data configuration when updating Checkout Sessions

`wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-adds-payment-intent-data-configuration-when-updating-checkout-sessions.md` → `raw/stripe-changelog-endive-2026-10-28-adds-payment-intent-data-configuration-when-updating-checkout-sessions-2026-12-29.md`

**For “Adds payment intent data configuration when updating Checkout Sessions”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 release `2026-10-28.endive` documents adding `payment_intent_data` to `Checkout.Session#update`. Checkout integrations using Elements can pass it after Session creation and before payment confirmation only while the Session is active with `mode=payment` and `ui_mode=elements` (lines 9, 17 and 25). The integration can set `description`, `metadata`, `setup_future_usage`, `statement_descriptor` and `statement_descriptor_suffix`. Stripe applies these values when creating the PaymentIntent at confirmation and omits them from the Session response. For `setup_future_usage`, the client must wrap the update in `runServerUpdate` and await it before proceeding (lines 11–13). To target this release, use the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-10-28.endive` (lines 73–78).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds payment intent data configuration when updating Checkout Sessions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under `2026-10-28.endive` (October 28, 2026), an Elements integration changing `payment_intent_data.setup_future_usage` on an active Checkout Session with `mode=payment` and `ui_mode=elements` must wrap the Session update in `runServerUpdate` on the client and await it before continuing payment. This keeps the payment method list and terms synchronized (lines 9, 13, 17 and 25). Make the update before confirmation. The Session response does not return the configured values, so do not use that response to verify them. Stripe applies them when it creates the PaymentIntent at confirmation time (lines 9–11).

Approved in the independent source review.

## S2390 · Adds alternative requirements to the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-alternative-requirements-accounts-v2-api.md` → `raw/stripe-changelog-endive-2026-10-28-alternative-requirements-accounts-v2-api-2026-12-29.md`

**For “Adds alternative requirements to the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 release (`2026-10-28.endive`) documents how Accounts v2 integrators can offer account holders alternative onboarding paths. Check `requirements.alternatives` and `future_requirements.alternatives` on the returned Account for options available to that Account. To satisfy the listed `original_entries` through an alternative, provide every entry in one option. A shared entry only needs to be supplied once (lines 9–11, 46–54). Use the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 108–115).

PASS · Pass. Raw lines 9–11, 48–54 and 62 support the two Account fields, the integrator’s role, account-specific onboarding options and the complete-option rule. Lines 108–115 support the version, SDK, webhook and testing guidance. The answer makes no live availability claim.

**What is a consequential limit or exception in “Adds alternative requirements to the Accounts v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under the October 28, 2026 Accounts v2 release (`2026-10-28.endive`), an integrator cannot satisfy an account holder’s original requirement by combining incomplete options. Provide the original requirement to Stripe or supply every entry in any one option within an alternative available for that Account. An entry shared with `original_entries` only needs to be supplied once. Until either path is complete, the original requirement and its capability restrictions remain in `requirements.entries` (lines 11–13, 46–54, 62).

PASS · Pass. Raw lines 11–13 and 46–54 establish that mixing incomplete options is insufficient, shared entries need only be supplied once, and the original requirement and its capability restrictions remain in requirements.entries until the original is provided or an available alternative is completed.

## S2391 · Adds support for specifying card-on-file usage when saving or charging cards

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-card-on-file-usage-indicators-support.md` → `raw/stripe-changelog-endive-2026-10-28-card-on-file-usage-indicators-support-2026-12-29.md`

**For “Adds support for specifying card-on-file usage when saving or charging cards”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe API release `2026-10-28.endive` documents two card options for businesses storing customers’ cards. Set `payment_method_options.card.setup_credential_usage` when saving a card with a `SetupIntent` or a `PaymentIntent` that sets `setup_future_usage`. Set `payment_method_options.card.stored_credential_usage` when charging a saved card off-session. The resulting `Charge` also returns that usage value. Stripe uses the declarations to support card network compliance and says existing integrations require no changes (lines 9–12, 18–20, 28–30, 94).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for specifying card-on-file usage when saving or charging cards” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Card networks require businesses storing customers’ cards for future transactions to identify intended use, but Stripe’s October 28, 2026 `2026-10-28.endive` release explicitly requires no changes to existing integrations (lines 18–20, 94). To adopt the new card options, check your version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test your integration, including Connect if applicable (lines 92–97). The language-specific instructions give you 72 hours to roll back the Workbench version upgrade (lines 101–108, 112–119, 123–130, 134–141, 145–152, 156–163, 167–174).

Approved in the independent source review.

## S2392 · Adds Connect embedded components for buying Terminal hardware

`wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-connect-embedded-components-ordering-terminal-hardware.md` → `raw/stripe-changelog-endive-2026-10-28-connect-embedded-components-ordering-terminal-hardware-2026-12-29.md`

**For “Adds Connect embedded components for buying Terminal hardware”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 release `2026-10-28.endive` adds `terminal_hardware_shop` and `terminal_hardware_orders` to Account Session creation and object components. Platforms can embed the shop so connected accounts can discover and order hardware directly from Stripe, and embed orders so they can view their history and manage orders. For the shop, the platform must first enable Terminal hardware shop configurations in Dashboard settings, then configure an Account Session and render the component. The December 29, 2026 capture documents the release without establishing live availability for a particular account (lines 2, 9–18, 26, 74–79).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds Connect embedded components for buying Terminal hardware” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-10-28.endive`, the platform must enable Terminal hardware shop configurations in Dashboard settings before configuring an Account Session and rendering the shop for connected accounts. The October 28, 2026 release note attaches this prerequisite specifically to the shop, not to the order-history component (lines 11–18, 26). For the REST upgrade, use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` if using no SDK, upgrade webhook endpoint versions and test the integration including Connect (lines 74–79). The SDK instructions allow rollback for 72 hours after the Workbench upgrade (lines 83–90, 94–101, 105–112, 116–123, 127–134, 138–145, 149–156).

Approved in the independent source review.

## S2393 · Adds subscription pausing to the customer portal

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-pause.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-customer-portal-subscription-pausing.md` → `raw/stripe-changelog-endive-2026-10-28-customer-portal-subscription-pausing-2026-12-29.md`

**For “Adds subscription pausing to the customer portal”, which action or information is documented, who can use it and under what conditions?**

Stripe’s `2026-10-28.endive` release note, captured December 29, 2026, documents how customers can pause subscriptions in the redesigned customer portal. Enable the feature by setting `features.subscription_pause.enabled` to `true` in the portal configuration. You can offer predefined durations through `features.subscription_pause.duration`. To direct a customer to a particular subscription’s pause flow, create a portal session with `flow_data.type` set to `subscription_pause` and supply the subscription ID in `flow_data.subscription_pause.subscription` (lines 2, 9–11, 15, 97).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds subscription pausing to the customer portal” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The `2026-10-28.endive` release note captured December 29, 2026 says existing portal integrations are unaffected. To offer customers subscription pausing in the redesigned portal, explicitly set `features.subscription_pause.enabled` to `true` in the portal configuration. Creating a `subscription_pause` portal session for a subscription directs the customer to the flow and does not confirm a completed pause (lines 2, 9–15). For the REST API upgrade, use the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if applicable (lines 93–100).

Approved in the independent source review.

## S2395 · Adds the Queries and Reports API for querying your Stripe data with SQL

`wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-data-api.md` → `raw/stripe-changelog-endive-2026-10-28-data-api-2026-12-29.md`

**For “Adds the Queries and Reports API for querying your Stripe data with SQL”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 preview documents how developers can use `/v2/data` to discover queryable schemas, run SQL against their Stripe data and run Stripe-defined reports. The release identifies `/v2/data` as the replacement for `/v1/sigma`, `/v1/reporting`, `/v2/data/reporting` and `/v2/reporting` (lines 9–16, 22). Developers should upgrade to the corresponding SDK version or send `Stripe-Version: 2026-10-28.preview` without an SDK, upgrade webhook endpoint versions and test their integration, including Connect if used (lines 158–163). The December 29, 2026 capture establishes the documented preview scope without confirming access for any particular account (lines 2, 13–16, 160).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds the Queries and Reports API for querying your Stripe data with SQL” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe’s `2026-10-28.preview` release, creating a query run or report run starts asynchronous work. Developers should poll the run until completion or listen for `v2.data.query_run.succeeded` for a query or `v2.data.report_run.succeeded` for a report. Both run types also have failure events. After success, download the result file or request rows with `include[]=result.inline` (lines 13–18, 39–40). For developers following the language-specific SDK upgrade instructions, the API version rollback window is 72 hours after the Workbench upgrade. Test first, including Connect if used (lines 169–174, 180–185, 191–196, 202–207, 213–218, 224–229, 235–240).

Approved in the independent source review.

## S2398 · Adds an error code for billing cycle anchor and trial validation on subscriptions

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-error-code-billing-cycle-trial-end-validation-subscriptions.md` → `raw/stripe-changelog-endive-2026-10-28-error-code-billing-cycle-trial-end-validation-subscriptions-2026-12-29.md`

**For “Adds an error code for billing cycle anchor and trial validation on subscriptions”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Endive release documents a new error code for integrations that set a subscription’s `billing_cycle_anchor` earlier than its `trial_end`. When updating a subscription or creating an invoice preview, developers can check the API error response’s `error.code` for `subscription_update_trial_after_billing_cycle_anchor` (lines 9–15). To target `2026-10-28.endive`, use the corresponding SDK version or specify `Stripe-Version: 2026-10-28.endive` on direct API requests. Upgrade webhook endpoint versions and test, including Connect if applicable (lines 65–70).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds an error code for billing cycle anchor and trial validation on subscriptions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The October 28, 2026 `2026-10-28.endive` release documents an error when the proposed subscription anchor precedes the trial end. Integrations updating subscriptions or creating invoice previews can detect `subscription_update_trial_after_billing_cycle_anchor` in the response’s `error.code`. Stripe gives ending the trial before updating the anchor as an example, leaving the handling decision to the integration (lines 9–15). The release lists no SDK change for Ruby, Java or .NET, even though it documents the REST API error (lines 19–27, 41–43 and 57–59).

Approved in the independent source review.

## S2399 · Adds support for submitting evidence to appeal dispute decisions

`wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-evidence-submission-appeal-dispute-decisions.md` → `raw/stripe-changelog-endive-2026-10-28-evidence-submission-appeal-dispute-decisions-2026-12-29.md`

**For “Adds support for submitting evidence to appeal dispute decisions”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 release note for `2026-10-28.endive`, captured December 29, 2026, documents how API users can update a Dispute through `evidence.appeal`. Only eligible disputes in `appeal_needs_response` allow submission. Supply a nonempty `reason_for_filing` and optionally up to five file IDs uploaded for `dispute_evidence`. Set `submit` to `false` to stage evidence. Omitting it or setting it to `true` submits immediately. Submission changes the status to `appeal_under_review` and locks the appeal evidence. Other dispute evidence cannot be edited during the appeal stage (lines 1–2, 9–19, 25–33). Use the corresponding SDK or specify `Stripe-Version: 2026-10-28.endive` on direct requests, upgrade webhook endpoint versions and test, including Connect if applicable (lines 109–114).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for submitting evidence to appeal dispute decisions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under Stripe API `2026-10-28.endive`, documented October 28, 2026 and captured December 29, 2026, omitting `submit` on an appeal evidence update requests immediate submission. API users should set `submit` to `false` while preparing the reason and files, which can be saved separately. Submit only for an eligible Dispute in `appeal_needs_response` with a nonempty `reason_for_filing` and at most five optional file IDs uploaded for `dispute_evidence`. Other dispute evidence cannot be changed during the appeal stage. Once submitted, appeal evidence cannot be edited and the status becomes `appeal_under_review`. Monitor `charge.dispute.updated` for status changes and the evidence deadline (lines 1–2, 15–21, 29–33, 111).

Approved in the independent source review.

## S2400 · Adds the evidence submission method property to Disputes

`wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes.md` → `raw/stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes-2026-12-29.md`

**For “Adds the evidence submission method property to Disputes”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe API release `2026-10-28.endive`, captured December 29, 2026, documents how integrations reading Dispute objects or `charge.dispute.*` webhooks can identify actual evidence submission for the original chargeback. The read-only `evidence_details.submission_method` field always reports `manual`, `smart_disputes` or `not_submitted`, regardless of later appeals. To adopt the version, upgrade the SDK or specify the version on API requests without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if applicable (lines 1–2, 9–17, 21, 77–82).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds the evidence submission method property to Disputes” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe’s October 28, 2026 API release `2026-10-28.endive`, captured December 29, 2026, `evidence_details.submission_method` remains tied to the original chargeback even after an appeal. Integrations reading Dispute objects or dispute webhooks should use this read-only field only to identify the original submission method. A value of `not_submitted` describes the original chargeback and cannot establish whether appeal evidence was submitted (lines 1–2, 9–17, 21, 29).

Approved in the independent source review.

## S2403 · Adds the Financial Addresses v2 API for receiving funds in your financial accounts

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-financial-addresses-v2-api.md` → `raw/stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-2026-12-29.md`

**For “Adds the Financial Addresses v2 API for receiving funds in your financial accounts”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture of Stripe’s `2026-10-28.endive` release note documents how integrations can create, retrieve and list financial addresses to receive funds in their financial accounts. It specifies no account eligibility criteria or capability request (lines 9–24). To adopt that version, check Workbench, upgrade to the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-10-28.endive`. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 174–181).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds the Financial Addresses v2 API for receiving funds in your financial accounts” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture of Stripe’s `2026-10-28.endive` release note gives SDK users 72 hours to roll back the API version after upgrading in Workbench. For `Financial Addresses v2`, follow the language-specific instructions to upgrade the SDK and webhook endpoint versions, test the integration and any Connect integration, then perform the Workbench upgrade. Plan any rollback within that window (lines 185–258). The separate REST instructions specify `Stripe-Version: 2026-10-28.endive` for requests without an SDK and do not state a rollback window for that header setting (lines 174–181).

Approved in the independent source review.

## S2406 · Adds support for Global Payouts capabilities in the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-global-payouts.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-global-payouts-capabilities-accounts-api-v2.md` → `raw/stripe-changelog-endive-2026-10-28-global-payouts-capabilities-accounts-api-v2-2026-12-29.md`

**For “Adds support for Global Payouts capabilities in the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 release note directs developers using Accounts v2 with Global Payouts to upgrade to `2026-10-28.endive`. They can specify `bank_accounts`, `bank_accounts.local` and `cards` under `configuration.recipient.capabilities` when creating or updating an Account. These fields also appear on the Account object. Integrations using `default_outbound_destination` should migrate to the Account’s `defaults.payout_methods` map, which associates each currency with a Payout Method ID (lines 9–19, 27–28).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for Global Payouts capabilities in the Accounts v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Global Payouts integrations upgrading Accounts v2 to `2026-10-28.endive`, the October 28, 2026 REST change table lists `defaults.payout_methods` on the Account object and for Account updates only. It lists bank account and card recipient capabilities for both create and update requests. If your integration uses `default_outbound_destination`, update the Account to map each currency to a Payout Method ID in `defaults.payout_methods` (lines 11–19, 27–28).

Approved in the independent source review.

## S2407 · Adds support for the Inbound Transfers v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-inbound-transfers-v2-api.md` → `raw/stripe-changelog-endive-2026-10-28-inbound-transfers-v2-api-2026-12-29.md`

**For “Adds support for the Inbound Transfers v2 API”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 `2026-10-28.endive` release note documents how integrations can create an inbound transfer to pull funds from an external bank account into a financial account through ACH Direct Debit, then retrieve or list transfers and track events. It does not establish eligibility for a particular account (lines 9–28). To adopt the version, check Workbench, upgrade the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 146–153).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for the Inbound Transfers v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `Inbound Transfers v2` in the October 28, 2026 `2026-10-28.endive` release, an integration should use `v2.money_management.inbound_transfer.available` to identify when funds become available. `bank_debit_succeeded` confirms only that the bank debit succeeded. Stripe also documents separate failure and return events (lines 19–24). For SDK users performing the API version upgrade in Workbench, the language-specific instructions give a 72-hour rollback window (lines 157–164, 168–175, 179–186, 190–197, 201–208, 212–219 and 223–230).

Approved in the independent source review.

## S2408 · Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-invoice-settings-parameters-checkout-sessions-payment-links-subscriptions.md` → `raw/stripe-changelog-endive-2026-10-28-invoice-settings-parameters-checkout-sessions-payment-links-subscriptions-2026-12-29.md`

**For “Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 Endive release, captured December 29, 2026, documents four fields developers can set under `subscription_data.invoice_settings` when creating a Checkout Session or creating or updating a Payment Link. `account_tax_ids`, `custom_fields`, `description` and `footer` control invoice details for the resulting subscription. Use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` without an SDK (lines 2, 9, 13, 21 and 69–71).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The October 28, 2026 Stripe `2026-10-28.endive` release note, captured December 29, documents `subscription_data.invoice_settings` on Checkout Session creation only. Developers should supply these settings when creating the Session. Payment Links support both creation and updates for configuring invoices for the resulting subscription (lines 2, 9 and 21). When upgrading, use the corresponding SDK or set `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 69–74).

Approved in the independent source review.

## S2410 · Adds Open USD (OUSD) as a supported token currency for crypto payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-stablecoin-payments.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-ousd-token-currency.md` → `raw/stripe-changelog-endive-2026-10-28-ousd-token-currency-2026-12-29.md`

**For “Adds Open USD (OUSD) as a supported token currency for crypto payments”, which action or information is documented, who can use it and under what conditions?**

Under Stripe’s October 28, 2026 release `2026-10-28.endive`, developers reading a `Charge`, `PaymentAttemptRecord` or `PaymentRecord` can identify Open USD use when `payment_method_details.crypto.token_currency` reports `ousd` (lines 7–21). To adopt that version, use the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK. Upgrade webhook endpoint API versions and test the integration, including Connect if used (lines 59–68). The December 29, 2026 capture documents reporting and does not establish merchant eligibility or live checkout availability (lines 2, 9–21).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds Open USD (OUSD) as a supported token currency for crypto payments” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The October 28, 2026 `2026-10-28.endive` release lists `ousd` enum additions for Python, PHP, Node.js and Go but says the Ruby, Java and .NET SDKs are unaffected (lines 15–57). Developers upgrading the API should still check the version in Workbench, upgrade webhook endpoint API versions and test their integration, including Connect if used (lines 61–68). The language-specific instructions give developers 72 hours to roll back the API version after performing the upgrade in Workbench (lines 72–79, 83–90, 94–101, 105–112, 116–123, 127–134 and 138–145).

Approved in the independent source review.

## S2411 · Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-outbound-flows-api-support.md` → `raw/stripe-changelog-endive-2026-10-28-outbound-flows-api-support-2026-12-29.md`

**For “Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture documents Stripe Money Management API v2 `2026-10-28.endive`. A sender can use `Outbound Payments` to send funds from a financial account they own to another party’s payout method and track status through webhooks. `Payout Intents` support fee and FX previews, scheduling and confirmation before funds move. `Recipient Verifications` support UK domestic Confirmation of Payee and intra-EU Verification of Payee (lines 2, 9–19). To adopt this version, upgrade the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test, including Connect if used (lines 228–233). The note does not establish individual account eligibility.

Approved in the independent source review.

**What is a consequential limit or exception in “Adds the Outbound Payments, Payout Intents, and Recipient Verifications APIs for programmatic outbound flows” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture of Stripe’s `2026-10-28.endive` release limits the documented payee checks by payout geography. Before sending funds, use `Recipient Verifications` for Confirmation of Payee on UK domestic payouts or Verification of Payee on intra-EU payouts. The broader list of payment rails does not establish that either check applies to every payout (lines 2, 13–15, 230). For SDK users performing the API version upgrade in Workbench, the documented rollback window is 72 hours. Upgrade webhook endpoint versions and test the integration, including Connect if used, before performing that upgrade (lines 237–244, 248–255, 259–266, 270–277, 281–288, 292–299, 303–310).

Approved in the independent source review.

## S2413 · Adds the Received Credits v2 API for tracking funds received in a financial account

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-received-credits-v2-api.md` → `raw/stripe-changelog-endive-2026-10-28-received-credits-v2-api-2026-12-29.md`

**For “Adds the Received Credits v2 API for tracking funds received in a financial account”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture of Stripe’s `2026-10-28.endive` release note documents how developers can list received credits or retrieve an existing credit to track bank transfers or balance transfers into a financial account (lines 2, 9–14, 25, 33–37). To adopt that version, check Workbench, upgrade the SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 145–150). The note does not establish eligibility for a particular account.

Approved in the independent source review.

**What is a consequential limit or exception in “Adds the Received Credits v2 API for tracking funds received in a financial account” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For integrations tracking funds in a financial account, Stripe’s `2026-10-28.endive` release note captured December 29, 2026 distinguishes credit success from funds availability. Use `v2.money_management.received_credit.available` to determine when funds become available. `v2.money_management.received_credit.succeeded` reports that the credit succeeded. Separate `failed` and `returned` events report failure and return (lines 2, 9, 16–21). When upgrading, update webhook endpoint versions and test the integration, including Connect if used (lines 145–150).

Approved in the independent source review.

## S2415 · Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay

`wiki/stripe-index.md` → `wiki/concepts/stripe-refunds.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-refund-reference-klarna-paypal-afterpay.md` → `raw/stripe-changelog-endive-2026-10-28-refund-reference-klarna-paypal-afterpay-2026-12-29.md`

**For “Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 API release `2026-10-28.endive` lets integrations read the provider-assigned refund ID and its availability under `Refund.destination_details` for Klarna, PayPal, and Afterpay Clearpay without contacting Stripe support. The read-only `reference` and `reference_status` fields appear in Refund creation and retrieval responses and in `refund.created` and `refund.updated` events. Use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used. The December 29, 2026 capture has no preview label (lines 2, 5–15, 23, 71–76).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Klarna, PayPal, and Afterpay Clearpay refunds, Stripe’s October 28, 2026 API release `2026-10-28.endive` does not guarantee an immediately available provider reference. Integrations should check the read-only `reference_status` in the payment method’s `Refund.destination_details` branch before using `reference`. A `pending` or `unavailable` state describes the reference, not the outcome of the refund. Retrieve the Refund again or inspect `refund.updated` on an upgraded webhook endpoint to check for updated information. Use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` without an SDK (lines 9–15, 23, 71–76).

Approved in the independent source review.

## S2417 · Adds RTP and FedNow as US bank transfer network types for cash balance transactions

`wiki/stripe-index.md` → `wiki/concepts/stripe-bank-transfers.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types.md` → `raw/stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types-2026-12-29.md`

**For “Adds RTP and FedNow as US bank transfer network types for cash balance transactions”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe release `2026-10-28.endive` lets integrations reading Cash Balance Transactions identify `rtp` and `fednow` in `funded.bank_transfer.us_bank_transfer.network` when the upstream banking partner classifies the US transfer accordingly. Developers whose integrations cannot handle unknown enum values should update their parsers to accept both additions. The field reports the network used and does not establish eligibility to initiate transfers on either network. Existing transactions are unaffected (lines 7–15, 19–23).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds RTP and FedNow as US bank transfer network types for cash balance transactions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Stripe API `2026-10-28.endive`, released October 28, 2026, the upstream banking partner must classify a US transfer as RTP or FedNow for the corresponding `rtp` or `fednow` value to appear on the Cash Balance Transaction. Existing transactions are unaffected. Integrations reading `funded.bank_transfer.us_bank_transfer.network` should retain support for `ach`, `domestic_wire_us` and `swift` and update parsers that reject unknown values to accept both additions. The response field is an open enum, so the five documented values should not be treated as permanently exhaustive (lines 9–15, 19–23).

Approved in the independent source review.

## S2419 · Adds support for requesting Scalapay Payment Links

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-scalapay-payment-method-support-payment-links.md` → `raw/stripe-changelog-endive-2026-10-28-scalapay-payment-method-support-payment-links-2026-12-29.md`

**For “Adds support for requesting Scalapay Payment Links”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 `2026-10-28.endive` release documents how developers can explicitly offer Scalapay by including `scalapay` in `payment_method_types` when creating or updating a Payment Link. The Payment Link object can also return that value. Previously, Scalapay was available through dynamic selection when the parameter was omitted. Existing integrations require no changes. The release note does not establish individual account eligibility or live availability (lines 9–15, 23).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for requesting Scalapay Payment Links” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Existing Payment Links integrations need no changes for the October 28, 2026 `2026-10-28.endive` release. Developers can continue to omit `payment_method_types` for dynamic selection. To request Scalapay explicitly on creation or update, include `scalapay` in the array. When adopting this API version, use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` with direct API requests, upgrade webhook endpoint versions and test the integration, including Connect if used. Stripe lists no change to the Ruby or .NET SDK itself (lines 9–15, 23–27, 59–72).

Approved in the independent source review.

## S2420 · Adds semantic thin events for subscriptions, invoicing, and Financial Connections

`wiki/stripe-index.md` → `wiki/concepts/stripe-thin-events.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-semantic-thin-events-subscriptions-invoicing-financial-connections.md` → `raw/stripe-changelog-endive-2026-10-28-semantic-thin-events-subscriptions-invoicing-financial-connections-2026-12-29.md`

**For “Adds semantic thin events for subscriptions, invoicing, and Financial Connections”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 release note for `2026-10-28.endive` documents approximately 50 semantic API v2 thin event types. Integrations that subscribe to broad `*.updated` events and filter for specific changes can subscribe directly to milestones such as subscription activation, an invoice line item addition or a Financial Connections refresh succeeding or failing. Existing integrations require no changes (lines 9–15, 21). For an upgrade, use the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 149–154).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds semantic thin events for subscriptions, invoicing, and Financial Connections” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under Stripe’s October 28, 2026 `2026-10-28.endive` release note, an API v2 semantic thin event supplies its type and a related-object reference. An integration that needs the complete resource must retrieve it separately using the URL in the event payload (lines 9, 17). Switching from filtering broad `*.updated` events to semantic subscriptions is optional for existing integrations (line 21).

Approved in the independent source review.

## S2421 · Adds support for the SeQura payment method for invoices and subscriptions

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-sequra-payment-method-support-invoices-subscriptions.md` → `raw/stripe-changelog-endive-2026-10-28-sequra-payment-method-support-invoices-subscriptions-2026-12-29.md`

**For “Adds support for the SeQura payment method for invoices and subscriptions”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe API release `2026-10-28.endive` documents how businesses can offer installments to customers in Spain by including `sequra` in `payment_settings.payment_method_types` when creating or updating invoices or subscriptions with `send_invoice`. Customers must authorize each invoice on the hosted invoice page. SeQura can’t be saved or used with `charge_automatically` (lines 9–15, 23, 69).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for the SeQura payment method for invoices and subscriptions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under Stripe API `2026-10-28.endive`, SeQura is single-use even for subscriptions. Businesses offering SeQura installments to customers in Spain must use `send_invoice` and have the customer authorize each invoice on the hosted invoice page. They can’t save SeQura for future payments or collect automatically with `charge_automatically` (lines 13–15, 23, 69).

Approved in the independent source review.

## S2423 · Adds settlement currency management to Balance Settings

`wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings.md` → `raw/stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings-2026-12-29.md`

**For “Adds settlement currency management to Balance Settings”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 `2026-10-28.preview` release documents Balance Settings API controls for Connect platforms managing connected accounts without an external bank account for each settlement currency. Users who are not Connect platforms can manage their own accounts. Set `payments.settlement_currencies` to `enabled` or `disabled` for each ISO 4217 currency code and read `payments.default_settlement_currency` from the response. Use the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` on direct requests, upgrade webhook endpoint versions and test the integration, including Connect if applicable. The December 29, 2026 capture documents the preview without establishing live availability (lines 2, 9–22, 30–31, 86–91).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds settlement currency management to Balance Settings” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In `2026-10-28.preview` dated October 28, 2026, Connect platforms updating connected accounts and other users updating their own accounts can send only `enabled` or `disabled` for each ISO 4217 code in `payments.settlement_currencies`. Treat `restricted_by_application` as a reported state and `payments.default_settlement_currency` as an always-present response field. Neither is documented as a writable choice in this update. The exception allowing Connect platforms to manage connected-account settlement currencies without a bank account for each currency does not establish that payouts can proceed without a suitable destination. Use the corresponding SDK or specify `Stripe-Version: 2026-10-28.preview` on direct requests (lines 9–22, 30–31, 86–91).

Approved in the independent source review.

## S2424 · Adds validation for Smart Disputes availability when submitting a dispute

`wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation.md` → `raw/stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation-2026-12-29.md`

**For “Adds validation for Smart Disputes availability when submitting a dispute”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe API release `2026-10-28.endive` documents an availability check for integrations updating a dispute with `submit=true` and `intended_submission_method` set to `smart_disputes`. Stripe checks availability for that dispute even if the integration saved the method earlier, and considers evidence in the same request. If unavailable, Stripe returns HTTP 400 with `smart_disputes_not_available` and saves neither the submitted evidence nor any requested method change. With `submit=false` or `submit` omitted, the integration can save the method without this check. Handle the error code when submitting. See lines 9–17 and 65–72.

Approved in the independent source review.

**What is a consequential limit or exception in “Adds validation for Smart Disputes availability when submitting a dispute” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Under Stripe API `2026-10-28.endive`, dated October 28, 2026, saving `intended_submission_method` as `smart_disputes` with `submit=false` or `submit` omitted does not establish availability. When an integration updates the dispute with `submit=true`, Stripe checks the newly selected or previously saved method against availability for that dispute, including evidence in the request. Handle HTTP 400 `smart_disputes_not_available` explicitly. On this failure, the integration must account for the evidence remaining unsaved and the intended method remaining unchanged. See lines 9–17 and 65–69.

Approved in the independent source review.

## S2425 · Adds webhook events and error messages for the Standalone 3DS API

`wiki/stripe-index.md` → `wiki/concepts/stripe-3d-secure.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-standalone-3ds-error-messages-and-webhook-events.md` → `raw/stripe-changelog-endive-2026-10-28-standalone-3ds-error-messages-and-webhook-events-2026-12-29.md`

**For “Adds webhook events and error messages for the Standalone 3DS API”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Endive release documents how Standalone 3DS API integrators can subscribe through a webhook endpoint or event destination to Authentication status changes and a separate challenge-page load event. Waiting for `three_d_secure.authentication.succeeded` before requesting payment authorization through your PSP is an example. The event itself does not establish payment authorization (lines 9, 15, 25–29). To adopt `2026-10-28.endive`, upgrade the corresponding SDK or set `Stripe-Version: 2026-10-28.endive` on direct requests, upgrade webhook endpoint versions and test the integration, including Connect if applicable (lines 115–120).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds webhook events and error messages for the Standalone 3DS API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Standalone 3DS API version `2026-10-28.endive`, an unsupported 3DS2 card produces a created Authentication with `status=error` and `outcome=not_supported` without a request error. Inspect the object and skip authentication in that case, even though the REST API table lists `three_d_secure_authentication_not_supported`. Automatically retry requests that return `three_d_secure_authentication_upstream_error`, which means an authentication partner error prevented Stripe from completing the request (lines 11, 17, 33).

Approved in the independent source review.

## S2430 · Adds admin menu passcode to Terminal configurations

`wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-terminal-configuration-admin-menu-passcode.md` → `raw/stripe-changelog-endive-2026-10-28-terminal-configuration-admin-menu-passcode-2026-12-29.md`

**For “Adds admin menu passcode to Terminal configurations”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe Terminal release documents how you can remotely set and retrieve custom admin menu passcodes for your readers. Use `reader_security[admin_menu_passcode]` on Terminal Configuration create or update to set the passcode. An empty string removes it (lines 9–13 and 19–23). For `2026-10-28.endive`, upgrade to the corresponding SDK version or send `Stripe-Version: 2026-10-28.endive` on requests without an SDK. Upgrade webhook endpoint versions and test your integration, including Connect if applicable (lines 69–76).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds admin menu passcode to Terminal configurations” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe Terminal `2026-10-28.endive`, sending an empty string for `reader_security[admin_menu_passcode]` on Terminal Configuration create or update removes the admin menu passcode. Use that value only for intentional removal. Stripe describes five digits as the reader’s default and does not specify a custom passcode length or whether removal restores the default (lines 9–13 and 19–23).

Approved in the independent source review.

## S2431 · Adds regulatory receipt URLs to transactions

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-transaction-regulatory-receipts.md` → `raw/stripe-changelog-endive-2026-10-28-transaction-regulatory-receipts-2026-12-29.md`

**For “Adds regulatory receipt URLs to transactions”, which action or information is documented, who can use it and under what conditions?**

The October 28, 2026 Stripe Money Management v2 release (`2026-10-28.endive`), captured December 29, documents hosted receipts for transaction types regulated under Stripe’s money transmission licenses. Integrations reading `receipt_url` from `Adjustment`, `InboundTransfer`, `OutboundPayment`, `OutboundTransfer`, `ReceivedCredit` or `ReceivedDebit` should read `regulatory_receipt` from the corresponding `Transaction` instead. List Transactions filtered by `flow` to find it. If your connected accounts cannot access the Stripe Dashboard, you must provide applicable receipts through your product. Use the corresponding SDK version or specify `Stripe-Version: 2026-10-28.endive` on direct requests (lines 2, 9–19, 75–80).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds regulatory receipt URLs to transactions” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

In Stripe Money Management v2 `2026-10-28.endive`, documented in the December 29, 2026 capture, a hosted regulatory receipt URL is valid only until `regulatory_receipt.url_expires_at`. For transactions covered by Stripe’s money transmission licenses, read `regulatory_receipt` on the corresponding `Transaction` and call `refresh_regulatory_receipt` to generate a new URL when needed. If your connected accounts lack Stripe Dashboard access, you must make applicable receipts available through your product. Multiple transactions for one flow have receipts with the same information (lines 2, 9–19, 27, 77).

Approved in the independent source review.

## S2432 · Adds Plaid processor tokens for ACH Direct Debit payment methods

`wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-us-bank-account-external-token-parameter-support.md` → `raw/stripe-changelog-endive-2026-10-28-us-bank-account-external-token-parameter-support-2026-12-29.md`

**For “Adds Plaid processor tokens for ACH Direct Debit payment methods”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 release note, captured December 29, documents a `2026-10-28.preview` option for integrations using Plaid to verify bank accounts. When creating a PaymentMethod, set `us_bank_account.external_token.type` to `plaid_processor_token` and pass the Plaid token in `us_bank_account.external_token.plaid_processor_token`. The REST API also lists this input under `payment_method_data` when creating, confirming or updating a PaymentIntent or SetupIntent. Stripe retrieves and verifies the bank details from Plaid and creates a verified payment method. This establishes bank account verification, not successful payment execution (lines 2, 9–17, 25, 75).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds Plaid processor tokens for ACH Direct Debit payment methods” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The October 28, 2026 Plaid processor token path for ACH Direct Debit is documented for `2026-10-28.preview`. Integrations already verifying bank accounts with Plaid can pass the processor token instead of using microdeposits, Financial Connections or bank account tokens (lines 9–17, 75). Check the API version in Workbench and upgrade the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-10-28.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 73–78). The language-specific instructions allow 72 hours to roll back the Workbench version upgrade (lines 82–89, 93–100, 104–111, 115–122, 126–133, 137–144, 148–155). The December 29, 2026 capture does not establish access for a particular account (line 2).

Approved in the independent source review.

## S2434 · Adds money management APIs for Global Payouts

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-v2-financial-accounts-transactions-adjustments.md` → `raw/stripe-changelog-endive-2026-10-28-v2-financial-accounts-transactions-adjustments-2026-12-29.md`

**For “Adds money management APIs for Global Payouts”, which action or information is documented, who can use it and under what conditions?**

For Global Payouts integrations using Stripe Money Management API v2 `2026-10-28.endive`, the October 28, 2026 release documents listing, retrieving and updating your financial accounts and viewing available, inbound pending and outbound pending balances. You can list and retrieve transactions and update their `description` and `metadata`. For granular Transaction Entries and adjustments Stripe makes to your accounts, the release lists only List and Retrieve operations (lines 5–14, 31–34). To adopt this version, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test, including Connect if used (lines 164–171). The December 29, 2026 capture does not establish individual account eligibility or live availability (lines 1–5).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds money management APIs for Global Payouts” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

When migrating a Global Payouts integration to Stripe Money Management API v2 `2026-10-28.endive`, handle `fee_batch` in place of `fee_transaction` as the Transaction flow type. Replace flat creation-time parameters with a nested `created` object on List requests for Transactions, Transaction Entries and Adjustments. The October 28, 2026 release does not include Financial Accounts in this filter change (lines 9–14, 16–21). Upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 164–171). The language-specific SDK instructions give 72 hours to roll back the API version after upgrading in Workbench (lines 175–182, 186–193, 197–204, 208–215, 219–226, 230–237, 241–248).

Approved in the independent source review.

## S2436 · Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-outbound-setup-intents.md` → `raw/stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-outbound-setup-intents-2026-12-29.md`

**For “Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture documents how Global Payouts integrations can manage vaulted GB and US bank account credentials, look up country-specific bank account requirements and use `Outbound Setup Intents` to set up payout methods for outbound payments and transfers. Retrieve the resulting `Payout Method` through the `Payout Methods` endpoints. For production, set `Stripe-Version` to `2026-10-28.endive`, including if the integration already uses these resources (lines 9–19).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for vaulted bank account credentials, payout methods, and outbound setup intents in API v2” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture specifies `2026-10-28.endive` for production use of all three Global Payouts API v2 resource families. Existing integrations must also update their `Stripe-Version` header. Upgrade to the corresponding SDK or set the header directly on requests without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 19 and 203–210). For vaulted bank accounts, the note documents sending and confirming microdeposits and adding a Fedwire routing number only for US accounts. Check `Payout Methods Bank Account Specs` for country-specific requirements (lines 11–13 and 33–37).

Approved in the independent source review.

## S2437 · Adds support for the Wero bank redirect payment method

`wiki/stripe-index.md` → `wiki/concepts/stripe-wero.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-wero-bank-redirect-payment-method-support.md` → `raw/stripe-changelog-endive-2026-10-28-wero-bank-redirect-payment-method-support-2026-12-29.md`

**For “Adds support for the Wero bank redirect payment method”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 release note documents how developers using `2026-10-28.preview` can offer Wero bank redirects to customers in Belgium, France and Germany. Include `wero` in `payment_method_types` when creating or updating a Payment Intent, Checkout Session or Payment Link. For a new Payment Method, set `type` to `wero`. Payment Method Configurations control display preferences (lines 9–15). Use the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 95–100).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for the Wero bank redirect payment method” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The October 28, 2026 `2026-10-28.preview` release note limits Wero to customers in Belgium, France and Germany despite its broader reference to EU customers (lines 9–15, 97). Apply that customer-country limit when interpreting the release. Check the applicable Wero integration guidance before offering it elsewhere. The December 29, 2026 capture does not establish live availability or which Stripe accounts qualify (lines 2, 13–15).

Approved in the independent source review.

## S2438 · Renames the wire network value to fedwire for Financial Address credit simulations

`wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-wire-network-value-fedwire-rename-financial-address-credit-simulations.md` → `raw/stripe-changelog-endive-2026-10-28-wire-network-value-fedwire-rename-financial-address-credit-simulations-2026-12-29.md`

**For “Renames the wire network value to fedwire for Financial Address credit simulations”, which action or information is documented, who can use it and under what conditions?**

Stripe’s October 28, 2026 release note for `2026-10-28.preview`, captured December 29, 2026, directs developers simulating US Fedwire credits to a Financial Address in a sandbox to set `network` to `fedwire`. The endpoint also accepts the deprecated `wire` value for backward compatibility (lines 2, 9–15, 23). To adopt the preview, use the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview` (lines 63–65).

Approved in the independent source review.

**What is a consequential limit or exception in “Renames the wire network value to fedwire for Financial Address credit simulations” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The October 28, 2026 Stripe preview release note, captured December 29, 2026, documents that the Financial Address credit simulation endpoint still accepts `wire` for backward compatibility. Developers whose sandbox requests use `network` set to `wire` for US Fedwire transfers should switch to `fedwire` because `wire` is deprecated (lines 2, 9–15, 23). For `2026-10-28.preview`, upgrade to the corresponding SDK or specify the version in requests without an SDK, update webhook endpoint versions and test the integration, including Connect if used (lines 63–68).

Approved in the independent source review.

## S2440 · Adds additional material parameter for Konbini payments to the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-additional-material-parameter-for-konbini-payments-accounts-v2-api.md` → `raw/stripe-changelog-endive-2026-11-18-additional-material-parameter-for-konbini-payments-accounts-v2-api-2026-12-29.md`

**For “Adds additional material parameter for Konbini payments to the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release `2026-11-18.endive` documents that integrations using Accounts v2 for Konbini onboarding can submit supplementary information to address partner rejections when creating or updating an Account. Supply the optional string `configuration.merchant.konbini_payments.additional_material`, which is also a property of the v2 Account object. Use the corresponding SDK version or send `Stripe-Version: 2026-11-18.endive` without an SDK (lines 9–13, 19–21, 69–74).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds additional material parameter for Konbini payments to the Accounts v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For the November 18, 2026 release `2026-11-18.endive`, integrations addressing Konbini onboarding partner rejections should use the optional `configuration.merchant.konbini_payments.additional_material` string on Accounts v2 Create or Update. The `settings.konbini_payments.additional_material` path belongs to v1. No switch to v1 is needed, and submitting information does not establish that the partner has cleared the rejection (lines 9–13, 19–21). Upgrade the corresponding SDK or send the release version in the `Stripe-Version` header without an SDK. Upgrade webhook endpoint versions and test, including Connect if used. The SDK instructions allow 72 hours to roll back the Workbench upgrade (lines 69–74, 78–85, 89–151).

Approved in the independent source review.

## S2444 · Adds custom coupon support to preview SDKs

`wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-adds-custom-coupon-support-to-preview-sdks.md` → `raw/stripe-changelog-endive-2026-11-18-adds-custom-coupon-support-to-preview-sdks-2026-12-29.md`

**For “Adds custom coupon support to preview SDKs”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release note captured December 29, 2026 documents direct access to `custom` and `type` for developers using preview SDKs with `2026-11-18.preview`. No additional SDK configuration is needed to access those parameters. To create a Coupon, supply `type: "custom"` and a `custom` object with an extension reference and optional configuration. The extension calculates discounts at billing time. The Coupon response includes the extension ID, version and configuration in `custom`. This public-preview change leaves the GA API unaffected (lines 1–2, 9–15, 23–28, 99–101).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds custom coupon support to preview SDKs” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 release note captured December 29, 2026 limits the direct Coupon parameter change to public preview and leaves the GA API unaffected. Developers should check their API version in Workbench and upgrade to the corresponding preview SDK. Developers making requests without an SDK should send `Stripe-Version: 2026-11-18.preview`. Upgrade webhook endpoint API versions and test the integration, including Connect if used. The language-specific instructions give developers 72 hours to roll back the API version after the Workbench upgrade (lines 1–2, 11–15, 97–105, 108–183).

Approved in the independent source review.

## S2446 · Adds Pix payments to the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-adds-pix-payments-capability-to-the-accounts-api.md` → `raw/stripe-changelog-endive-2026-11-18-adds-pix-payments-capability-to-the-accounts-api-2026-12-29.md`

**For “Adds Pix payments to the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release `2026-11-18.endive` documents how a platform can request `configuration.merchant.capabilities.pix_payments` when creating or updating an eligible connected account through Accounts v2. The platform should check `status` and `status_details` for activation and any required actions (lines 9–11, 19). To adopt this version, upgrade the SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK, upgrade webhook endpoint API versions and test the integration, including Connect if used (lines 91–96).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds Pix payments to the Accounts v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 Accounts v2 release `2026-11-18.endive` limits Pix acceptance to eligible connected accounts. A platform’s `pix_payments` request on Account creation or update does not establish activation. Check the Merchant capability’s `status` and `status_details` and follow any required steps to enable Pix. The note links to setup guidance without specifying eligibility criteria or confirming availability for a particular account (lines 9–11, 19, 93).

Approved in the independent source review.

## S2447 · Adds the Claimable Sandboxes API for platforms

`wiki/stripe-index.md` → `wiki/concepts/stripe-sandboxes.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-adds-the-claimable-sandboxes-api-for-platforms.md` → `raw/stripe-changelog-endive-2026-11-18-adds-the-claimable-sandboxes-api-for-platforms-2026-12-29.md`

**For “Adds the Claimable Sandboxes API for platforms”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release note for `2026-11-18.endive` documents how app-building platforms can create API v2 `ClaimableSandbox` resources for users without requiring prior Stripe signup. Each sandbox includes the platform’s Stripe App and a link the user can follow to claim it. Platforms set `channel` to `public` for production with a published Stripe App or `testing` for prototyping. They can retrieve sandbox state and renew expired onboarding links. The note does not specify preview status or establish current access (lines 9–23). To adopt this version, upgrade the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 159–164).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds the Claimable Sandboxes API for platforms” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-11-18.endive`, the November 18, 2026 release note says platforms receive one-time API key tokens when they create a claimable sandbox. Handle those tokens at creation. On retrieval, passing `sandbox_details.api_keys` in `include` returns API key descriptors, so do not rely on retrieval to recover the one-time tokens (lines 13–14). For production creation, use `channel` set to `public` with a published Stripe App. Use `testing` for prototyping (line 19). The release lists separate creation rate-limit errors for general and testing use but gives no numerical quotas (lines 41–43).

Approved in the independent source review.

## S2448 · Adds Tron as a supported network for stablecoin payments

`wiki/stripe-index.md` → `wiki/concepts/stripe-stablecoin-payments.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-adds-tron-as-a-supported-network-for-stablecoin-payments.md` → `raw/stripe-changelog-endive-2026-11-18-adds-tron-as-a-supported-network-for-stablecoin-payments-2026-12-29.md`

**For “Adds Tron as a supported network for stablecoin payments”, which action or information is documented, who can use it and under what conditions?**

Stripe’s November 18, 2026 release `2026-11-18.endive` documents Tron for USDT payments alongside networks such as Ethereum and Solana. Integrators reading crypto payment details should handle `tron` in network checks. A successful payment over Tron reports `tron` on `Charge.payment_method_details.crypto.network`. The REST enum addition also covers `PaymentAttemptRecord` and `PaymentRecord`. The December 29 capture does not establish individual account eligibility or live rollout (lines 2, 7–13, 17–21).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds Tron as a supported network for stablecoin payments” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-11-18.endive`, Stripe lists `tron` enum additions for Python, PHP, Node.js and Go but marks the Ruby, Java and .NET SDKs unaffected. Developers whose own code checks specific crypto network values should still handle `tron` after successful USDT payments over Tron (lines 9–13 and 21–57). To adopt the release, upgrade the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK instructions give a 72-hour rollback window after the Workbench upgrade (lines 61–68 and 72–145).

Approved in the independent source review.

## S2449 · Adds Apple Pay as a supported payout method for Global Payouts

`wiki/stripe-index.md` → `wiki/concepts/stripe-global-payouts.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-apple-pay-global-payouts.md` → `raw/stripe-changelog-endive-2026-11-18-apple-pay-global-payouts-2026-12-29.md`

**For “Adds Apple Pay as a supported payout method for Global Payouts”, which action or information is documented, who can use it and under what conditions?**

Stripe’s November 18, 2026 preview release documents how Global Payouts integrators can register Apple Pay to receive payouts. Create an Outbound Setup Intent with `payout_method_data.type` set to `apple_pay`, then use the resulting Payout Method ID in the Payout Intent’s `to.payout_method` after setup (lines 9–13). For `2026-11-18.preview`, upgrade to the corresponding SDK or include `Stripe-Version: 2026-11-18.preview` in requests without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 95–100). The December 29, 2026 capture does not establish individual account eligibility or payout completion (lines 2, 9–15).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds Apple Pay as a supported payout method for Global Payouts” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 Global Payouts preview distinguishes registration from payout creation. Integrators use `apple_pay` as the Outbound Setup Intent’s `payout_method_data.type`, then supply the registered Apple Pay Payout Method’s ID in `to.payout_method` when creating a Payout Intent. Registration alone does not establish that a payout was sent (lines 9–13). Use the corresponding SDK or, without an SDK, send `Stripe-Version: 2026-11-18.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 95–100). The SDK upgrade instructions give readers 72 hours after the Workbench upgrade to roll back the API version (lines 104–111, 115–122, 126–133, 137–144, 148–155, 159–166 and 170–177).

Approved in the independent source review.

## S2450 · Adds address collection precision for automatic tax

`wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-automatic-tax-address-collection-precision.md` → `raw/stripe-changelog-endive-2026-11-18-automatic-tax-address-collection-precision-2026-12-29.md`

**For “Adds address collection precision for automatic tax”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release `2026-11-18.endive` documents how integrators creating Checkout Sessions with automatic tax enabled and `ui_mode` set to `form` can set `automatic_tax.address_collection_precision`. With `minimal`, Checkout collects only the fields needed to calculate tax in the customer’s country. The default `full` collects the fields that give the most accurate calculation. The Session returns the chosen value on the same property. To use `minimal`, remove `billing_address_collection` if set to `required` or switch it to `auto`. Use the corresponding SDK or specify the API version on direct requests (lines 9–14, 20, 30, 78–83).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds address collection precision for automatic tax” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-11-18.endive`, the November 18, 2026 release note says that on Checkout Sessions with automatic tax enabled and `ui_mode` set to `form`, `billing_address_collection` set to `required` forces Checkout to collect the customer’s full billing address. Integrators cannot combine it with `automatic_tax.address_collection_precision` set to `minimal`. Remove the required setting or set billing address collection to `auto` before choosing `minimal`. Keep the default `full` when maximum accuracy matters, for example where tax rates vary within a postal code (lines 9–12, 18–20, 30).

Approved in the independent source review.

## S2451 · Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api.md` → `raw/stripe-changelog-endive-2026-11-18-billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api-2026-12-29.md`

**For “Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release `2026-11-18.endive` lets an Accounts v2 integration request Billie, MB WAY or NZ BECS Direct Debit when creating or updating an Account’s Merchant configuration. All three require `card_payments`. Set `requested` to `true` for the chosen capability and check its `status` and `status_details` on the Account. The request alone does not establish activation (lines 9–11, 23). Use the corresponding SDK version or send `Stripe-Version: 2026-11-18.endive` without an SDK (lines 95–97).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-11-18.endive`, Billie, MB WAY and NZ BECS Direct Debit each require `card_payments` on the Accounts v2 Merchant account. Check the capability’s `status` and `status_details` after requesting it on Create or Update (lines 9–11, 23). If your integration validates `capability` in current or future Account requirements or `updated_capability` in Merchant capability status update events, update those validators to accept `billie_payments`, `mb_way_payments` and `nz_bank_account_becs_debit_payments` (lines 15, 27). Upgrade webhook endpoint versions and test the integration, including Connect if used (lines 95–100).

Approved in the independent source review.

## S2452 · Adds support for car rental and lodging industry metadata

`wiki/stripe-index.md` → `wiki/concepts/stripe-industry-metadata.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-car-rental-and-lodging-industry-metadata.md` → `raw/stripe-changelog-endive-2026-11-18-car-rental-and-lodging-industry-metadata-2026-12-29.md`

**For “Adds support for car rental and lodging industry metadata”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 Stripe release note documents that developers using the Payment Intents API can supply `car_rental_data` or `lodging_data` under `payment_details` when creating, updating, confirming or capturing a `PaymentIntent`. Supported methods include cards and Klarna. To target `2026-11-18.endive`, use the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK. Preview integrations using `taxes` must switch to the applicable `total.tax.tax_items` field before upgrading because this version and later reject `taxes` (lines 9, 15, 23 and 71–76).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for car rental and lodging industry metadata” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

Stripe’s November 18, 2026 release note says `2026-11-18.endive` and later reject `taxes` in PaymentIntent car rental and lodging metadata. If your preview integration sends `taxes`, replace it before upgrading with `payment_details.car_rental_data.total.tax.tax_items` for car rentals or `payment_details.lodging_data.total.tax.tax_items` for lodging. Test against the new version, including your Connect integration if applicable (lines 9, 15 and 71–76).

Approved in the independent source review.

## S2453 · Adds dashboard access to the Account Links v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-dashboard-access-use-case-account-links-v2.md` → `raw/stripe-changelog-endive-2026-11-18-dashboard-access-use-case-account-links-v2-2026-12-29.md`

**For “Adds dashboard access to the Account Links v2 API”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 Endive release documents how a platform can set `use_case.type` to `account_dashboard` when creating an Account Link v2 to send a Standard or Express v2 connected account to its Stripe-hosted Dashboard. Login Links v1 supports only Express accounts. Use the corresponding SDK version or send `Stripe-Version: 2026-11-18.endive` without an SDK. The Dashboard link is single-use, expires after 5 minutes and redirects to the request’s `refresh_url` after use or expiry (lines 9–15, 23–27, 95–100).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds dashboard access to the Account Links v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For `2026-11-18.endive`, a platform creating an `account_dashboard` link for a Standard or Express v2 connected account should supply a `refresh_url` and handle redirects there. The link works only once and expires after 5 minutes. Opening a consumed or expired link redirects the account to that URL. Login Links v1 covers only Express accounts (lines 9–15, 23–27).

Approved in the independent source review.

## S2454 · Documents the Account Session configuration for additional embedded components

`wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-documents-account-session-parameters-and-responses-for-additional-connect-embedded-components.md` → `raw/stripe-changelog-endive-2026-11-18-documents-account-session-parameters-and-responses-for-additional-connect-embedded-components-2026-12-29.md`

**For “Documents the Account Session configuration for additional embedded components”, which action or information is documented, who can use it and under what conditions?**

For `2026-11-18.preview`, developers integrating Stripe Connect embedded components can consult Create an Account Session for `enabled` and `features` settings. The November 18, 2026 note identifies seven request parameters (`bills`, `business_profile_management`, `financial_account_rewards`, `financial_accounts`, `financial_accounts_transactions`, `network_cost_passthrough_report` and `recipients_list`) and three `AccountSession.components` response properties (`export_tax_transactions`, `product_tax_code_selector` and `tax_threshold_monitoring`). It documents the API configuration without establishing component availability for any connected account. To target the preview, use the corresponding SDK version or send `Stripe-Version: 2026-11-18.preview` without an SDK (lines 9–14, 18–22 and 70–75).

Approved in the independent source review.

**What is a consequential limit or exception in “Documents the Account Session configuration for additional embedded components” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 `2026-11-18.preview` release note gives SDK users 72 hours to roll back the API version after upgrading in Workbench. The REST instructions do not specify that rollback window. Check the current version in Workbench, upgrade to the listed SDK release or send `Stripe-Version: 2026-11-18.preview` if you use no SDK, update webhook endpoint API versions and test the integration, including Connect if used. The SDK instructions place the Workbench upgrade after testing (lines 68–77, 79–86, 90–97, 101–108, 112–119, 123–130, 134–141 and 145–152).

Approved in the independent source review.

## S2455 · Adds an error code for account creation requests blocked due to inactivity

`wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-error-code-for-blocked-account-creation-requests.md` → `raw/stripe-changelog-endive-2026-11-18-error-code-for-blocked-account-creation-requests-2026-12-29.md`

**For “Adds an error code for account creation requests blocked due to inactivity”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 Stripe release note for `2026-11-18.endive`, captured December 29, 2026, documents how Connect platforms that create accounts through `POST /v1/accounts` and handle errors programmatically can identify a block caused by inactivity of that operation for their account. Match the response `code` against `inactive_api_operation_confirmation_required`. The response also includes a documentation URL in `doc_url`. Confirm the operation in the Dashboard and retry the request to restore access (lines 2, 7–13, 61–68).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds an error code for account creation requests blocked due to inactivity” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 Stripe release note for `2026-11-18.endive`, captured December 29, 2026, says HTTP `400` and `invalid_request_error` remain unchanged. Connect platforms should use `inactive_api_operation_confirmation_required` to distinguish a `POST /v1/accounts` block caused by inactivity of the operation for their account. Restoring access requires confirming the operation in the Dashboard before retrying the account creation request (lines 2, 9–13, 61–65).

Approved in the independent source review.

## S2457 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v1

`wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-express-accounts-v1-stripe-owned-pricing-negative-balance-liability.md` → `raw/stripe-changelog-endive-2026-11-18-express-accounts-v1-stripe-owned-pricing-negative-balance-liability-2026-12-29.md`

**For “Create Express accounts with Stripe pricing and negative balance liability in Accounts v1”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release `2026-11-18.endive` documents how Connect platforms can create Accounts v1 Express connected accounts with Stripe managing credit and fraud risk. Set `controller.stripe_dashboard.type=express`, `controller.requirement_collection=stripe` and `controller.losses.payments=stripe`. Choose `controller.fees.payer=account` for Stripe-owned pricing or `application` for platform-owned pricing. The `account` payer requires Stripe loss liability (lines 9–16, 32–36). Stripe bears unrecoverable negative balances on the connected account, while the platform remains liable for its own negative balances. The fee settings apply only to direct charges, excluding destination charges and separate charges and transfers. Use direct charges for Managed Risk protection and check the linked integration requirements. Choose the fee payer and liability at creation because Accounts v1 cannot change them later (lines 22–28).

Approved in the independent source review.

**What is a consequential limit or exception in “Create Express accounts with Stripe pricing and negative balance liability in Accounts v1” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Accounts v1 Express creation under the November 18, 2026 release `2026-11-18.endive`, the platform must choose the Stripe fee payer and negative balance liability at creation. Accounts v1 cannot change either setting afterward (lines 28, 32–36). For the two documented configurations, set `controller.stripe_dashboard.type=express`, `controller.requirement_collection=stripe` and `controller.losses.payments=stripe`. Choose `controller.fees.payer=account` to have Stripe collect fees from the connected account or `application` to have Stripe collect them from the platform. The `account` option requires Stripe loss liability (lines 13–16, 22). These fee settings exclude destination charges and separate charges and transfers. Use direct charges for Managed Risk protection and check the linked integration requirements. Stripe covers unrecoverable negative balances on the connected account only. The platform remains liable for negative balances on its own account (lines 22–26).

Approved in the independent source review.

## S2458 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v2

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-express-accounts-v2-stripe-owned-pricing-negative-balance-liability.md` → `raw/stripe-changelog-endive-2026-11-18-express-accounts-v2-stripe-owned-pricing-negative-balance-liability-2026-12-29.md`

**For “Create Express accounts with Stripe pricing and negative balance liability in Accounts v2”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release for `2026-11-18.endive` documents how Connect platforms can create Accounts v2 connected accounts with `dashboard` set to `express`. When adding the merchant configuration, set `defaults.responsibilities.losses_collector` to `stripe` and choose `fees_collector` under the same object. Use `stripe` for Stripe to collect fees from the connected account or `application` for Stripe to collect payment fees from the platform, which sets the fees it charges connected accounts. Stripe manages credit and fraud risk and covers unrecoverable connected-account negative balances in both cases. The platform remains liable for its own negative balances. Responsibilities cannot be changed later. These pricing options apply only to direct charges, which Managed Risk protection also requires (lines 9–16, 22–28). SDK users should upgrade to the corresponding SDK version. Integrations without an SDK should include `Stripe-Version: 2026-11-18.endive` in API requests. Upgrade webhook endpoint versions and test the integration, including Connect (lines 32–39).

Approved in the independent source review.

**What is a consequential limit or exception in “Create Express accounts with Stripe pricing and negative balance liability in Accounts v2” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Accounts v2 Express creation under the November 18, 2026 release `2026-11-18.endive`, platforms must choose responsibilities when adding the merchant configuration because they cannot update them later. With `dashboard` set to `express`, Stripe-owned pricing requires both `fees_collector` and `losses_collector` under `defaults.responsibilities` to be `stripe`. For platform-owned pricing with Stripe covering unrecoverable connected-account losses, use `application` for `fees_collector` and `stripe` for `losses_collector`. Neither pricing option applies to destination charges or separate charges and transfers. Use direct charges for Managed Risk protection and check the linked integration requirements. The platform still bears negative balances on its own account (lines 11–16, 22–28, 36).

Approved in the independent source review.

## S2462 · Shipping timestamps are always included on Issuing Card objects

`wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-issuing-card-shipping-timestamps-always-included.md` → `raw/stripe-changelog-endive-2026-11-18-issuing-card-shipping-timestamps-always-included-2026-12-29.md`

**For “Shipping timestamps are always included on Issuing Card objects”, which action or information is documented, who can use it and under what conditions?**

Integrators reading Issuing Card responses under Stripe’s November 18, 2026 API version `2026-11-18.endive` can expect both `shipping.shipped_at` and `shipping.delivered_at` keys in the shipping hash. They report shipment and delivery times and can be `null`. The release changes response properties from optional to required for REST, Ruby, Python, PHP and Node.js. Stripe lists the Java, Go and .NET SDKs as unaffected by this field change (lines 9–57). To adopt the version, upgrade the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 63–68).

Approved in the independent source review.

**What is a consequential limit or exception in “Shipping timestamps are always included on Issuing Card objects” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Stripe’s November 18, 2026 API version `2026-11-18.endive`, integrators must handle `null` even though both Issuing Card shipping timestamp keys are required in responses. `shipping.shipped_at` is `null` when Stripe has no recorded shipment time. `shipping.delivered_at` is `null` for undelivered or untracked shipments or when Stripe has no recorded delivery time. Check the values before using them. A `null` delivery time alone cannot establish that the card remains undelivered (lines 9–21, 65).

Approved in the independent source review.

## S2464 · Adds support for manually applying a customer balance to an open invoice

`wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-manually-apply-customer-balance-to-open-invoices.md` → `raw/stripe-changelog-endive-2026-11-18-manually-apply-customer-balance-to-open-invoices-2026-12-29.md`

**For “Adds support for manually applying a customer balance to an open invoice”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 Stripe release note captured December 29, 2026 documents how an integration using `2026-11-18.preview` can direct a customer’s available invoice credit to a specific open invoice. Create a customer balance transaction with `type` set to `applied_to_invoice` and the invoice ID in `applied_to_invoice.invoice`. Credit received after finalization can cover all or part of the outstanding amount without reissuing the invoice. `Invoice.customer_balance` reports automatic, manual and total applications (lines 1–2, 9–13, 21–22, 77–79).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for manually applying a customer balance to an open invoice” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 Stripe release note captured December 29, 2026 scopes manual application to available invoice credit and an open invoice. Credit may cover only part of the outstanding amount. Check `Invoice.customer_balance` for the amounts actually applied before assuming full coverage (lines 1–2, 9–13). For `2026-11-18.preview`, integration developers should upgrade to the corresponding SDK or send `Stripe-Version: 2026-11-18.preview` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK instructions give 72 hours to roll back the Workbench version upgrade (lines 73–82, 86–159).

Approved in the independent source review.

## S2466 · Allows updating the capture method on payment links

`wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-payment-links-update-capture-method.md` → `raw/stripe-changelog-endive-2026-11-18-payment-links-update-capture-method-2026-12-29.md`

**For “Allows updating the capture method on payment links”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 Stripe Endive release documents that API users can set `payment_intent_data.capture_method` when updating an existing Payment Link. Previously, they could set it only at creation. The update changes how Stripe captures funds for payments through that link without requiring customers to receive a replacement URL. Use the corresponding SDK version or send `Stripe-Version: 2026-11-18.endive` with direct REST requests (lines 9–13, 21, 101–103).

Approved in the independent source review.

**What is a consequential limit or exception in “Allows updating the capture method on payment links” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 capture-method update is documented for API version `2026-11-18.endive`. Integrators should check their version in Workbench, upgrade the corresponding SDK or specify `Stripe-Version: 2026-11-18.endive` on direct REST requests, upgrade webhook endpoint versions and test the integration, including Connect if used. The SDK instructions allow 72 hours to roll back the Workbench version upgrade. The change concerns the existing Payment Link’s capture setting and does not establish that already-created payments are modified (lines 9–13, 101–106, 112–117, 123–128, 134–139, 145–150, 156–161, 167–172, 178–183).

Approved in the independent source review.

## S2467 · Adds PayPay payment method support to the Accounts v2 API

`wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-paypay-payment-method-support-accounts-v2-api.md` → `raw/stripe-changelog-endive-2026-11-18-paypay-payment-method-support-accounts-v2-api-2026-12-29.md`

**For “Adds PayPay payment method support to the Accounts v2 API”, which action or information is documented, who can use it and under what conditions?**

The November 18, 2026 release (`2026-11-18.endive`) documents how Accounts v2 users can configure PayPay when creating or updating an Account for a direct merchant in Japan accepting one-time online payments in JPY. Set merchant options under `configuration.merchant.paypay_payments` and request the capability through `configuration.merchant.capabilities.paypay_payments.requested` (lines 9–16, 20, 28). Use the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 98–105).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds PayPay payment method support to the Accounts v2 API” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The November 18, 2026 Accounts v2 release (`2026-11-18.endive`) limits the documented PayPay use case to direct merchants in Japan accepting one-time online payments in JPY (lines 9–16). Check that scope before requesting `paypay_payments` on Account Create or Update. The request alone does not establish activation, and the instruction to test Connect if used does not establish connected-account eligibility (lines 14–20, 28–32, 100–105).

Approved in the independent source review.

## S2469 · Adds refund reference tracking for Bizum and UPI

`wiki/stripe-index.md` → `wiki/concepts/stripe-refunds.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-refund-destination-details-bizum-upi.md` → `raw/stripe-changelog-endive-2026-11-18-refund-destination-details-bizum-upi-2026-12-29.md`

**For “Adds refund reference tracking for Bizum and UPI”, which action or information is documented, who can use it and under what conditions?**

Stripe’s November 18, 2026 release (`2026-11-18.endive`) documents how integrators can read `reference` and `reference_status` under `Refund.destination_details.bizum` or `Refund.destination_details.upi` in Refund creation and retrieval responses and `refund.updated` or `refund.failed` events. When available, the provider-assigned ID can be shared with the customer for bank tracing, including after a failed refund (lines 9–15, 23). Stripe directs integrators to upgrade the corresponding SDK or specify `Stripe-Version: 2026-11-18.endive` on direct requests, upgrade webhook endpoint versions and test, including Connect if used (lines 71–76).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds refund reference tracking for Bizum and UPI” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

For Bizum and UPI refunds, Stripe’s November 18, 2026 release (`2026-11-18.endive`) documents read-only reference fields. The payment method provider assigns the ID, and `reference_status` can be `pending`, `available` or `unavailable`. Check that status before sharing an available `reference` with the customer for bank tracing. A reference can help trace even a failed refund, so its availability does not establish refund success (lines 9–15, 23).

Approved in the independent source review.

## S2472 · Adds support for account funding transactions on PaymentIntents

`wiki/stripe-index.md` → `wiki/concepts/stripe-account-funding-transactions.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-account-funding-transactions-on-payment-intents.md` → `raw/stripe-changelog-endive-2026-12-16-account-funding-transactions-on-payment-intents-2026-12-29.md`

**For “Adds support for account funding transactions on PaymentIntents”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture documents Stripe’s `2026-12-16.preview` public preview for eligible businesses that requested access and completed onboarding. Additional compliance and regulatory requirements apply. An integration can request card-funded transfers alongside regular payments on the same account by setting `payment_details.money_services.transaction_type` to `account_funding` when creating a `PaymentIntent` and supplying network-required sender and recipient details. After processing, check the `Charge` for account funding or standard purchase treatment (lines 2, 9–19). Use the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint API versions and test the integration, including Connect if used (lines 89–96).

Approved in the independent source review.

**What is a consequential limit or exception in “Adds support for account funding transactions on PaymentIntents” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture of Stripe’s `2026-12-16.preview` release warns that a card network can process a requested account funding transaction as a standard purchase. Even an eligible business that requested access and completed public preview onboarding must check the `Charge` after processing to determine the network’s treatment. The `account_funding` setting on `PaymentIntent` creation expresses the request. Network-required sender and recipient details and additional compliance and regulatory requirements still apply (lines 2, 11–15, 93).

Approved in the independent source review.

## S2473 · Makes the Signals API generally available

`wiki/stripe-index.md` → `wiki/concepts/stripe-signals.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-account-signals-api.md` → `raw/stripe-changelog-endive-2026-12-16-account-signals-api-2026-12-29.md`

**For “Makes the Signals API generally available”, which action or information is documented, who can use it and under what conditions?**

The December 29, 2026 capture documents general availability of the Signals API in `2026-12-16.endive`. Businesses can use Account Evaluations to assess multi-accounting and account sharing during customer registration and login. Platforms can assess connected account fraud for businesses on their platform. Integrators can record attempts and decisions with Account Activities, retrieve results and snapshots with Account Signals, and receive evaluation completion and merchant or website signal readiness events through event destinations. Listing Account Signals requires `account_details`. To adopt the release, upgrade the corresponding SDK or specify `Stripe-Version: 2026-12-16.endive` without an SDK, update webhook endpoint versions and test, including Connect if used. The note says existing previews remain supported alongside GA. It does not establish individual account access. (Lines 2–20, 27–35, 177–184.)

PASS · Pass. Lines 2–20, 27–35 and 177–184 support the documented 2026-12-16.endive release, customer and connected account risk assessments, resource roles, webhook events, listing prerequisite, upgrade conditions and continued preview support. The answer makes no claim of individual account eligibility.

**What is a consequential limit or exception in “Makes the Signals API generally available” and how should the reader handle it? If none is documented, state a practical prerequisite or boundary.**

The December 29, 2026 capture of the `2026-12-16.endive` GA release note requires integrators listing Account Signals to supply `account_details`. By default, only the latest signal per requested type is returned. Set `latest_per_type` to `false` to request history and optionally use `created` to filter by creation time. Signals more than 180 days old are excluded even when requesting history. Preview integrators upgrading to GA must also remove `login_decision` and `registration_decision` from `account_activity_details.data.type` when creating Account Evaluations to avoid request errors. The separate Account Activity creation endpoint still accepts both values. Existing preview versions remain supported according to the note. (Lines 2–5, 17–22, 29–35, 177–181.)

PASS · Pass. Lines 17–22 and 29–35 establish the required account_details parameter, latest-per-type default, optional history and creation-time filters, 180-day exclusion and the distinction between rejected decision activities in Account Evaluation creation and accepted values in separate Account Activity creation. Lines 177–181 confirm the GA version.
