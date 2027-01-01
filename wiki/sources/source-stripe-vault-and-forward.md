---
title: "Stripe — Vault and Forward API"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/vault-and-forward"
raw_files:
  - "stripe-payments-vault-and-forward-2026-12-29.md"
  - "stripe-changelog-basil-2025-03-31-vault-forward-api-returns-402-2026-11-07.md"
  - "stripe-api-forwarding-forwarding-requests-create-2026-11-07.md"
  - "stripe-api-forwarding-request-2026-11-07.md"
  - "stripe-api-forwarding-request-object-2026-11-07.md"
  - "stripe-payments-vault-and-forward-2026-11-07.md"
  - "stripe-vault-and-forward-2026.md"
tags: [stripe, vault-and-forward, multiprocessor, card-forwarding, pci, adyen, braintree, worldpay, apple-pay, google-pay]
---

## December 29, 2026 · Forward card details to third-party API endpoints

Stripe inserts vaulted card details into the destination request body and forwards that request to the configured endpoint. Stripe returns a `ForwardingRequest` object containing request and response information.

- Request access through your dedicated Stripe account team and check both country eligibility lists. Confirm the exact third-party endpoint or consult the separate token vault guide. For Rewards Network card updates, keep `*` during setup and substitute the member ID on each request.
- Supply destination credentials on every request and match card placeholders to the destination’s JSON types. Forwarding HTTP `200` can accompany a destination `400`. Check the destination result and avoid capturing an already captured payment again on Stripe.

> [!warning] Contradiction
> The Apple Pay support list includes DPANs and MPANs, but the detection section says Apple Pay always uses DPANs. The guide gives no MPAN detection or replacement procedure.

On 2026-11-07 the general list included Basis Theory, Evervault, PCI Vault, TokenEx, VGS and an own-vault link. On 2026-12-29 those entries are absent and the guide directs vault integrations to separate requirements, without establishing withdrawal of support. December adds prefixed Checkout payment and token URLs, replaces TabaPay’s `[prefix]` with `api1.tabapay.net:10443`, changes Worldpay’s `paymentService` to `paymentService.jsp` and explains the existing Rewards Network wildcard (November lines 348–420, December lines 348–413). Access, wallet replacement guidance and response handling remain unchanged (both lines 31–33, 114–178 and 288–292, November line 734, December line 727).

Evidence — [[raw/stripe-payments-vault-and-forward-2026-12-29|Forward card details to third-party API endpoints, December 29]] · December 29 lines 31–108 cover access and request creation, 114–178 cover wallets, 245–249 cover outbound forwarding, 286–292 cover processor responsibilities and response handling, 346–413 list endpoints, 415–589 distinguish country requirements, 591–704 cover setup and keys, and 706–733 cover testing and logs.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Vault and Forward stores card details in [[stripe|Stripe]]’s PCI-compliant vault. The merchant server sends a ForwardingRequest that references those details. Stripe inserts the card details from its vault and forwards the request to a configured destination, such as a processor or an approved in-house token vault. The 2026-11-07 general guide limits access to businesses with a dedicated Stripe account team and directs those businesses to their team. The 2026-05-11 general guide and the separate November [third-party processor](https://docs.stripe.com/payments/forwarding-third-party-processors) and [own-vault](https://docs.stripe.com/payments/forwarding-token-vault) guides direct readers to Stripe support. These are dated instructions for the corresponding guides, and account-specific enablement remains unresolved.

- [[source-stripe-get-started-data-migrations-pan-export#November 2026 Stripe payment data export]] — Payment data export prerequisites and distinct Vault and Forward scope.

## ForwardingRequest API

- Collect card details with Payment Element or create a PaymentMethod from a custom front end. Stripe accepts a PaymentMethod even without a Customer attachment. November explicitly lists accepted `payment_method` IDs as PaymentMethod (`pm_`), card-backed Source (`src_`), Card (`card_`), and Issuing Card (`ic_`).
- The merchant server supplies the exact configured destination URL, request body, headers and destination credentials. Leave card placeholders blank and match the destination JSON type, using an empty string or numeric zero as appropriate. Stripe inserts the selected replacement values before forwarding. Card Account Updater attempts an update where enabled and available.
- Use separate idempotency keys at Stripe and the downstream API. Use a new Stripe key when changing `request.body` or `request.header` fields. The guides recommend a fresh Stripe key when retrying an error reaching the destination.
- CVC expires over time or after forwarding use. SetupIntent validation can consume it, and an expired or consumed CVC can require recollection when the destination requires it. November directs preservation and multi-processor 3DS questions to the account team.

### Create a ForwardingRequest

The [November 7, 2026 Create ForwardingRequest reference](https://docs.stripe.com/api/forwarding/forwarding_requests/create) documents `POST /v1/forwarding/requests`. It requires a configured destination `url` and a `replacements` array. The enum names four card-field replacements and `request_signature`, which calculates and replaces the request signature field (Create raw lines 11–16 and 79–100).

The parameter list labels `payment_method`, the destination `request` body and headers, and `metadata` optional. It explicitly allows forwarding a previously consumed PaymentMethod. That statement concerns reuse of the PaymentMethod and does not establish availability of an expired or consumed CVC. See the general guide's separate CVC scope above (Create raw lines 102–109).

- [[raw/stripe-changelog-acacia-2024-10-28-forwarding-api-metadata-field-2026-11-07]] — 2024-10-28.acacia reference. ForwardingRequest Create and object metadata for reconciliation.

The `2026-10-28.endive` request illustration sends a PaymentMethod, blank card fields, four replacements and destination credential placeholders. The non-live response illustrates a ForwardingRequest with masked card fields and a separate `response_details.status`. This example does not resolve the guides' response-status wording or establish payment success (Create raw lines 11–77 and 111–113).

- [[raw/stripe-changelog-acacia-2024-12-18-vault-and-forward-request-signature-replacement-2026-11-07]] — 2024-12-18.acacia reference. ForwardingRequest request_signature replacement on Create and object.

## Forwarding response and payment outcomes

Stripe documents a synchronous third-party response wait of less than one minute. It redacts identified PCI-sensitive data, stores the redacted response and returns a ForwardingRequest. Both general guides show forwarding HTTP 200 when a destination response is received, including a destination 400 whose code and message are in the forwarded response body. The illustrative object includes `response_details.status`; the specialist third-party example checks it and handles request errors separately. Both own-vault captures say the status code is passed through and give an example with upstream 400 and forwarding HTTP 200. The exact interpretation of that specialist wording remains unresolved.

Use the destination’s own result for tokenization and payment outcomes. Forwarding itself does not confirm or capture a Stripe PaymentIntent. A separate Stripe capture after a processor capture can charge twice. For a third-party authorization, handle refunds and disputes with the processor.

### March 2025 Basil Vault and Forward preconnection timeouts

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. Stripe’s Vault and Forward API returns HTTP 402 when a request times out before Stripe establishes a connection to the upstream endpoint. Stripe describes that preconnection timeout as safe to retry. Previously, upstream errors returned HTTP 502 or 504 regardless of connection status. Other upstream errors continue to use 502 or 504 at this release (changelog raw lines 9–17, 21–28).

This is the forwarding API’s HTTP response for the stated failure, separate from a received destination status and any payment result. The release does not define retry safety for other failures, how to choose an idempotency key for the retry, the timeout duration or the exact error payload. See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

### Forwarding Requests API family and retained data

The [November 7, 2026 Forwarding Requests API family](https://docs.stripe.com/api/forwarding/request) maps `POST /v1/forwarding/requests` to Create, `GET /v1/forwarding/requests/{id}` to Retrieve, and `GET /v1/forwarding/requests` to List. It describes a synchronous request to an onboarding-activated destination, with credential verification and insertion of card data from the PaymentMethod. The request returns a response or times out under Stripe's limits (family raw lines 7–21 and 27).

The family says Stripe redacts sensitive fields and headers, including authentication credentials and card numbers, before storing the request and response data in the ForwardingRequest object. It gives a 30-day retention period for those stored data and does not state when that period starts. This scope does not establish retention of the entire object, a list window, or data handling at the destination (family raw lines 21–23).

The family also says requests using the same Stripe idempotency key result in one outbound request and recommends using a key that differs from any underlying third-party idempotency key. See the separately scoped retry guidance above for a request that fails to reach the destination (family raw line 25).

### ForwardingRequest object

The [November 7, 2026 ForwardingRequest object reference](https://docs.stripe.com/api/forwarding/request/object) defines `forwarding.request`. Its object attributes say forwarding a previously consumed PaymentMethod is allowed. That does not establish available CVC. The object enum names four card replacements and `request_signature` to calculate and replace the signature field. See the wallet-specific guidance below for separate replacement fields (object raw lines 58–94).

The object documents nullable `request_context`, `request_details`, `response_details` and `url`. Context describes Stripe's request to the destination. Request and response details represent the sent request and returned response respectively, with sensitive fields redacted in each. A destination URL must be supported by the configuration (object raw lines 96–106).

The non-live example shows masked request fields, diagnostics and a nested destination status of 200. The object description does not give a signature algorithm, exhaustive redaction mechanics, or evidence of a particular processor payment or tokenization outcome (object raw lines 9–56 and 93–106).

- [[raw/stripe-changelog-acacia-2024-10-28-forwarding-api-metadata-field-2026-11-07]] — 2024-10-28.acacia reference. ForwardingRequest Create and object metadata for reconciliation.

- [[raw/stripe-changelog-acacia-2024-12-18-vault-and-forward-request-signature-replacement-2026-11-07]] — 2024-12-18.acacia reference. ForwardingRequest request_signature replacement on Create and object.

## Wallets and replacement fields

- **Standard cards and Google Pay FPAN.** Use `card_number`, `card_expiry`, `card_cvc`, and `cardholder_name` as applicable.
- **Google Pay DPAN and Apple Pay DPAN.** The guides use `network_token_number`, `network_token_cryptogram`, `network_token_expiry`, and `network_token_electronic_commerce_indicator`.
- **Apple Pay MPAN.** May lists DPAN only. November’s support list adds MPAN, while its detection prose says Apple Pay PaymentMethods always use DPAN and its field guidance only covers Apple Pay DPAN. The November guide leaves MPAN detection and replacement procedure unresolved.
- **Link.** Credentials saved through Link are excluded. Route Link card transactions to Stripe.

## Configured endpoints and key scope

Check the exact destination host and path in the dated guide, then separately check the destination country and the Stripe account’s registration country. The general guide describes HTTPS APIs with JSON or XML requests and responses. November adds Adyen Checkout v72 `payments` and `storedPaymentMethods`, Chase Orbital v4 profile, a second GMO ExecTran hostname, and Yuno sandbox and live endpoints. The lists include mixed endpoint categories. Use the separate configured [[source-stripe-forwarding-token-vault|own-vault path]] when forwarding to an in-house PCI-compliant vault.

For access and configuration the November general guide requests test account IDs and production endpoint details, including the URL, method, documentation, fields, headers, and encryption keys. Before sharing third-party API keys during configuration, encrypt them with Stripe’s Vault and Forward PGP public key. Supply destination API credentials separately on each forwarding request. Stripe retains hashed and encrypted versions of destination API keys. For a restricted Stripe key, `forwarding_request_write` is required to create requests, and `forwarding_request_read` is optional for retrieving or listing them. Incoming request headers and body are encrypted and appear as `encrypted_request` in the Dashboard.

## Detail locators

- November raw lines 31–108 cover access, collect/forward fields, CVC and idempotency. Lines 110–241 cover wallet support, detection and replacements.
- November raw lines 243–336 and 713–740 cover forwarding, response handling and logging. May raw lines 245–293 and 748–762 preserve the corresponding historical response and logging wording.
- November raw lines 338–420 enumerate configured endpoints. Lines 422–547 cover forwarding destination countries, lines 549–596 cover Stripe account registration, and lines 598–711 cover account and key setup. May raw lines 355–429 preserve the previous endpoint list.

## Related Pages

- [[stripe-vault-and-forward]] — concept and related forwarding routes
- [[stripe-payment-intents]] — PaymentIntent confirmation and capture
- [[source-stripe-forwarding-third-party]] — processor-specific integration and response example
- [[source-stripe-forwarding-token-vault]] — configured own-vault integration and response guidance
- [[source-stripe-orchestration]] — the November guide separately offers an email request for Orchestration preview at raw lines 9–22

## Raw Sources

- [[raw/stripe-payments-vault-and-forward-2026-12-29|December 29, 2026 · Forward card details to third-party API endpoints]]

- [[raw/stripe-changelog-basil-2025-03-31-vault-forward-api-returns-402-2026-11-07|March 31, 2025 Basil Vault and Forward preconnection timeout changelog]]
- [[raw/stripe-api-forwarding-forwarding-requests-create-2026-11-07|Create a ForwardingRequest, captured 2026-11-07]]
- [[raw/stripe-api-forwarding-request-2026-11-07|Forwarding Requests API family, captured 2026-11-07]]
- [[raw/stripe-api-forwarding-request-object-2026-11-07|ForwardingRequest object, captured 2026-11-07]]
- [[raw/stripe-payments-vault-and-forward-2026-11-07|2026-11-07 Vault and Forward API guide]]
- [[raw/stripe-vault-and-forward-2026|2026-05-11 Vault and Forward API guide]]
