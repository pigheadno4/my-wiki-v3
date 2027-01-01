---
title: "PayPal Fastlane"
type: concept
category: technology
tags: [paypal, fastlane, guest-checkout, one-time-code, tokenization, checkout-acceleration, vault]
---

## PayPal Fastlane

PayPal Fastlane is a guest checkout acceleration product. It stores payment and shipping information against a buyer's email address and retrieves it with a one-time confirmation code — no password, no PayPal account required.

## What it is (and what it isn't)

- **Is**: a lightweight guest profile that pre-fills checkout forms
- **Is not**: a PayPal wallet or PayPal account
- **Relationship to PayPal**: Fastlane is a **separate profile** — it augments an existing PayPal integration but doesn't replace it
- **Works across merchants**: once a buyer is a Fastlane member, their info is pre-filled at any merchant with Fastlane integrated

## Two Flows

### Guest Flow (first-time buyer)

1. Buyer enters email → not found in Fastlane
2. Buyer enters payment + shipping info manually
3. In the December [[source-paypal-portal-platforms-checkout-fastlane-integrate|platform integration guide]], the server submits the single-use token when creating the Orders v2 order with `CAPTURE` intent.
4. Guests can check out without joining. The sandbox examples show profile creation when the buyer opts in and completes the transaction. Vaulting alone does not create a profile.

### Member Flow (returning Fastlane member)

1. Buyer enters email → found in Fastlane
2. Authenticate the member before retrieving saved payment and shipping details. On each checkout reload, call `triggerAuthenticationFlow()`. The SDK can restore a session or request another one-time code. See the [[source-paypal-portal-platforms-checkout-fastlane-reference|December platform reference]].
3. After successful authentication, retrieve the details for the buyer to confirm. If authentication fails or the buyer cancels, continue as a guest.
4. For the platform guide’s direct-capture example, submit the single-use token when creating the order with `CAPTURE` intent.

## Integration Pattern

```text
JS SDK (components=buttons,fastlane) + data-sdk-client-token
→ paypal.Fastlane({ styles, shippingAddressOptions, cardOptions })
→ buyer enters email → identity.lookupCustomerByEmail()
→ if member: identity.triggerAuthenticationFlow() → OTP modal
→ FastlanePaymentComponent().render() → paymentComponent.getPaymentToken()
→ POST /v2/checkout/orders with payment_source.card.single_use_token
```

### Client token (SDK init) ≠ access token (API calls)

Fastlane requires a special **client token** for SDK initialization:

```javascript
// Extra params vs regular access token:
searchParams.append("response_type", "client_token");
searchParams.append("intent", "sdk_init");
searchParams.append("domains[]", DOMAINS);
```

Required sandbox capability: **Fastlane and Vault** must be enabled in Developer Dashboard → app → Features → Accept payments.

Required env var unique to Fastlane:

```env
DOMAINS=comma-separated-domains   # domains where Fastlane will be presented
```

### v6 sample implementation at `b5f2df2`

The current v6 sample loads the Fastlane component with a browser-safe client token, looks up the buyer by email, authenticates returning members, allows saved-address selection, and obtains a single-use payment token from `FastlanePaymentComponent`. The merchant server creates the order with `paymentSource.card.singleUseToken`.

The sample README names `/paypal-api/checkout/orders/create`, but its code calls `/paypal-api/checkout/orders/create-order-for-card-with-single-use-token`. Use the implementation route when reproducing this exact baseline.

### v6 Fastlane 3DS sample at `c4333b4`

The October 30, 2026 sample commit (full additive ingest November 3) moves the existing four Fastlane files unchanged into `src/recommended/` and adds `src/advanced/threeDSecure/`. In the advanced path, both guest and member token acquisition feed `createFastlaneThreeDomainSecure()`: check `isEligible()` with the token and USD 205.00, then call `show()`. Cancellation stops submission; successful authentication with `liabilityShift` equal to `POSSIBLE` or `YES` supplies an enriched nonce to the existing single-use-token order route. Ineligible cards continue with the original token, so this is not mandatory 3DS for every payment. `threeDSRequested: true` is a demo challenge request, not guaranteed issuer behavior.

The server calculates the matching default cart independently; its implementation is unchanged and does not add server-side authentication-result enforcement. The new README explicitly calls for confirming the Orders API authentication outcome before production fulfillment. The sample proves a hosted v6 SDK invocation, not that `paypal-js` implements 3DS, a new React wrapper, tested liability shift, merchant eligibility or payment completion. Earlier member/guest history and the stale README order-route warning remain preserved. See [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].

## Key Distinctions vs PayPal Checkout / Vault

| Aspect | Fastlane | PayPal Checkout | PayPal Vault |
| ------ | -------- | --------------- | ------------ |
| Target user | Guest buyers | PayPal account holders | Any buyer |
| Authentication | Email + one-time code | PayPal login | Setup token flow |
| Profile stored at | PayPal (Fastlane profile) | PayPal account | Merchant vault token |
| Cross-merchant | Yes | Yes (PayPal account) | No (merchant-specific) |
| Password required | No | Yes | No (but requires initial consent) |

## Which Fastlane integration is this?

The [[source-github-ai-toolkit|AI Toolkit at 89ac03f]] illustrates three ways to initialize the same web product. Identify the integration by its bootstrap and server request, not by the shared `getPaymentToken()` method.

| Integration | Browser setup | Where the server sends the payment token ID |
| --- | --- | --- |
| PayPal direct v5 | `data-sdk-client-token` on the SDK script, then `paypal.Fastlane({})` | Orders v2: `payment_source.card.single_use_token` |
| PayPal direct v6 | `createInstance({ clientToken, components: ["fastlane"] })`, then `createFastlane()` | Same REST field, or `paymentSource.card.singleUseToken` in the [[source-github-v6-web-sdk-sample-integration|typed sample]] |
| Braintree Web | Gateway client token, then client, data collector and Fastlane modules | Braintree `transaction.sale` as `paymentMethodNonce`, with device data. See the [[source-braintree-docs-guides-fastlane-client-side-node|browser]] and [[source-braintree-docs-guides-fastlane-server-side-node|server]] guides. |

> [!warning] Contradiction - component names
> The toolkit's routing table associates `FastlaneCardComponent` with v5 and `FastlanePaymentComponent` with v6. Its detailed guides show `FastlanePaymentComponent` for Quick Start on both versions and disagree on the v6 card-only component. Verify the desired UI against the target SDK before migrating. See [[source-github-ai-toolkit]].

> [!warning] Contradiction - raw JSON versus SDK object
> [[source-github-ruleshub|RulesHub at f46b10a]] mixes `payment_source` with `singleUseToken` in a raw `fetch` body. The v4 migration pack, the toolkit and [PayPal's REST example](https://developer.paypal.com/platforms/checkout/fastlane/integrate) use `payment_source.card.single_use_token`. The camelCase form in the [[source-github-v6-web-sdk-sample-integration|Node sample]] belongs to the typed SDK object, not the HTTP body.

## Braintree Adapter Error Boundary

The independent `braintree-web@3.145.0` adapter still depends on `@paypal/fastlane-sdk-loader@1.2.1`. Its load/initialization catch now preserves existing Braintree errors; other errors become `FASTLANE_SDK_LOAD_ERROR` with the original error under `details.originalError`. This improves adapter diagnostics, not Fastlane eligibility or the delegated identity/payment flow. Braintree processing must not be inferred to use the direct PayPal Orders API pattern above. Source: [[source-github-braintree-web]].

## Relevant Companies

- [[paypal]] — PayPal company overview

> [!info] Fastlane availability by guide
> The July references limited payers to the US. Their December versions omit that FAQ. For platform integrations, the December [[source-paypal-portal-platforms-checkout-fastlane-integrate|integration guide]] lists desktop and mobile web markets, including Canada and the US. Check the integration before applying that list to the [[source-paypal-portal-v5-fastlane-reference|v5 route]] or the [[source-paypal-portal-platforms-checkout-fastlane-reference|platform reference]].

## Sources

- [[source-paypal-portal-v5-fastlane-reference]] - 2026-12-26 · Fastlane reference on the v5 route for checkout troubleshooting, session restoration and reauthentication, vaulting limits and WCAG requirements, including guest fallback without profile creation when Fastlane is disabled in the PayPal dashboard
- [[source-paypal-portal-v5-fastlane-upgrade]] - 2026-12-26 · BETA JavaScript SDK v5 Fastlane upgrade guide for existing Orders v2 integrations, with authentication before saved-detail retrieval, quickstart for guest payment and billing collection in PayPal integrations and the existing card flow for guest collection in card integrations, subject to business account eligibility for production
- [[source-paypal-portal-platforms-checkout-fastlane-3d-secure]] - 2026-12-26 · Platforms Fastlane 3D Secure guide for JavaScript SDK v5 and Orders v2, including the one-attempt Orders limit, SDK retries and server-only enrollment status
- [[source-paypal-portal-platforms-checkout-fastlane-getstarted]] - 2026-12-26 · Platforms Fastlane setup guide for guest and member checkout, sandbox Fastlane and Vault enablement, server-generated JS SDK client tokens with root domains only, and the Orders v2 upgrade required first for existing integrations
- [[source-paypal-portal-platforms-checkout-fastlane-integrate]] - 2026-12-26 · Platforms Fastlane integration with JavaScript SDK v5 for quick start and flexible checkout, member authentication before saved-data retrieval, guest fallback and server-side Orders v2 creation
- [[source-paypal-portal-platforms-checkout-fastlane-reference]] - 2026-12-26 · Unversioned Platforms Fastlane reference for checkout reload authentication, single-use tokens and profile changes that require server-side token and address submission through Orders v2

- [[source-braintree-docs-guides-fastlane-setup-integration]] - collected unversioned Braintree website setup page for Sandbox-account creation, Account Settings enablement, CSP-update orientation and the client-side next-step route; not SDK-version, saved-method/profile lifecycle, current eligibility, deployed client/server behavior or payment-execution evidence

- [[source-braintree-docs-guides-fastlane-server-side-node]] - unversioned Braintree Node-routed server-side guide for root-domain-qualified client-token generation and payment-time shipping-profile updates, with Braintree SDK and GraphQL material-input, device-data and success-conditioned vault-option locators; examples are not direct PayPal Orders API, current eligibility, Vault-outcome or payment-execution evidence

- [[source-braintree-docs-guides-fastlane-client-side-node]] - collected Braintree website client-side integration guide at the `/node` route for same-version Web `3.120.0`+ initialization, email lookup/authentication and guest fallback, conditional watermark/compliance notice, member/guest payment-component rendering, the example's payment-token plus previously captured device-data handoff to the merchant server to complete checkout, and the separate statement that the payment token can be used like a `paymentMethodNonce` for Transact or Vault; browser HTML/JavaScript guidance, not a Node runtime implementation, current eligibility, direct PayPal Orders API, or payment/Vault outcome evidence

- [[source-braintree-docs-guides-fastlane-overview]] - collected unversioned Braintree website overview for Fastlane identity, guest versus authenticated-profile framing, merchant integration conditions and the snapshot country matrix; not current availability, eligibility, exact-version GitHub or payment-execution evidence

- [[source-braintree-docs-guides-fastlane-faq]] - collected unversioned Braintree FAQ for provisioning/disablement diagnostics, guest fallback, token lifetime and refresh, delivery/pickup controls, CSP guidance, integration-pattern responsibilities and an unresolved internal vaulting contradiction; not current eligibility, country-support, compliance or payment/Vault-outcome evidence

- [[source-braintree-docs-guides-fastlane-appendix]] - collected unversioned Braintree Fastlane appendix for profile-field priority, client-returned payment-token lifetime, transaction-time vaulting limitations, allowed-location input and checkout-reload authentication guidance; preserves the captured vault-ordering inconsistency and does not identify an SDK version or environment

- [[source-braintree-docs-guides-fastlane-best-practices]] - collected unversioned Braintree website best-practices guide for guest/member checkout UX, refresh authentication, server-side profile-change handoff and accessible styling; recommendations are not runtime or payment guarantees

- [[source-braintree-docs-guides-fastlane-testing-go-live]] - unversioned Braintree website checklist for Sandbox Fastlane guest/member scenarios, profile-update cases, OTP and test-card fixtures; expected checklist outcomes do not establish production eligibility or payment success

- [[source-braintree-docs-guides-fastlane-advanced-option]] - Braintree Fastlane advanced-options route for conditional saved-card versus card-field rendering, client payment-token/device-data handoff to merchant-server processing, shipping and store-pickup safeguards, and optional vaulting; not direct PayPal Orders API or payment-outcome evidence

- [[source-braintree-docs-guides-fastlane-flexible-payment]] - collected Braintree website guide to the client-side Flexible Integration, where the merchant owns guest billing collection, member card/address rendering and selector state, and Card Component token acquisition; preserves SDK-version, authentication, Sandbox OTP, missing-profile-data and token-versus-payment-execution boundaries

- [[source-paypal-fastlane-getting-started]] — How Fastlane works: guest/member flows, swimlane diagram, Node.js setup
- [[source-github-v6-web-sdk-sample-integration]] — current browser-token, identity, address, and single-use-token sample
- [[source-github-braintree-web]] - independently versioned Braintree loader and error boundary
