---
title: "Stripe — Create a PaymentIntent before collecting payment details"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/accept-a-payment-intent-first"
raw_files:
  - "stripe-payments-accept-a-payment-intent-first-2026-11-07.md"
tags: [stripe, payment-intents]
---

## Overview

The November 7, 2026 web guide covers intent-first checkout in HTML and JavaScript or React. The server determines the amount and creates a PaymentIntent before the browser renders the Payment Element. The browser initializes Elements with the Intent’s client secret, confirms payment and displays the resulting status. Verified server webhooks drive fulfillment. The guide also covers saved payment methods, wallet prerequisites, amount updates and payment-method-specific redirects. Stripe recommends the Payment Element with Checkout Sessions for most new integrations.

## Key takeaways and detail locators

- **Integration choice** — `Create a PaymentIntent before collecting payment details` and `Choose your integration`. Payment Intents require the merchant to build and maintain more checkout logic. The linked deferred alternative displays the Payment Element first and creates the Intent when the customer submits the form.
- **Server creation** — `Protect your secret key` and `Create the PaymentIntent`. Keep the secret API key in a server environment variable or secrets manager and out of code, including tests. Determine the price on the server and create the Intent with `amount` and `currency`. The guide says `automatic_payment_methods` is optional and enabled by default in the latest API version, without naming that version. Eligibility depends on factors including amount, currency and payment flow. Manage enabled methods in the Dashboard or specify `allowed_payment_method_types` to override the selection.
- **Browser initialization** — `Retrieve the client secret`, `Set up Stripe.js`, `Add the Payment Element to your payment page` and `Add and configure the Elements provider to your payment page`. Deliver the Intent’s client secret through a server endpoint or server-rendered form. Expose it only to the customer, never log it or embed it in merchant-built URLs. Use the publishable key and pass `clientSecret` to Elements. The HTML path loads Stripe.js directly from `js.stripe.com` without bundling or self-hosting. React uses `loadStripe` outside render and passes its promise to the Elements provider.
- **Checkout page** — `Collect payment details [Client-side]` and `Collect addresses`. Live checkout requires HTTPS. General testing can use HTTP, subject to the stricter wallet requirements below. Avoid nesting the Payment Element in another iframe because some methods need redirects. An enclosing iframe accepting Apple Pay or Google Pay must set `allow="payment *"`. The Payment Element collects only necessary billing address details by default. Use the Address Element or a custom form when a full address is needed.
- **Saved methods** — `Enable saving the payment method in the Payment Element`. For optional saving and redisplay, create a CustomerSession on the server alongside the Intent, identify the customer with `customer_account` for a customer-configured Account or `customer` for a Customer, and enable the `payment_element` component and desired features. Pass both client secrets to Elements. If CustomerSession creation fails, handle the error and omit its optional secret.
- **Saving precedence** — `Enable saving the payment method in the Payment Element`. Enabling `payment_method_save` displays a consent checkbox. At confirmation Stripe.js uses the selection to control `setup_future_usage` on the Intent and `allow_redisplay` on the PaymentMethod. Explicit `setup_future_usage` overrides the default and saves the method even without an affirmative checkbox selection. Do not combine it with `payment_method_save_usage` in the same transaction. `Enforce CVC recollection` and `Detect the selection of a saved payment method` cover optional card CVC checks and the Payment Element `change` event.
- **Account availability** — `Use the Accounts v2 API to represent customers`. The guide describes Accounts v2 as generally available for Connect users and in public preview for other Stripe users. Preview participants must specify a preview version in code. The ACH Account creation example uses `2026-10-28.preview`.
- **Link and amount changes** — `Optional: Link in your checkout page [Client-side]` and `Optional: Fetch updates from the server [Client-side]`. The default card form includes a Link prompt. Stripe recommends passing an available customer email, or the Payment Element can collect it. After changing an Intent’s amount on the server, call `elements.fetchUpdates()` to refresh the displayed amount and keep wallet payment sheets in sync.
- **Apple Pay and Google Pay** — `Apple Pay and Google Pay`, `Regional Testing` and `Collect wallet information`. Display depends on enabled card payments and the customer’s environment. Enable the wallets in payment method settings, register the domain and use HTTPS in development and production. Apple Pay is enabled by default. At the start of submission, call `elements.submit()` for validation and native wallet authorization. Handle any submission error and stop before confirmation.
- **India restrictions** — `Regional Testing`. India-based Stripe accounts do not support Google Pay. For accounts based outside India, customers with Indian IP addresses can test Google Pay in a sandbox but cannot use it live. Apple Pay does not display for Indian IP addresses in any mode.
- **Confirmation and return** — `Submit the payment to Stripe [Client-side]`. Call `stripe.confirmPayment` with the Elements instance and `confirmParams.return_url`. Display immediate errors. Some methods first redirect to an authorization site. Successful cards redirect by default, and `redirect: 'if_required'` can suppress that card redirect. Stripe supplies `payment_intent` and `payment_intent_client_secret` as return query parameters. The examples use `stripe.retrievePaymentIntent` with the returned secret and display success, pending payment or a retry prompt for `requires_payment_method`.
- **BLIK and QR codes** — `BLIK` and `QR code payment methods`. Closing the authorization or QR modal normally redirects to `return_url`. The server-side return handler must distinguish `succeeded` from `requires_action`, which can mean the customer closed the modal without authorizing or paying. For QR methods, `redirect=if_required` can suppress the redirect on modal closure.
- **Cash App Pay** — `Mobile web app element` and `Desktop web app element`. Mobile redirects to Cash App live or a sandbox test page, then returns after completion even with `redirect=if_required`. Desktop uses a QR modal. Live checkout returns as soon as the customer is redirected to Cash App, while sandbox users can approve or decline first. Desktop modal closure redirects unless suppressed with `redirect=if_required`. Check for `succeeded`, `requires_payment_method` and `requires_action` on return.
- **Fulfillment** — `Handle post-payment events [Server-side]`. Verify webhook signatures and rely on server events because browser callbacks can be interrupted or manipulated. Confirm and fulfill on `payment_intent.succeeded`. Communicate a pending payment on `payment_intent.processing`, which can later lead to `payment_intent.succeeded` or `payment_intent.payment_failed`. Offer another attempt after a pending payment fails.

> [!warning] Contradiction
> The November guide allows merchants to consider fulfilling digital goods while payment is still processing. Waiting for verified success remains the general guidance for delayed payments, but the historical concept’s unconditional instruction to wait omits this option. Processing can still end in failure.

- **ACH Direct Debit** — `ACH Direct Debit` and `Test ACH Direct Debit`. Create a customer-configured Account or Customer and specify its ID when creating the PaymentIntent. The Payment Element permits only `automatic` or `instant` as the selected verification method. The separate manual-entry microdeposit test scenario does not establish another selectable verification value.
- **Additional method requirements** — `Affirm`, `Afterpay (Clearpay)` and `PayPal`. Enable Affirm and Afterpay/Clearpay in the Dashboard. Both require a shipping address. The Afterpay example includes it at Intent creation. PayPal requires domain registration.

> **Warning** — The Affirm prose requires shipping when creating the PaymentIntent, while both browser examples supply it through `confirmParams.shipping` at confirmation. The capture does not resolve whether confirmation alone satisfies the creation requirement.

- **Testing** — `Test your integration`. The guide describes checking the Dashboard transaction and confirming that the webhook endpoint processed `payment_intent.succeeded` for a successful test. Its card, wallet, bank, voucher and method-specific scenarios describe test outcomes and timings only.
- **Customer disclosure** — `Disclose Stripe to your customers`. Stripe describes collecting Elements interaction data, including cookies and IP addresses, for service delivery, fraud prevention and improvement. The merchant is responsible for disclosure and obtaining the necessary rights and consents.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-payments-accept-a-payment-intent-first-2026-11-07|payments/accept-a-payment-intent-first · 2026-11-07]]
