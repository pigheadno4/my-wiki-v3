---
title: "Stripe — Gift card payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/gift-cards"
raw_files:
  - "stripe-payments-gift-cards-2026-11-07.md"
tags: [stripe, gift-cards]
---

## Overview

The November 7, 2026 guide describes a private preview for US businesses and US customers using USD closed-loop gift cards from Stored Value Solutions (SVS). Customers redeem stored value with a single business or related group. Stripe requests authorization from the provider and returns a `PaymentRecord` rather than a `Charge`. Settlement occurs outside Stripe, with no funds moving on Stripe at redemption.

## Key takeaways and detail locators

- Request preview access through an Account Executive or the listed email address. Acceptance requires an existing provider agreement and submission of provider credentials to Stripe during onboarding. The guide lists Connect and Terminal support. (L9–15, L21–78)
- For Direct API redemption, create a gift card object with the card number and PIN, which is optional for supported cards. Create a `gift_card` `PaymentIntent` and confirm it with the gift card ID as a token in `payment_method_data`. There is no redirect or customer-side authentication step. (L84–99)
- Gift card payment methods cannot be saved or attached to a `Customer`. Recurring payments and manual capture are unsupported. Individual operations can be retrieved by ID but cannot be listed. (L39–57, L79–82)
- Connect platforms use `on_behalf_of` to identify the account holding provider credentials. Platforms using destination charges or application fees must include both `ignore_transfer_data` and `ignore_application_fee` in the gift card options or confirmation fails. The example uses `2026-10-28.preview`. (L101–122)
- Platforms that need to settle with connected accounts must move funds separately. Use a transfer for underlying funds held on Stripe and arrange settlement out of band for funds held elsewhere. The guide directs platforms to Account Debit for usage fees. (L107–108)
- Disputes and chargebacks do not apply. Handle customer issues through support. Full and partial refunds are unsupported, and `POST /v1/refunds` returns an error for a gift card `PaymentIntent`. Restore value by manually reloading the original card or activating a new one. (L59–61, L124–132)
- The provider and program govern load amounts, denominations, balance limits and expiration. A past expiration date does not prevent use if the provider still honors the card. Exceeding the provider’s maximum balance on activation or reload produces `invalid_amount`. Stripe sets no separate balance cap. (L134–143, L179–181)
- For SVS, an inactive card balance check succeeds with zero balance. Other operations on inactive cards fail with `card_not_activated`. When the requested payment exceeds the remaining balance, SVS authorizes the available balance. Set `payment_method_options.gift_card.request_partial_authorization` to `if_available`. SVS supplies `previous_balance` only for `cashout`. In a sandbox, the SVS `payment_reference` on a `PaymentRecord` is not unique per transaction. (L147–152)
- Provider declines return `gift_card_declined`, a reason in `decline_code` and a `gift_card_operation` for tracing. A failed redemption may also include a raw provider-specific `network_decline_code`. Non-payment operations use a Stripe-normalized `decline_code` instead. (L154–156, L183–187)

> [!warning] Contradiction
> The generic error example shows `decline_code` as `invalid_account` and a failed `balance_check` with `failure_code` set to `card_not_activated`. The SVS section says inactive-card balance checks succeed with zero balance. The example does not identify the provider or explain the differing codes, so it does not establish an exception to the SVS rule or a mapping between the codes. (L149, L158–175)

## Related

- [[stripe]]
- [[stripe-gift-cards]]

## Raw Sources

- [[raw/stripe-payments-gift-cards-2026-11-07|payments/gift-cards · 2026-11-07]]

## Related raw API references

- [[raw/stripe-payments-gift-cards-accept-a-payment-2026-11-07|payments/gift-cards/accept-a-payment · 2026-11-07]]
