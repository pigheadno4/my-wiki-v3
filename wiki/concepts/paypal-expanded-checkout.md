---
title: "PayPal Expanded Checkout"
type: concept
category: technology
tags: [paypal, expanded-checkout, hosted-card-fields, 3d-secure, acdc, liability-shift, card-fields, javascript-sdk]
---

## PayPal Expanded Checkout

PayPal Expanded Checkout (also called Advanced Credit and Debit Card / ACDC) is a more customisable checkout integration that renders hosted card input fields directly on the merchant's page, with 3D Secure (3DS) authentication support.

## How It Differs from Standard Checkout

| Dimension | Standard Checkout | Expanded Checkout |
| --------- | ----------------- | ----------------- |
| Card entry | Via PayPal pop-up | Inline hosted fields on merchant's page |
| Branding | PayPal-branded | Merchant-branded card fields |
| 3DS | Basic | Full `liabilityShift` response |
| Sandbox requirement | Standard account | Expanded Credit and Debit Card Payments capability |

## Key Components

### Card Fields (`paypal.CardFields`)

Inline hosted input fields rendered on the merchant's page via the JS SDK:
- Cardholder name
- Card number
- Expiration date
- CVV

The December [[source-paypal-portal-v5-expanded-integrate|v5 React example]] collects postal code in a separate billing-address input and passes it through `cardFieldsForm.submit({ billingAddress })`.

The exact `@paypal/checkout-components@5.0.425` runtime independently exports a public Card Fields component and retains separate Payment Fields and Hosted Buttons interfaces. This historical implementation evidence supports the component boundary, but current Expanded Checkout capability and 3DS guidance remain authoritative for merchant integration.

### `cardFields.submit()`

The merchant's own Submit/Pay button calls `cardFields.submit()` — triggering the `createOrder` callback. This differs from Standard Checkout where clicking the PayPal button starts the flow.

### Historical Hosted Fields sample at `5409a3b`

The September 2023 `paypal-examples/paypal-sdk-server-side-integration` baseline demonstrates the older `paypal.HostedFields` surface. Its merchant server requests a client token from `/v1/identity/generate-token`; the browser loads `components=hosted-fields` with `data-client-token`, creates an order through the merchant server, submits the hosted card fields, and captures through the server after approval.

This is historical JS SDK 5.1.x evidence. It does not establish current Expanded Checkout eligibility, current Card Fields behavior, or production readiness, and the repository's broader server implementation contains validation and response-handling defects documented in [[source-github-paypal-sdk-server-side-integration]].

### React callback freshness

In `@paypal/react-paypal-js@8.9.2`, `PayPalCardFieldsProvider` and individual Card Fields proxy their callback props through a stable object. The SDK instance can therefore remain mounted while `createOrder`, `onApprove`, `onError`, and input-event callbacks read the latest React closure after component state changes. This prevents stale order quantities or stale application state without forcing the Card Fields SDK object to reinitialize.

The retained Storybook scenarios exercise changing React state across provider callbacks and each individual field's `onChange`, `onFocus`, `onBlur`, and `onInputSubmitRequest` callbacks.

### Version 9 submit options

In `@paypal/paypal-js@9.8.0`, both one-time and save-payment Card Fields sessions accept optional `submit()` options containing `name` and a billing address. The address supports address lines, administrative areas, postal code, and country code. The release identifies these fields as 3DS authentication support.

The paired `@paypal/react-paypal-js@9.3.0` Card Fields hooks pass those optional submit values through for both order IDs and vault setup tokens.

### React 10.5.0 v6 name field

`@paypal/react-paypal-js@10.5.0` adds `PayPalCardNameField` to `/sdk-v6`; core `@paypal/paypal-js@11.1.0` adds the `name` field type and optional name-field event state. This is the v6 wrapper, not the older legacy `PayPalNameField`. Render it within `PayPalCardFieldsProvider`; a one-time or save-payment hook selects and initializes the session. The README describes the name field as optional. Source: [[source-github-paypal-js]].

The retained one-time hook returns `Promise<void>` from `submit()` and stores success/failure in `submitResponse` and `error`; a resolved call alone does not prove successful payment. The accompanying story checks `submitResponse.state === "succeeded"` before a separate server capture. Its helper does not validate HTTP/capture status, so production finalization still requires server verification. The new field does not add automatic capture or establish merchant eligibility.

### Sample adoption at `bb23e7c`

The September 17, 2026 v6 sample declares React wrapper `^10.5.0` and adds `PayPalCardNameField` to one-time and save-card forms. Its one-time validation permits an absent/empty name but requires a nonempty name to be valid; number, expiry and CVV remain required. HTML recommended, 3DS and save-card examples mount a `type: "name"` component. The two HTML one-time variants replace the hardcoded postal code with `countryCode: "US"`; this is not a universal removal of postal-code requirements. Source: [[source-github-v6-web-sdk-sample-integration]].

The React save-card form does not attach that validation hook and displays success after setup-token submission without making the final payment-token request. Keep this incomplete example separate from durable vault storage; see [[paypal-vault]].

### `liabilityShift`

Returned in the `onApprove` callback after 3DS authentication. Indicates whether fraud liability has shifted from the merchant to the card issuer. Merchants use this to decide whether to capture.

### 3D Secure (3DS)

Merchant passes 3DS verification parameters in the Create Order API call. The SDK then shows the card issuer's 3DS challenge if required.

## Sandbox Requirement

Requires the **Expanded Credit and Debit Card Payments** capability enabled on the sandbox business account:

> Developer Dashboard → Apps & Credentials → App → Features → Accept payments → Expanded Credit and Debit Card Payments ✓

## Relevant Companies

- [[paypal]] — PayPal company overview

## 3DS Configuration

The [[source-paypal-portal-v5-expanded-integrate|December 26, 2026 v5 CardFields guide]] describes the Create Order verification method as a `contingencies` parameter. It limits 3D Secure support to countries with a PSD2 mandate and requires additional context through payment indicators when a payment requires SCA. Check the exact integration before selecting a parameter.

The earlier integration uses `paymentSource.card.attributes.verification.method` in the server-side Create Order payload.

- `SCA_ALWAYS` — authenticate every transaction
- `SCA_WHEN_REQUIRED` — only when required by regional mandate (PSD2 countries)

## `INSTRUMENT_DECLINED` — different handling for card vs button

When `data.card` is truthy (card payment), `actions.restart()` does **not** apply. Only use `actions.restart()` for PayPal button (`!data.card`) `INSTRUMENT_DECLINED` errors.

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-v5-expanded-integrate]] - 2026-12-26 · Expanded Checkout CardFields troubleshooting for existing JavaScript SDK v5 HTML and React integrations, including payment eligibility and server-side Orders v2 capture. Use v6 for new integrations and separate guidance for HostedFields

### Earlier entries

- [[source-paypal-portal-expanded-best-practices]] - 2026-12-26 · Expanded Checkout card authorization and stored credentials, including the MIT exception to general CVV guidance, the 24-hour idempotency limit and production webhook fulfillment

- [[source-paypal-expanded-checkout-getting-started]] — Getting started guide
- [[source-paypal-expanded-checkout-integrate]] — Full integration guide with CardFields + 3DS code samples
- [[source-github-paypal-js]] — package-qualified React wrapper source and Card Fields callback implementation
- [[source-github-paypal-checkout-components]] — package-qualified checkout runtime and Card Fields interface
- [[source-github-paypal-sdk-server-side-integration]] — historical Hosted Fields client-token, order, submit, and capture sample
