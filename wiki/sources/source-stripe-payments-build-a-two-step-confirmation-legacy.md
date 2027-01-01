---
title: "Stripe — Build Two-Step Confirmation (Legacy)"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/build-a-two-step-confirmation-legacy"
raw_files:
  - "stripe-payments-build-a-two-step-confirmation-legacy-2026-12-29.md"
  - "stripe-payments-build-a-two-step-confirmation-legacy-2026-11-07.md"
tags: [stripe, payment-intents]
---

## December 29, 2026 · Build two-step confirmation

Stripe’s unsupported legacy web integration lets customers review an order or merchants run validations after collecting payment details and before confirming a PaymentIntent. Stripe recommends migrating older `createPaymentMethod` integrations to Confirmation Tokens.

- The client calls `elements.submit()` before `stripe.createPaymentMethod`. The server example creates a PaymentIntent with the PaymentMethod ID and expands `payment_method` for review. After customer approval, the client calls `stripe.confirmPayment` with the Intent’s client secret and a `return_url`. The summary example returns only the payment method type, so it leaves delivery of the client secret unspecified.
- The legacy path excludes BLIK and ACSS pre-authorized debits. For BLIK, Stripe directs developers to confirm payments on the server with `ConfirmationToken` objects. For `customer_balance` with dynamic payment methods, create the PaymentIntent on the server with a customer-configured Account or Customer and return its `client_secret` to the client.
- Use the created PaymentMethod immediately to confirm a PaymentIntent or SetupIntent and attach it to a Customer for future reuse. For optional saved methods, the December guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version in code.

On November 7, 2026, Stripe excluded BLIK without giving a BLIK-specific alternative and named only Connect users for Accounts v2 general availability (lines 37 and 261). On December 29, 2026, it explicitly directed BLIK integrations to server-side confirmation with `ConfirmationToken` objects and included Global Payouts alongside Connect (lines 37 and 263). The revised review example uses consistent Express request and response names, fixes `expand`, sends a JSON request header and returns the payment method type (November 7, lines 549–588, December 29, lines 546–587). These example corrections document no change to the payment confirmation contract.

Evidence — [[raw/stripe-payments-build-a-two-step-confirmation-legacy-2026-12-29|Build two-step confirmation, December 29]] · December 29, 2026 — Deprecated, lines 9–15. Enable payment methods, lines 35–41. Accounts v2, lines 261–267. PaymentMethod creation, lines 405–460 and 495–519. Review and confirmation, lines 534–622.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide documents an unsupported web checkout integration for historical reference. The client creates a PaymentMethod from the Payment Element, the server uses its ID to create a PaymentIntent and prepare an optional order review, and the client confirms the payment after customer approval. Stripe recommends that older `createPaymentMethod` integrations consult its newer two-step guide and migrate to Confirmation Tokens.

## Key takeaways and detail locators

- **Prerequisites** — `Set up Stripe`, `Enable payment methods` and `Collect payment details [Client-side]`. The integration requires a Stripe account and at least one enabled payment method to create a PaymentIntent. Live checkout requires HTTPS, although testing can use HTTP. Stripe advises against nesting the Payment Element in another iframe because redirects can conflict. The HTML and JavaScript guide directs merchants to load Stripe.js directly from js.stripe.com without bundling or self-hosting it.
- **Payment method restrictions** — `Enable payment methods`. This path excludes BLIK and ACSS pre-authorized debits. Client-side deferred Intent creation cannot use `customer_balance` with dynamic payment methods. For that combination, create the PaymentIntent on the server with a customer-configured Account or Customer and return its `client_secret` to the client.
- **Deferred collection** — `Collect payment details [Client-side]` and `Optional: Additional Elements options [Client-side]`. The HTML and JavaScript and React examples initialize Elements with `mode: 'payment'`, amount, currency and `paymentMethodCreation: 'manual'`. Mode, amount and currency influence which methods appear. Align Elements options with the corresponding Intent creation and confirmation parameters to avoid unexpected behavior or errors. When the Payment Element renders before Intent creation and the payment amount is zero, Stripe suppresses US bank account microdeposit verification.
- **Card installments** — `Optional: Additional Elements options [Client-side]`, card installments row. Manually enabling the installment selection UI outside Dashboard payment method management requires `mode='payment'` and explicit `allowedPaymentMethodTypes`. That option is incompatible with `paymentMethodCreation='manual'`.
- **PaymentMethod creation and reuse** — `Create a PaymentMethod [Client-side]`. On submission, both client examples call `elements.submit()` for validation and wallet collection before `stripe.createPaymentMethod`, handling immediate errors at each step. The guide requires immediate use of the created PaymentMethod to confirm a PaymentIntent or SetupIntent and attachment to a Customer for future reuse.
- **Review and confirmation** — `Show the payment method details on the confirmation page` and `Submit the payment to Stripe`. The browser sends the PaymentMethod ID to the server. The Node.js example illustrates creating a PaymentIntent with that ID and expanding `payment_method` to derive a review summary. After customer approval, the client calls `stripe.confirmPayment` with the PaymentIntent client secret and `return_url`, displaying immediate confirmation errors. An intermediate authorization page may precede the return URL. Successful card payments redirect by default. Setting `redirect` to `if_required` limits redirects to redirect-based methods.
- **Optional saved methods** — `Enable saving the payment method in the Payment Element`. The server creates a CustomerSession with `customer` for a Customer or `customer_account` for a customer-configured Account and enables the Payment Element component. Elements uses the CustomerSession client secret to access saved methods. In the checkbox flow, Stripe.js controls `setup_future_usage` and `allow_redisplay` according to the customer's choice. Explicit `setup_future_usage` overrides the default save behavior and can save the method without an explicit checkbox selection. The guide says to omit `payment_method_save_usage` from that transaction.
- **Accounts v2 eligibility** — `Use the Accounts v2 API to represent customers`. The capture describes general availability for Connect users and public preview for other Stripe users. Preview participants must specify a preview version in code.
- **Customer disclosure** — `Disclose Stripe to your customers`. Stripe describes collecting Elements interaction data, including cookies and IP addresses, for service delivery, fraud prevention and improvement. The merchant is responsible for disclosure and obtaining the necessary rights and consents.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-payments-build-a-two-step-confirmation-legacy-2026-12-29|December 29, 2026 · Build two-step confirmation]]

- [[raw/stripe-payments-build-a-two-step-confirmation-legacy-2026-11-07|payments/build-a-two-step-confirmation-legacy · 2026-11-07]]
