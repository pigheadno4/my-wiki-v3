---
title: "Stripe: Accept an Australia BECS Direct Debit Payment"
type: source
date_ingested: 2026-05-02
date_updated: 2026-11-15
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/au-becs-debit/accept-a-payment"
raw_files:
  - "stripe-au-becs-accept-payment-2025.md"
tags: [stripe, au-becs, becs, australia, aud, checkout, elements, ios, android, react-native, payment-intents]
---

## Overview

This [[stripe]] integration guide covers accepting AU BECS Direct Debit payments through Checkout, web Elements with either the Checkout Sessions API or Payment Intents API, iOS, Android, and React Native. The detailed instructions below come from the full capture fetched **2026-05-02**. The **2026-11-07** capture at the same canonical URL is a variant index only; it lists six parameterized routes but does not reconfirm their instructions, prerequisites, SDK symbols, or payment outcomes. See [[stripe-au-becs-debit]] for the payment-method concept.

## Key takeaways from the 2026-05-02 full capture

- **Checkout:** The guide identifies Australia as the customer geography, `aud` as both supported and presentment currency, and payment, setup, and subscription modes. All Checkout line-item Prices must use `aud`. The manual configuration example includes `au_becs_debit` in `payment_method_types`; the guide also points to dynamic payment methods. Hosted and `embedded_page` examples are separate. See old raw lines 8-100.
- **Checkout Sessions API with Elements:** The server creates a Checkout Session with `ui_mode: 'elements'`, an AUD line item, and a `return_url`, then passes its client secret to the browser. The HTML/JS path uses `initCheckoutElementsSdk`, `loadActions`, a Payment Element, and Checkout's `actions.confirm()`; the React path uses `CheckoutElementsProvider` and `useCheckoutElements`. A valid customer email is required to complete the Session, but it can be supplied through `updateEmail`, Session creation's `customer_email`/`customer_account`/`customer`, or a previously validated email at confirmation. See old raw lines 178-180, 239-307, 358-455, 543-665.
- **Web Payment Intents API with Elements:** This is a distinct route. The Payment Element collects details on the client; the server determines the amount and creates an AUD PaymentIntent, optionally listing `au_becs_debit` manually, and returns its client secret. The shown client path calls `stripe.confirmPayment` with a `return_url`; a return or redirect alone does not establish the final debit result. See old raw lines 1752-1758, 1819-1929, 2029-2167, 2310-2337.
- **Mobile PaymentIntent routes:** iOS, Android, and React Native collect bank details and mandate acknowledgement on the client, create an AUD PaymentIntent on the server, and confirm on the client. The May guide's iOS prose calls the form `STPAUBECSFormView`, while its Swift code and delegate use `STPAUBECSDebitFormView`; verify the SDK symbol before implementing. The Android prose/layout use `BecsDebitWidget`, and the prose names `PaymentLauncher.confirm`. The Android example instead passes `ConfirmSetupIntentParams` and `setupIntentClientSecret` inside a PaymentIntent flow, while its testing text names `Stripe#confirmPayment()`; the guide does not resolve that executable-call inconsistency. React Native names `AuBECSDebitForm` and `useConfirmPayment().confirmPayment`. See old raw lines 721-735, 826-894, 952-1025, 1080-1094, 1160-1182, 1322-1357, 1421, 1443-1455, 1527-1531, 1556-1562, 1642-1679.
- **Saving for reuse and customer identity:** The PaymentIntent branches describe `setup_future_usage: 'off_session'` for reuse, and say BECS only accepts that value for this parameter. Their examples distinguish `customer_account` for a customer-configured Account v2 from `customer` for Customer v1. The May guide says Accounts v2 is generally available for Connect users and public preview for other Stripe users, with preview version selection for the latter; it does not establish any particular account's access. See old raw lines 193-205, 890-950, 1260-1320, 1560-1618, 1773-1787.
- **Delayed finality and mandates:** In the May PaymentIntent routes, BECS is delayed notification; a PaymentIntent typically remains `processing` for two business days after daily submission to the BECS network. `payment_intent.processing` means submission, while `payment_intent.succeeded` supports fulfillment and `payment_intent.payment_failed` reports decline. Final `debit_not_authorized`, `account_closed`, and `no_account` failures inactivate the mandate; `refer_to_customer` leaves it active. The guide recommends webhooks for final success or failure. After confirming the PaymentIntent, it tells iOS and Android implementers to share the Mandate URL; retrieval differs for API version 2022-08-01 or older. See old raw lines 1014-1054, 1377-1417, 1699-1726, 2310-2337.
- **Debit date:** The optional `target_date` is three to fifteen days in the future. A weekend, holiday, nonbusiness day, or date fewer than three business days away can shift debit to the next available business day. It operates on a best-effort basis and banks may process on different dates. The PaymentIntent section separately describes cancellation up to three business days before the configured date. See old raw lines 135-146, 708-719, 2358-2369.

## Test accounts in the 2026-05-02 capture

BSB `000000` pairs with these test accounts and tokens. The first success case is a `processing` → `succeeded` transition, not a general promise of immediate live success. The guide describes immediate sandbox webhook outcomes for test numbers, while live events follow the underlying success or failure delays. See old raw lines 114-125, 706, 1073, 1436, 2356.

| Account | Token | Documented test result |
| --- | --- | --- |
| `000123456` | `pm_auBecsDebit_success` | PaymentIntent `processing` → `succeeded`; mandate stays `active` |
| `900123456` | `pm_auBecsDebit_successDelayed` | `processing` → `succeeded` after three minutes; mandate stays `active` |
| `111111113` | `pm_auBecsDebit_accountClosed` | `account_closed`; mandate becomes `inactive` |
| `111111116` | `pm_auBecsDebit_noAccount` | `no_account`; mandate becomes `inactive` |
| `222222227` | `pm_auBecsDebit_referToCustomer` | `refer_to_customer`; mandate stays `active` |
| `922222227` | `pm_auBecsDebit_referToCustomerDelayed` | `refer_to_customer` after three minutes; mandate stays `active` |
| `333333335` | `pm_auBecsDebit_debitNotAuthorized` | `debit_not_authorized`; mandate becomes `inactive` |
| `666666660` | `pm_auBecsDebit_dispute` | `succeeded`, then an immediate dispute in the test scenario |
| `343434343` | `pm_auBecsDebit_exceedsWeeklyLimit` | `charge_exceeds_source_limit` |
| `121212121` | `pm_auBecsDebit_exceedsTransactionLimit` | `charge_exceeds_transaction_limit` |

## Detail locators

- May Checkout compatibility, modes, manual/dynamic method choices, refund and dispute notes: old raw lines 8-49, 127-146.
- May Checkout Elements HTML/JS versus React setup and historical Stripe.js/package minimums: old raw lines 239-349, 358-665.
- May iOS form-name disagreement and mandate/API-version detail: old raw lines 729-735, 826-884, 952-1025.
- May Android widget and confirmation-prose/example disagreement: old raw lines 1088-1094, 1160-1182, 1322-1357, 1421.
- May React Native collection/confirmation: old raw lines 1443-1455, 1527-1531, 1642-1679.
- May web Payment Intents API, including Payment Element and server/client boundary: old raw lines 1752-1758, 1819-1929, 2029-2167.
- May delayed outcome, mandate status, and sandbox/live distinction: old raw lines 1027-1054, 1390-1436, 1699-1745, 2310-2356.

## Related

- [[stripe-au-becs-debit]] — AU BECS method, mandates, settlement, disputes, and other integration routes.
- [[source-stripe-au-becs-set-up-payment]] — save bank details for later payments.

## Raw Sources

- [[raw/stripe-au-becs-accept-payment-2025|Full accept-payment guide fetched 2026-05-02]] — factual basis for the dated integration and test details above.

## Related raw API references

- [[raw/stripe-payments-au-becs-debit-accept-a-payment-2026-11-07|2026-11-07 variant index, navigation only]] — Checkout; Elements with Checkout Sessions API or Payment Intents API; iOS, Android, and React Native. The linked variant bodies were not captured or read here.

- [[raw/stripe-js-payment-intents-confirm-au-becs-debit-payment-2026-11-07]] — November 2026 raw reference — Confirm a BECS Debit payment.

