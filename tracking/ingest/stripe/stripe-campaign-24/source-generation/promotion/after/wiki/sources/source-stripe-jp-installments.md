---
title: "Stripe: Japan Card Installments (分割払い)"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/jp-installments"
raw_files:
  - "stripe-changelog-basil-2025-06-30-add-jp-installments-plan-types-2026-11-07.md"
  - "stripe-payments-jp-installments-2026-11-07.md"
  - "stripe-jp-installments-2025.md"
tags: [stripe, japan, installments, jpy, bonus-payments, visa, mastercard, jcb]
---

## Overview

Stripe's May 1 and November 7, 2026 captures describe Japanese credit-card installments (分割払い): the customer splits a purchase over billing statements while the card issuer extends credit and collects installments. A Japan Stripe account can use the Payment Intents and Payment Methods APIs for eligible JPY transactions on credit cards issued in Japan. The November property label says **Card issuing country: Japan** where May said **Customer locations: Japan**; both captures already require a Japanese-issued credit card. See [[stripe]], [[stripe-jp-installments]] and [[stripe-installments]].

## Key takeaways

- The merchant receives the full transaction amount as with a standard card payment, while the issuer collects from the cardholder over time. Funds become available on the **same schedule as other card payments**, and the property list says standard payout timing. Full principal is not an instant availability or payout promise. See November raw lines 9, 37–39, 67–69; May raw lines 8, 36–38, 66–68.
- Accepting installments adds **no additional merchant installment fee**. That statement does not waive ordinary card-processing fees. The cardholder **might** pay issuer interest; interest **typically** does not apply to two-installment or bonus plans, but can for other plans. The issuer determines actual cardholder charges. See November raw line 65 and May raw line 64.
- Stripe marks recurring installment payments **No**. Its separate instruction says not to use installments for other off-session payments **where the customer does not select the installment plan when making the payment**. The conditional wording supplies no affirmative support for a different off-session case and does not make recurring payments supported. See November raw lines 33–35, 75–82; May raw lines 32–34, 74–81.
- Stripe determines eligibility after setup. A Japanese-issued **credit** card is required; debit and prepaid cards are excluded; currency is JPY and the Stripe account must be in Japan. A listed brand or a displayed option does not establish an individual card's eligibility or successful confirmation. See November raw lines 57–61, 75–94; May raw lines 56–60, 74–93.

## Plans and display

The November and May brand matrices align: Visa/Mastercard list up to 60 fixed installments plus revolving and bonus; JCB lists up to 24 plus revolving and bonus; Diners Club lists revolving and bonus but no fixed installments; American Express and Discover list none. The guide says American Express stopped installments on self-issued cards in December 2022 and mentions its separate post-checkout あと分割 product. These are captured plan descriptions, subject to Stripe's eligibility decision. See November raw lines 84–94 and May raw lines 83–93.

In Stripe-hosted payment UI, the installment option appears after a supported card number is entered. For a custom Direct API UI, Stripe **recommends** collecting the card number first and then showing available plans. The linked Checkout Demo/test card is a test route, not payment or eligibility proof. See November raw lines 71–77 and May raw lines 70–76. The guide's separate accept-a-payment link is a navigation route to implementation details.

### June 2025 Basil Japan installment plan types

In `2025-06-30.basil`, the Japan card-installment `type` changes from the single literal `fixed_count` to an enum of `bonus`, `fixed_count`, and `revolving`. Stripe describes `bonus` as deferring payment to a date aligned with the customer’s salary bonus and `revolving` as collecting an amount monthly and rolling the remaining balance into the next month. The direct REST upgrade used `Stripe-Version: 2025-06-30.basil`. (June raw lines 7–16 and 66–75.)

The REST matrix lists these response fields and request paths separately (line 24).

- **Response.** Charge `payment_method_details.card.installments.plan.type`, ConfirmationToken `payment_method_options.card.installments.plan.type`, and PaymentIntent `payment_method_options.card.installments.plan.type` and `available_plans[].type` under the same installments object.
- **Request.** ConfirmationToken test-helper Create and PaymentIntent Create, Confirm and Update use `payment_method_options.card.installments.plan.type`. Invoice Create and Update use `payment_settings.payment_method_options.card.installments.plan.type`.

Use the [[source-stripe-jp-installments-accept-payment#Direct API — May 2026 guide|later Direct API guide]] for integration steps and the sections here for card eligibility and bonus windows. An enum value does not establish availability for a particular card, issuer or date.

## Bonus plan timing and outcomes

The captured live bonus cycles are **December 16–June 15** and **July 16–November 15**. Bonus plans are unavailable June 16–July 15 and November 16–December 15. Sandboxes can still return bonus plans in a live-off period. When unavailable, Stripe omits bonus plans from available options, and an attempted bonus payment confirmation fails with `payment_intent_invalid_parameter`. Crossing the cutoff between viewing checkout and completing payment also fails. With separate authorization and capture, capturing after the bonus window can show as a normal card payment or in a later bonus cycle. These statements do not guarantee a particular issuer's plan or a successful capture. See November raw lines 96–117 and May raw lines 95–116.

The captures also list customer authentication, Connect, disputes, manual capture and full/partial refunds as supported properties; recurring is marked No. Their property table is a snapshot, not evidence of this merchant's account access or an executed payment. See November raw lines 15–55 and May raw lines 14–54.

## Related

- [[stripe-jp-installments]] — Japan-specific concept.
- [[stripe-installments]] — broader Stripe installment products.
- [[source-stripe-jp-installments-accept-payment]] — separate implementation guide; linked here for navigation, with its own evidence.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-06-30-add-jp-installments-plan-types-2026-11-07|June 30, 2025 Basil Japan installment plan types changelog]]
- [[raw/stripe-payments-jp-installments-2026-11-07|November 7, 2026 full capture]] — current pinned page, 117 lines.
- [[raw/stripe-jp-installments-2025|May 1, 2026 full capture]] — earlier matched page, 116 lines.
