---
title: "Stripe — Shared Payment Tokens"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens"
raw_files:
  - "stripe-api-shared-payment-issued-token-create-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-07-29-spts-next-action-support-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-shared-payment-issued-token-2026-11-07.md"
  - "stripe-api-shared-payment-issued-token-create-2026-11-07.md"
  - "stripe-shared-payment-tokens-2026.md"
tags: [stripe, spt, shared-payment-token, agentic-commerce, payment-method, agent, seller, machine-payments]
---

## December 29, 2026 · Create a SharedPaymentIssuedToken

The December 29, 2026 issuer Create reference requires `usage_limits`, makes `payment_method` optional and marks `seller_details` as conditionally required. It does not specify when the seller details are required.

- An issuing agent calls `POST /v1/shared_payment/issued_tokens` to create a Shared Payment Issued Token. The response returns the token. The non-live example shows `active` with zero captured, which does not establish payment success.
- The `2026-12-16.endive` secret-key example first creates a US bank account PaymentMethod and supplies all three request fields. It uses `seller_details[network_business_profile]` although the parameter description names `network_id` and `external_id`. Their relationship and nested requirements remain unspecified.
- Optional `setup_future_usage=on_session` signals intended reuse while the customer is present at checkout. Optional `shared_metadata` values are visible by default to the token recipient.

On November 7, 2026, `payment_method`, `seller_details` and `usage_limits` were all documented as required (lines 63–70). On December 29, 2026, only `usage_limits` remains unconditionally required. `payment_method` is optional and `seller_details` is conditionally required, with no trigger stated (lines 63–70). The curl example changes from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the secret-key argument while retaining the same request fields (both captures, lines 19–26). The captures do not establish a version cutoff for validation changes or which omissions succeed. Both return the created token (lines 81–83).

Evidence — [[raw/stripe-api-shared-payment-issued-token-create-2026-12-29|Create a SharedPaymentIssuedToken, December 29]] · December 29, 2026, Prerequisites and Request lines 9–27, Response lines 29–59, Parameters lines 61–79 and Returns lines 81–83.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The full 2026-05-12 Stripe guide describes Shared Payment Tokens (SPTs) from both roles: an agent issues a scoped grant of a customer's payment method to a seller, and the seller receives a granted token for payment processing. That capture says SPTs are available to agents, customers, and sellers in the US; it does not establish present-day geography or account eligibility. The 2026-11-07 capture at the same base URL is a short variant index for Sellers, Agents, and Connect platforms. Its omission of detailed flows does not show that SPT functionality was removed, and the Connect variant body was not captured in this job.

- [[source-stripe-agentic-commerce-for-agents#April 2026 preview Orchestrated Commerce Agreements API]] — 2026-04-22.preview reference. Dated OCA role-specific automatic creation and manual operations.

## Seller perspective — May 2026 guide

- **Receive:** The agent grants a `shared_payment.granted_token` to the seller's Stripe profile, with usage and expiration limits. The seller guide says to have a Stripe account and create a Stripe profile before use.
- **Use:** The public-preview Node example calls `stripe.paymentIntents.create({ payment_method_data: { shared_payment_granted_token: 'spt_xxx' }, confirm: true })`. On confirmation, Stripe sets `payment_method` to a new PaymentMethod cloned from the customer's original method; the guide says later refunds and reporting behave as if that method were supplied directly. Token use or creation of this PaymentIntent is not proof of a succeeded or settled payment.
- **Retrieve:** The public-preview example uses `stripe.sharedPayment.grantedTokens.retrieve('spt_xxx')`; the guide says the response can expose usage limits and limited method details such as card brand and last four digits.
- **Test-mode simulation:** The guide's test-helper example, `stripe.testHelpers.sharedPayment.grantedTokens.create({ payment_method, usage_limits })`, simulates a granted SPT with a test payment method and limits.
- **Separate live-mode test:** The guide labels a Link CLI flow as testing a live-mode integration. It requires logging in to a personal Link account, selecting or adding a payment method, and creating a one-time spend request with `--credential-type shared_payment_token`, a business-profile `--network-id`, and `--request-approval`. This is not interchangeable with the test-helper simulation.
- **Webhook:** `shared_payment.granted_token.deactivated` means the granted token was revoked or expired and can no longer be used to create a payment.

- [[raw/stripe-api-shared-payment-granted-token-create-2026-11-07]] — Separate November test-mode Create Grant API fixture for seller-flow simulation.

- [[raw/stripe-api-shared-payment-granted-token-retrieve-2026-11-07]] — Retrieve a Granted Token by token ID. Issuing and test helpers use separate routes.

- [[raw/stripe-api-shared-payment-granted-token-revoke-2026-11-07]] — Separate seller-side test revoke helper. See Agent perspective for the issued-token revocation flow.

- [[source-stripe-api-shared-payment-granted-token-object]] — November Granted Token object and its deactivation-reason values. The May webhook guidance has its own scope.

- [[raw/stripe-changelog-dahlia-2026-04-22-shared-payment-granted-token-2026-11-07]] — 2026-04-22.preview reference. Dated preview Shared Payment Granted Token API.

## Agent perspective — May 2026 guide

- **Collect and issue:** Collect the seller's Stripe profile during onboarding. The Payment Element example uses `paymentMethodCreation: 'manual'` and `sellerDetails.networkBusinessProfile` to present buyer methods compatible with that seller, then `stripe.preparePaymentMethod({ elements })` and the server-side public-preview `stripe.sharedPayment.issuedTokens.create(...)` example. The issued token carries the seller profile and limits for currency, maximum amount, and expiration; the agent shares its ID with the seller for a transaction. The guide requires HTTPS before accepting live payments.
- **Methods in the May capture:** Its table lists cards, Link, Apple Pay, Google Pay, Klarna, and limited Affirm. The card-network footnote says Stripe might use Mastercard Agent Pay or Visa Intelligent Commerce network tokens on the agent's behalf. For Affirm, the buyer must navigate and confirm the loan-application UI; the agent might not interact with it programmatically or render it on a device browser outside its navigation control. Affirm marketing by an agent carries separate compliance guidance. The November index does not update this support list.
- **Next actions and revocation:** A seller payment can put the issued token into `requires_action` for 3DS or another customer redirect. The agent retrieves the token and presents the action; the guide's client example calls `stripe.handleNextAction(...)`. The `active` event follows completed customer action unless the token was deactivated, meaning the SPT can continue through the payment flow. The agent can revoke it, preventing seller use.
- **Agent events:** `shared_payment.issued_token.requires_action`, `.active`, `.used`, and `.deactivated` distinguish customer action, renewed token usability, seller use, and revocation/expiry. The May table defines `.used` as seller use of the SPT; it does not establish that a PaymentIntent succeeded or settled. Check payment outcome separately.

- [[raw/stripe-api-shared-payment-issued-token-2026-11-07]] — November Issued Token family and issuing operations. Seller integration uses the separate Granted Token routes.

- [[raw/stripe-api-shared-payment-issued-token-retrieve-2026-11-07]] — Retrieve an Issued Token by ID. See the Granted Token route for seller retrieval.

- [[raw/stripe-api-shared-payment-issued-token-revoke-2026-11-07]] — Revoke an Issued Token through the issuer-side API. Test grant revocation uses a separate endpoint.

- [[source-stripe-api-shared-payment-issued-token-object]] — November Issued Token status, next-action and lifecycle fields alongside the separately dated agent workflow.

- [[source-stripe-issuing-agents-programmatic-checkout]] — November 2026 Stripe guide — Pay with a Shared Payment Token from an Issuing card.

### April 2026 preview Shared Payment Issued Token

The April 22, 2026 preview introduces issuer-side `SharedPayment.IssuedToken`. The title and Impact text describe agents giving trusted sellers scoped access so sellers can make payments without directly handling sensitive customer payment information. The opening paragraph refers more generally to trusted agents making payments on behalf of customers. See [[stripe-shared-payment-tokens#Agent Flow|the agent flow]] and the separate [[source-stripe-api-shared-payment-granted-token-object|seller-side Granted Token view]].

| Issuer operation | REST path |
| --- | --- |
| Create | `POST /v1/shared_payment/issued_tokens` |
| Retrieve | `GET /v1/shared_payment/issued_tokens/{shared_payment_issued_token}` |
| Revoke | `POST /v1/shared_payment/issued_tokens/{shared_payment_issued_token}/revoke` |

The object includes `network_business_profile` for business context. Its reference fragment places it under `seller_details`. See the later [[source-stripe-api-shared-payment-issued-token-object#Example and seller fields|Issued Token seller fields]] for the separate naming and fixture evidence. Stripe says validation checks Orchestrated Commerce Agreements. The release leaves specific predicates, error behavior, entitlement, profile requiredness, and payment outcomes unspecified.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### July 2026 preview Shared Payment Issued Token next actions

The July 29, 2026 preview adds optional boolean `use_stripe_sdk` on Issued Token Create and the Issued Token object. The changelog’s overview and Impact also name Requested Delegated Checkout Session Confirm. Its REST and SDK change tables list the Issued Token object and Create bindings. (Changelog raw lines 9–15 and 23–113.)

- Set `use_stripe_sdk=true` for client-side next actions with Stripe.js or the iOS or Android SDK.
- With `use_stripe_sdk=false`, supply `return_url`. The API returns `redirect_to_url` for 3DS, with the return URL taking the customer back to the application after authentication.

The breaking change widens Issued Token `next_action.type` from `use_stripe_sdk` alone to `use_stripe_sdk` or `redirect_to_url`. Direct REST uses `Stripe-Version: 2026-07-29.preview`. The note gives no omitted-input default, missing-return-URL error or payment outcome after authentication. See [[source-stripe-agentic-commerce-for-agents#Next Actions (SPT)|Agent next actions]] for the separate workflow. (Changelog raw lines 13–36 and 115–126.)

### November 2026 Shared Payment Issued Token Create API

The [November 7 Create reference](https://docs.stripe.com/api/shared-payment/issued-token/create) documents `POST /v1/shared_payment/issued_tokens`. Supply `payment_method`, `seller_details` and `usage_limits`. The response returns the new Issued Token. Optional `setup_future_usage=on_session` signals intended later reuse while the customer is present. Optional `shared_metadata` is visible by default to the party receiving the token (raw lines 16–27 and 61–83).

The `seller_details` prose names `network_id` and `external_id`. The `2026-10-28.endive` secret-key fixture sends `seller_details[network_business_profile]` and shows an `external_id` of null. This leaves the exact relationship between these names and nested requiredness unresolved in the Create capture. The fixture supplies `usage_limits[currency]`, `usage_limits[expires_at]` and `usage_limits[max_amount]`. For nested fields, see the linked [seller details](https://docs.stripe.com/api/shared-payment/issued-token/create.md?query=seller_details) and [usage limits](https://docs.stripe.com/api/shared-payment/issued-token/create.md?query=usage_limits) schema views (raw lines 23–26 and 66–70). The fixture's setup step shows a US bank PaymentMethod and its non-live response shows an active Issued Token with zero captured. It does not establish live method eligibility or a payment outcome (raw lines 9–27, 29–59 and 63–70). See the [[source-stripe-api-shared-payment-granted-token-object|seller-side Granted Token object]] for the recipient's separate view.

## Detail locators

- Seller prerequisites, test helper, distinct live-mode Link CLI flow, PaymentIntent example, retrieval, and seller webhook: [[raw/stripe-shared-payment-tokens-2026|May full guide]], lines 8–139.
- Agent profile and payment collection, issued-token example, method table and Affirm footnotes, next actions, revocation, and agent webhooks: same May guide, lines 141–431. The Node snippets identify the public-preview SDK; they are examples, not proof of current SDK or account access.

## Related

- [[stripe]]; [[stripe-shared-payment-tokens]]; [[stripe-agentic-commerce]]; [[stripe-machine-payments]]

## Related raw API references

The [[raw/stripe-agentic-commerce-concepts-shared-payment-tokens-2026-11-07|November 7, 2026 base-URL index]] provides navigation only; these variant bodies were not read for this source update:

- [Sellers](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md?agent-seller=seller)
- [Agents](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md?agent-seller=agent)
- [Connect platforms](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md?agent-seller=connect)

- [[raw/stripe-api-shared-payment-granted-token-2026-11-07]] — November Granted Token API operation map. The dated seller guide supplies the workflow details.

## Raw Sources

- [[raw/stripe-api-shared-payment-issued-token-create-2026-12-29|December 29, 2026 · Create a SharedPaymentIssuedToken]]

- [[raw/stripe-changelog-dahlia-2026-07-29-spts-next-action-support-2026-11-07|July 29, 2026 preview Shared Payment Issued Token next actions changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-shared-payment-issued-token-2026-11-07|April 2026 preview Shared Payment Issued Token changelog]]
- [[raw/stripe-api-shared-payment-issued-token-create-2026-11-07|Create SharedPaymentIssuedToken API, captured 2026-11-07]]
- [[raw/stripe-shared-payment-tokens-2026|May 12, 2026 full seller and agent guide]]
