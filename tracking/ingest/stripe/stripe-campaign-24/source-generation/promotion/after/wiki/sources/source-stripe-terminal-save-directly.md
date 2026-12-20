---
title: "Stripe Terminal: Save Directly Without Charging"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/saving-payment-details/save-directly"
raw_files:
  - "stripe-changelog-basil-2025-03-31-terminal-mobile-wallets-setup-intents-error-code-2026-11-07.md"
  - "stripe-api-terminal-readers-process-setup-intent-2026-11-07.md"
  - "stripe-terminal-save-directly-2025.md"
tags: [stripe, stripe-terminal, saved-payment-methods, generated-card, setup-intents, allow-redisplay, compliance]
---

## Summary

The 2026-05-01 [[stripe]] Terminal guide describes saving details from a present card or mobile wallet for online reuse without charging, using a SetupIntent. The 2026-11-07 capture retains that purpose and indexes the Server-driven, JavaScript, iOS, Android, and React Native variants. The variant bodies are outside that capture. The integration details below come from the 2026-05-01 guide.

## Key Takeaways

- **CNP reuse**. Charges using a reusable `generated_card` are card-not-present (CNP). Card-present liability shift and pricing do not apply.
- **Card networks**. The guide lists Visa, Mastercard, Amex, Discover, and co-branded Interac, eftpos, and girocard. Co-branded Interac must be inserted into a reader and is unsupported by Tap to Pay. The guide excludes single-branded Interac, eftpos, and girocard.
- **Setup flow**. Create or retrieve the customer. Server-driven and JavaScript integrations create the SetupIntent on the server with `card_present` in `payment_method_types`. JavaScript passes its client secret to the client. iOS, Android, and React Native can create through the SDK or create on the server and retrieve through the SDK using the client secret. Obtain the customer’s explicit consent before collecting encrypted payment details through the reader and confirming the SetupIntent.
- **Consent and `allow_redisplay`**. The historical deadlines for replacing `customer_consent_collected` were March 31, 2025 for non-React Native integrations and September 30, 2025 for React Native. Use the consent-appropriate value, `always` for display in any checkout flow or `limited` for restricted display. The guide calls for opt-in terms, written agreement records, and use only for the agreed purpose. See the Compliance section of the 2026-05-01 guide for off-session terms.
- **`usage=on_session`**. The guide specifies this setting for checkout-only reuse.
- **Accounts v2**. At the 2026-05-01 capture, Stripe recommended customer-configured Account objects for most use cases. Accounts v2 was generally available for Connect users and in public preview for other Stripe users, with a preview version required for preview users.

## SDK Compatibility

| Integration | Reader models named for this variant | Collection and confirmation in the 2026-05-01 guide |
| --- | --- | --- |
| Server-driven | BBPOS WisePOS E, Stripe Reader S700/S710 | The `process_setup_intent` endpoint handles both steps |
| JavaScript | Unspecified | Separate `collectSetupIntentPaymentMethod` and `confirmSetupIntent` calls |
| iOS | Unspecified | SDK 5.0.0 combines both steps in `processSetupIntent` |
| Android | Unspecified | SDK 5.0.0 combines both steps in `processSetupIntent` |
| React Native | Unspecified | SDK 0.0.1-beta.29 offers combined `processSetupIntent`. The guide also documents separate collection and confirmation |

The platform sections of the 2026-05-01 guide contain their respective cancellation examples. For separately documented iOS and Android SDK 6.0.0 consent and model migrations, see [[stripe-terminal-save-payment-details]].

### November 2026 Terminal Process SetupIntent API

The [November 7 Reader reference](https://docs.stripe.com/api/terminal/readers/process_setup_intent) documents `POST /v1/terminal/readers/{id}/process_setup_intent` to initiate a SetupIntent on a Reader. The Reader ID, SetupIntent ID, and `allow_redisplay` are required. `allow_redisplay` controls saved-method display in a checkout. `always` allows display across checkout flows and `limited` restricts it. The reference describes `unspecified` as the value for payment methods whose redisplay setting was never set, while the request still requires the field. Follow the consent workflow described above (Process SetupIntent raw lines 5–7 and 58–76).

Optional `process_config` supplies setup-specific overrides such as MOTO and customer cancellation. The `2026-10-28.endive` sample uses `allow_redisplay=always` and illustrates an updated, non-live simulated Reader with `action.type=process_setup_intent` and `action.status=in_progress`. The returned Reader does not demonstrate a completed setup (Process SetupIntent raw lines 9–56 and 78–83).

- [[raw/stripe-changelog-acacia-2024-09-30-terminal-remove-customer-consent-require-allow-redisplay-2026-11-07]] — Acacia Terminal consent and allow_redisplay migration.

## Retrieving the generated_card

After successful setup, the SetupIntent status is `succeeded`. Check `SetupAttempt.payment_method_details.card_present.generated_card` for the reusable `card` PaymentMethod. The value can be empty for unsupported methods. The `card_present` PaymentMethod in `SetupIntent.payment_method` represents the physically presented instrument and cannot be charged online.

Attach an available `generated_card` to the Customer before reuse. It attaches automatically after successful setup when the Customer was supplied at SetupIntent creation. Otherwise, attach it in a separate call. Expand `latest_attempt` on the SetupIntent or list the Customer’s attached PaymentMethods with `type: 'card'`.

## Mobile Wallets

- Saved mobile wallets are off-session only and their `generated_card` has `allow_redisplay=limited`.
- Pass `off_session=true` at PaymentIntent confirmation for a saved mobile wallet charge.
- If the customer is present in the checkout flow, use Apple Pay or Google Pay to prompt for payment method presentment.

### March 2025 Basil Terminal mobile wallet setup error

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. It adds `setup_intent_mobile_wallet_unsupported` when setup confirmation fails because the presented payment method is a mobile wallet. The release describes the failure as a SetupAttempt confirmation in its opening and as a SetupIntent confirmation in its impact text (changelog raw lines 9–13, 61–68).

The REST enum row lists `SetupAttempt.setup_error.code`, `SetupIntent.last_setup_error.code`, `PaymentIntent.last_payment_error.code`, `Invoice.last_finalization_error.code` and `StripeError.code`. The row lists schema locations without establishing the same runtime failure on every listed object. SDK binding coverage is separate (changelog raw lines 17–57). The note gives no brand or Reader eligibility, example error response or retry rule. The successful saved-wallet reuse path above has its own scope. See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## See Also

- [[stripe-terminal-save-payment-details]] — concept page
- [[source-stripe-terminal-save-payment-details]] — overview source

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-terminal-mobile-wallets-setup-intents-error-code-2026-11-07|March 31, 2025 Basil mobile wallet setup error changelog]]
- [[raw/stripe-api-terminal-readers-process-setup-intent-2026-11-07|Terminal Process SetupIntent API, captured 2026-11-07]]
- [[raw/stripe-terminal-save-directly-2025|Stripe Terminal integration guide captured 2026-05-01]] — five platform bodies

## Related raw API references

- [[raw/stripe-terminal-features-saving-payment-details-save-directly-2026-11-07|Stripe Terminal save-directly platform variant index captured 2026-11-07]]
