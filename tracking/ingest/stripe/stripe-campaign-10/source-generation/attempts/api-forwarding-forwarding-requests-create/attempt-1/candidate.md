---
title: "Stripe — Vault and Forward API"
type: source
date_ingested: 2026-05-11
date_updated: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/vault-and-forward"
raw_files:
  - "stripe-api-forwarding-forwarding-requests-create-2026-11-07.md"
  - "stripe-payments-vault-and-forward-2026-11-07.md"
  - "stripe-vault-and-forward-2026.md"
tags: [stripe, vault-and-forward, multiprocessor, card-forwarding, pci, adyen, braintree, worldpay, apple-pay, google-pay]
---

## Summary

Vault and Forward stores card details in [[stripe|Stripe]]’s PCI-compliant vault. The merchant server sends a ForwardingRequest that references those details. Stripe inserts the card details from its vault and forwards the request to a configured destination, such as a processor or an approved in-house token vault. The 2026-11-07 general guide limits access to businesses with a dedicated Stripe account team and directs those businesses to their team. The 2026-05-11 general guide and the separate November [third-party processor](https://docs.stripe.com/payments/forwarding-third-party-processors) and [own-vault](https://docs.stripe.com/payments/forwarding-token-vault) guides direct readers to Stripe support. These are dated instructions for the corresponding guides, and account-specific enablement remains unresolved.

## ForwardingRequest API

- Collect card details with Payment Element or create a PaymentMethod from a custom front end. Stripe accepts a PaymentMethod even without a Customer attachment. November explicitly lists accepted `payment_method` IDs as PaymentMethod (`pm_`), card-backed Source (`src_`), Card (`card_`), and Issuing Card (`ic_`).
- The merchant server supplies the exact configured destination URL, request body, headers and destination credentials. Leave card placeholders blank and match the destination JSON type, using an empty string or numeric zero as appropriate. Stripe inserts the selected replacement values before forwarding. Card Account Updater attempts an update where enabled and available.
- Use separate idempotency keys at Stripe and the downstream API. Use a new Stripe key when changing `request.body` or `request.header` fields. The guides recommend a fresh Stripe key when retrying an error reaching the destination.
- CVC expires over time or after forwarding use. SetupIntent validation can consume it, and an expired or consumed CVC can require recollection when the destination requires it. November directs preservation and multi-processor 3DS questions to the account team.

### Create a ForwardingRequest

The [November 7, 2026 Create ForwardingRequest reference](https://docs.stripe.com/api/forwarding/forwarding_requests/create) documents `POST /v1/forwarding/requests`. It requires a configured destination `url` and a `replacements` array. The enum names four card-field replacements and `request_signature`, which calculates and replaces the request signature field (Create raw lines 11–16 and 79–100).

The parameter list labels `payment_method`, the destination `request` body and headers, and `metadata` optional. It explicitly allows forwarding a previously consumed PaymentMethod. That statement concerns reuse of the PaymentMethod and does not establish availability of an expired or consumed CVC. See the general guide's separate CVC scope above (Create raw lines 102–109).

The `2026-10-28.endive` request illustration sends a PaymentMethod, blank card fields, four replacements and destination credential placeholders. The non-live response illustrates a ForwardingRequest with masked card fields and a separate `response_details.status`. This example does not resolve the guides' response-status wording or establish payment success (Create raw lines 11–77 and 111–113).

## Forwarding response and payment outcomes

Stripe documents a synchronous third-party response wait of less than one minute. It redacts identified PCI-sensitive data, stores the redacted response and returns a ForwardingRequest. Both general guides show forwarding HTTP 200 when a destination response is received, including a destination 400 whose code and message are in the forwarded response body. The illustrative object includes `response_details.status`; the specialist third-party example checks it and handles request errors separately. Both own-vault captures say the status code is passed through and give an example with upstream 400 and forwarding HTTP 200. The exact interpretation of that specialist wording remains unresolved.

Use the destination’s own result for tokenization and payment outcomes. Forwarding itself does not confirm or capture a Stripe PaymentIntent. A separate Stripe capture after a processor capture can charge twice. For a third-party authorization, handle refunds and disputes with the processor.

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

- [[raw/stripe-api-forwarding-forwarding-requests-create-2026-11-07|Create a ForwardingRequest, captured 2026-11-07]]
- [[raw/stripe-payments-vault-and-forward-2026-11-07|2026-11-07 Vault and Forward API guide]]
- [[raw/stripe-vault-and-forward-2026|2026-05-11 Vault and Forward API guide]]
