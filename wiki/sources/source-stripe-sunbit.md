---
title: "Stripe: Sunbit Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/sunbit"
raw_files:
  - "stripe-payments-sunbit-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-06-24-enables-manual-capture-for-sunbit-payments-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-sunbit-accounts-v2-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-sunbit-checkout-pmo-2026-11-07.md"
  - "stripe-payments-sunbit-2026-11-07.md"
  - "stripe-sunbit-2025.md"
tags: [stripe, bnpl, sunbit, buy-now-pay-later, consumer, us, installments, connect]
---

## December 29, 2026 · Sunbit payments

US businesses can offer single-use Sunbit installment payments to domestic US consumers for USD 60.00–19,999.99. Stripe redirects the customer to Sunbit for authorization, and the merchant receives funds on Stripe’s standard payout schedule.

- Activation is immediate and subject to review. Check prohibited merchant categories, including MCC `5262` for marketplaces, even though the guide lists Connect as supported. Customers must complete their own applications and review the terms. Merchants cannot surcharge or finance more than the delivered price, including any down payment.
- The guide lists manual capture but excludes partial capture, multicapture, overcapture, recurring payments, PaymentIntents with `setup_future_usage`, SetupIntents and off-session payments. The private preview label accompanies an unsupported mark.

> [!warning] Contradiction
> The November 7, 2026 BNPL comparison recorded manual capture as unsupported and `setup_future_usage` as supported. Both dated Sunbit guides give the opposite answers for manual capture and PaymentIntents with `setup_future_usage`. The December method guide does not resolve the difference between those references.

November 7, 2026 lines 11–21 explicitly listed merchants and Connect platforms or marketplaces and described instant provisional access. December 29, 2026 lines 11–20 omit the account-type row and describe immediate activation subject to review. Both retain possible post-activation review and Connect product support (November lines 36, 381–395 and December lines 35, 380–396). December adds a private preview label to the unsupported off-session entry and replaces the general Billing exclusion with separate exclusions for subscriptions, invoicing and Customer Portal. Neither change establishes newly available functionality.

Evidence — [[raw/stripe-payments-sunbit-2026-12-29|Sunbit payments, December 29]] · December 29, 2026 lines 11–40, 42–263, 273–304, 370–396, 399–413 and 423–427

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 guide describes single-use Sunbit buy now, pay later for domestic US consumers and US businesses, with USD 60.00–19,999.99 presentment. On desktop or mobile, the customer goes to Sunbit, creates or signs into an account, chooses 3, 6, 12 or 18 monthly installments, accepts the terms and authorizes. Sunbit and/or its partner bank decides customer eligibility and has the sole right to receive payments from Sunbit customers. Stripe acquires the merchant purchase and settles the funds to the merchant on its standard payout schedule. The depicted completed-payment flow shows immediate success notification after return. The manual-capture flow below has a separate capture step.

## Eligibility and requirements

- The November guide lists US merchants and Connect platforms or marketplaces, and supports B2C with B2B excluded. Access is initially provisional and account review may follow activation. Contact Stripe Support to appeal account rejection, offboarding or capability restrictions.
- The customer must complete their own application and review the terms. Merchants cannot surcharge. The financed amount including any down payment cannot exceed the price of goods delivered or services rendered. The business website must meet Stripe's account activation requirements.
- The May page has 213 prohibition-list bullets, including duplicates and an Other categories entry. November uses a code-keyed table with 220 listed rows, all marked Prohibited, alongside language defining Restricted MCCs separately. Compare individual codes and labels in raw. Marketplace account-type support is separate from prohibited MCC 5262 for Marketplaces.

## Capture, API and product scope

- The May 6, 2026 method guide lists no manual capture. The November method guide lists manual capture but excludes partial capture, multi-capture, over-capture, the listed authorization adjustments and recurring payments. The [June 24 Dahlia changelog](https://docs.stripe.com/changelog/dahlia/2026-06-24/enables-manual-capture-for-sunbit-payments) documents manual Sunbit PaymentIntents on `2026-06-24.dahlia`, including the Sunbit-specific capture option. It also documents a Checkout Session configuration through a create link pinned to `2026-05-27.dahlia`. In this flow, authorization precedes the merchant's explicit capture request, which must occur within the authorization window.
- The May and November cross-method BNPL API matrices list Sunbit manual capture as unsupported and `setup_future_usage` as supported. Their non-card and non-bank-debit footnote limits any supported use to `off_session`. The November Sunbit method guide lists manual capture as supported and PaymentIntents with `setup_future_usage`, SetupIntents and off-session payments as unsupported. This disagreement leaves route-specific applicability unresolved. Both method captures exclude recurring payments.
- The November product matrix lists full-page Checkout, Payment Links, embedded form, Payment Element, in-app payments and Connect as supported. It lists Express Checkout Element, Payment Method Messaging Element, Managed Payments, Billing, Invoicing, Customer Portal, Radar and Terminal as unsupported. The November API matrix lists Checkout Sessions and PaymentIntents. The May product list separately excludes Checkout setup and subscription modes and Express Checkout Element. November routes Dashboard enablement and manual method selection to their separate guidance.

- [[raw/stripe-changelog-dahlia-2026-04-22-sunbit-buy-now-pay-later-support-2026-11-07]] — 2026-04-22.dahlia reference. Dated Sunbit rollout and versioned schema coverage.

### June 2026 Dahlia Sunbit manual capture

The June 24, 2026 Dahlia changelog documents authorizing a Sunbit payment before collecting funds. Set `capture_method=manual` when creating the PaymentIntent, or set `payment_method_options.sunbit.capture_method=manual` to apply manual capture only if Sunbit is selected. After authorization, call the PaymentIntent Capture endpoint within the payment method’s authorization window. The note gives no window duration or capture outcome (changelog raw lines 9–23).

For Checkout Session Create, the Impact section sets `payment_intent_data.capture_method=manual` and directs the integration to capture later. That section links Checkout Session Create at `2026-05-27.dahlia`. The direct REST upgrade for this change uses `Stripe-Version: 2026-06-24.dahlia`. The REST table lists the `sunbit` branch in `payment_method_options` on PaymentIntent Create, Update and Confirm and on the returned PaymentIntent object. The Go and .NET binding tables list fewer surfaces (changelog raw lines 21–31, 63–73 and 77–84).

The linked Checkout version leaves the first supported version unspecified. The release gives no account eligibility, partial or multiple capture behavior, or resolution of the guide and BNPL matrix difference above. See [[source-stripe-sunbit-accept-payment#API version and manual capture|Sunbit acceptance guide]], [[stripe-bnpl#Sunbit Details|BNPL Sunbit Details]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

### June 2026 Dahlia Checkout Sunbit method options

The June 24, 2026 Dahlia Checkout changelog adds Sunbit-specific options that override the corresponding top-level Session values. `payment_method_options.sunbit.capture_method=manual` places a hold so the funds can be captured later. `payment_method_options.sunbit.setup_future_usage=none` indicates no future use of the collected payment method (changelog raw lines 9–18).

The prose covers the `POST /v1/checkout/sessions` request and `GET /v1/checkout/sessions/:id` response. The REST table lists the `sunbit` branch on Checkout Session Create `payment_method_options` and on the Session object. Direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia` (changelog raw lines 14–26 and 72–79).

The note supplies no affirmative reuse value, capture deadline, validation error or account eligibility. This release’s scope is the Checkout method-specific override. The separate [[source-stripe-sunbit#June 2026 Dahlia Sunbit manual capture|June PaymentIntent manual-capture note]] and the guide and matrix scopes above have their own evidence. See [[source-stripe-api-checkout-sessions-create#Session mode and payment methods|Checkout Session Create]], [[source-stripe-api-checkout-sessions-object#Detail locators|Checkout Session object]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

## Refunds and disputes

- **Refunds.** Submit full or partial refunds within 180 days through the Dashboard or Refunds API. Processing is asynchronous and takes up to five minutes. Refunds cannot be canceled and are never reversals. Sunbit cancels remaining scheduled payments and returns amounts already paid. Check Refund `status` or final `refund.updated` and `refund.failed` events. A failed refund restores the amount to the Stripe balance and requires an alternative refund to the customer.
- **Disputes.** May lists suspected fraud, duplicate payment and amount mismatch as reasons. November lists full disputes with partial disputes unsupported and states no set customer filing deadline. Stripe immediately withholds the disputed amount on opening. The merchant has 12 calendar days from creation to submit evidence via the Dashboard or Disputes API. The `charge.dispute.created` event notifies integrations, and the Dispute object gives `reason` and `evidence_details.due_by`. Sunbit issues a final decision within 35 calendar days of creation. No dispute fee applies, and the decision cannot be appealed. A merchant win restores the disputed amount to the Stripe balance. Otherwise the balance charge becomes permanent.
- **Fraud.** November says Sunbit covers customer fraud losses and directs merchants to promptly honor any Stripe request on Sunbit's behalf to stop or pause shipment.

## Connect and transaction identifiers

- **May 6, 2026 configuration.** The guide directs the platform and selected connected accounts to have an active `sunbit_payments` capability. The descriptor comes from the connected account for direct charges, from the platform for destination and separate charges and transfers, and from the connected account for destination and separate charges and transfers using `on_behalf_of`.
- **November 7, 2026 identifiers.** The statement shows Sunbit and a merchant identifier derived from business information or the descriptor suffix. Set a custom descriptor on the PaymentIntent before confirmation or use the account-level default. The guide links separately to Connect descriptor rules. After payment completes, expand `latest_charge` and read `latest_charge.payment_method_details.sunbit.transaction_id`.

### June 2026 preview Sunbit Accounts v2 capability

The June 24, 2026 preview changelog says `sunbit_payments` can be requested through Accounts v2. The capability had previously been available only through Accounts v1. The June changelog embeds a link to the Accounts v2 Create Merchant configuration’s `sunbit_payments` capability fragment (changelog raw line 9). Direct REST upgrade uses `Stripe-Version: 2026-06-24.preview` (changelog raw lines 17–24). See the separate [[source-stripe-api-v2-core-accounts-create#Create a configured Account|November Accounts v2 Create reference]] for local Create navigation.

The linked fragment locates the capability. The changelog supplies no request payload, exact nested input schema, Update or returned object scope, activation result or eligibility guarantee. The SDK sections give upgrade instructions without a binding changes table. See [[stripe-accounts-v2#Accounts and configurations|Accounts v2 configurations]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

## Detail locators

| Topic | May raw lines | November raw lines |
| --- | --- | --- |
| Customer flow, eligibility, limits and categories | 6–67, 69–72, 89–320, 377–381 | 7–42, 43–280, 398–412 |
| Capture, API and product matrices | 44–67 | 281–295, 371–395 |
| Refunds, disputes and liability | 322–353 | 297–369 |
| Connect configuration, identifiers and enablement | 74–87, 355–375 | 414–426 |

## Related

- [[stripe-bnpl]] — BNPL concept, capability comparisons and dated conflicts
- [[source-stripe-bnpl-overview]] — Cross-method API and product matrices
- [[source-stripe-sunbit-accept-payment]] — Separate Sunbit integration guide
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-sunbit-2026-12-29|December 29, 2026 · Sunbit payments]]

- [[raw/stripe-changelog-dahlia-2026-06-24-enables-manual-capture-for-sunbit-payments-2026-11-07|June 2026 Dahlia manual capture for Sunbit changelog]]
- [[raw/stripe-changelog-dahlia-2026-06-24-sunbit-accounts-v2-2026-11-07|June 2026 preview Sunbit Accounts v2 capability changelog]]
- [[raw/stripe-changelog-dahlia-2026-06-24-sunbit-checkout-pmo-2026-11-07|June 2026 Dahlia Checkout Sunbit method options changelog]]
- [[raw/stripe-payments-sunbit-2026-11-07|November 7, 2026 full method guide]]
- [[raw/stripe-sunbit-2025|May 6, 2026 full method guide]]
