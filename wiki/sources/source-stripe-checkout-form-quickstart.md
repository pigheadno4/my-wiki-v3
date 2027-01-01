---
title: "November 2026 Checkout Form quickstart"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/checkout/form/quickstart"
raw_files:
  - "stripe-checkout-form-quickstart-2026-12-29.md"
  - "stripe-checkout-form-quickstart-2026-11-07.md"
tags: [stripe, checkout, checkout-form, checkout-sessions, stripe-js]
---

## December 29, 2026 · Build an integration with an embedded form

Stripe’s embedded form quickstart shows how to create a Checkout Session on the server with `ui_mode=form` and use its client secret to render the form in React or JavaScript. The December guide explains how to restrict or exclude payment method types for that Session.

- Stripe uses Dashboard payment method settings by default. Pass `allowed_payment_method_types` to offer only listed types or `excluded_payment_method_types` to remove specific types (lines 31–33).
- Pass the form’s confirmation event to `confirm` as `formConfirmEvent` and catch exceptions. Handle the result on the server. Stripe recommends listening for `checkout.session.completed` and describes retrieving the Session to check payment status on the return page (lines 211–319).
- `expanded` gives a single-step checkout. The guide describes multi-step `compact` as a request-only private preview. Stripe selects the layout when omitted. Appearance API `rules` are unsupported (lines 352–363 and 444–446).

> [!warning] Disclosure and consent
> The embedded form does not support `consent_collection` (lines 69–71). You remain responsible for disclosing Stripe’s use of customer interaction data and obtaining all necessary rights and consents, including for its use of cookies and IP addresses to identify which Elements customers saw during checkout (December 29, 2026, lines 483–485).

On November 7, 2026, line 33 directed developers to `payment_method_types` for manual selection. On December 29, 2026, line 33 instead documents `allowed_payment_method_types` for an explicit list or `excluded_payment_method_types` for exclusions. Dashboard defaults remain unchanged. Neither Session creation example specifies a REST API version (both captures, lines 39–48), so the revised guidance alone establishes no version cutoff or runtime acceptance.

Evidence — [[raw/stripe-checkout-form-quickstart-2026-12-29|Build an integration with an embedded form, December 29]] · December 29, 2026, lines 31–52 cover payment method selection and Session creation. Lines 73–170 cover client setup and mounting, lines 310–327 cover redirects, server-side results and testing, and lines 483–485 cover disclosure and consent obligations.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Checkout Form quickstart

The November 7 quickstart creates a server-side Checkout Session with `ui_mode=form` and returns the Session client secret to initialize the embedded Checkout Form. The REST `mode=payment` example includes a Price, quantity, `return_url`, and an optional `integration_identifier` for measuring this integration's conversion separately. It supplies no explicit REST version header. This Form guide excludes `consent_collection` (raw lines 35–71). See [[source-stripe-api-checkout-sessions-create#UI and URLs]] for the Create reference and [[stripe-checkout#3 Hosting Modes]] for the integration routes.

> [!warning] Versioned payment-method selection
> The Form quickstart points to `payment_method_types` for manual selection (Form raw line 33). The September Checkout Session Create changelog documents HTTP `400` for that request parameter on `2026-09-30.endive` and directs integrations to dynamic payment methods or `allowed_payment_method_types` (removal raw lines 9–23 and 89). The Form server request has no explicit version header and the Endive Stripe.js browser loader is separate. The capture leaves request acceptance unverified. See [[source-stripe-payment-method-integration-options#Versioned request fields]].

### Client integration and confirmation

React passes the client secret and Stripe instance to `CheckoutFormProvider` and renders `CheckoutForm`. The separate HTML example loads the Endive script directly from `js.stripe.com`, initializes `stripe.initCheckoutFormSdk({clientSecret})`, then creates and mounts the form. The embedded iframe sends payment information to Stripe over HTTPS. Server `customer_email` prefills a non-editable field, while `defaultValues.email` is editable (lines 73–182). The script path identifies this browser example.

In both clients, pass the Form confirmation event to `confirm` as `formConfirmEvent`. The Form displays localized customer errors and the integration should catch exceptions. By default a successful payment redirects to `return_url`; `redirect: 'if_required'` skips redirects for methods that do not require one (lines 211–312). Handle the payment result server-side through webhooks and use server-side Session retrieval for payment status on the return page. The guide lists `checkout.session.completed`; verify the actual payment status before acting on it, including for methods that can finish asynchronously. See [[source-stripe-api-checkout-sessions-object#Session status and payment status]] and [[source-stripe-checkout-fulfillment#Key Takeaways]] (lines 314–327).

- [[source-stripe-js-custom-checkout]] — November 2026 Stripe guide — Elements with the Checkout Sessions API.

- [[raw/stripe-js-custom-checkout-checkout-form-get-value-2026-11-07]] — November 2026 raw reference — Get values from the embedded form.

- [[raw/stripe-js-custom-checkout-checkout-form-methods-2026-11-07]] — November 2026 raw reference — Embedded form methods.

- [[source-stripe-js-custom-checkout-confirm]] — November 2026 Stripe guide — Confirm the Checkout Session.

- [[raw/stripe-js-custom-checkout-element-events-on-cancel-2026-11-07]] — November 2026 raw reference — Cancel event.

- [[raw/stripe-js-custom-checkout-element-events-on-confirm-2026-11-07]] — November 2026 raw reference — Confirm event.

- [[source-stripe-currency-selector-element#November 2026 Checkout Form Currency Selector creation]] — November 2026 Stripe guide — Create a Currency Selector Element.

- [[raw/stripe-js-custom-checkout-form-get-currency-selector-element-2026-11-07]] — November 2026 raw reference — Get the Currency Selector Element.

- [[raw/stripe-js-custom-checkout-form-init-2026-11-07]] — November 2026 raw reference — Initialize the Embedded form SDK.

- [[raw/stripe-js-custom-checkout-get-form-2026-11-07]] — November 2026 raw reference — Get the embedded form.

### Layout and Appearance

`expanded` renders a single-step Form. `compact` is multi-step and was available by request in private preview in this capture. With no explicit layout, Stripe selects the one it determines has the best conversion (lines 352–363). Appearance supports themes and variables such as `colorPrimaryText`, with `rules` unsupported (lines 444–455).

- [[raw/stripe-js-custom-checkout-create-form-2026-11-07]] — November 2026 raw reference — Create an embedded form.

## Related Pages

- [[stripe]] and [[stripe-checkout#3 Hosting Modes]] — provider and Checkout integration routes.
- [[source-stripe-checkout-form#Key Takeaways]] and [[source-stripe-checkout-form#Layouts]] — April Form overview and layout descriptions.
- [[source-stripe-checkout-quickstart#Related]] — hosted and full embedded page quickstarts.
- [[source-stripe-api-checkout-sessions-create#UI and URLs]] — Create request scope.

## Raw Sources

- [[raw/stripe-checkout-form-quickstart-2026-12-29|December 29, 2026 · Build an integration with an embedded form]]

- [[raw/stripe-checkout-form-quickstart-2026-11-07|Checkout Form quickstart, 2026-11-07]]
