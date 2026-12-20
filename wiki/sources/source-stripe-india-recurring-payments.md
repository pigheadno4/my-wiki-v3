---
title: "November 2026 Stripe India recurring payments"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/india-recurring-payments"
raw_files:
  - "stripe-india-recurring-payments-2026-11-07.md"
tags: [stripe, india, mandates, billing]
---

## November 2026 Stripe India recurring payments

The November 7, 2026 guide treats any merchant-initiated off-session transaction as in scope when the customer uses an India-issued card or UPI. It also includes subscriptions or invoices set to `charge_automatically` for India-based and international Stripe users. The guide excludes e-mandate availability for Stripe users in Mexico (raw lines 5–28).

### Register the mandate and notify the customer

Registration requires an additional authentication factor, such as 3D Secure for cards or UPI PIN. Subsequent pre-debit notifications must give the exact debit amount and an option to cancel the mandate at least 24 hours before collection. Card payments above INR 15,000 or the mandate maximum require customer authentication. The UPI scope in the guide excludes recurring transactions above INR 15,000. Stripe says it waits 26 hours after receiving the card payment request and charges UPI one day after notifying the customer. Without a mandate, the off-session payment is declined (raw lines 11–36).

### Subscription integration and direct-API boundaries

The guide directs mandate management through Subscriptions and states that India recurring e-mandates are unsupported with PaymentIntents or SetupIntents. Its separate card pre-debit section describes an off-session PaymentIntent confirmation staying in `processing` for 26 hours without cancellation. `processing.card.customer_notification.approval_requested` indicates when the customer needs to authenticate, and `completes_at` is the charge-attempt time and relevant approval deadline (raw lines 38–69).

The upgrade section also describes inactive mandate readback on the SetupIntent. The separately scoped [[raw/stripe-payments-upi-upi-autopay-2026-11-07|UPI AutoPay guide]] describes a Setup Intent debit and immediate refund for initial setup, then PaymentIntent confirmation for subsequent UPI payments (companion raw lines 21–33). These passages leave the full direct-API eligibility boundary unresolved (primary raw lines 38–46 and 166–172).

Stripe says it attempts automatic mandate creation only for subscriptions created after October 1, 2021. For non-INR subscriptions, attach an India payment method to the Customer before creation. The guide excludes creating mandates with Charges or Sources, supplying an existing mandate to a Subscription and canceling or updating a mandate via the integration (raw lines 147–156).

### Inactive mandates, errors and testing

Check the mandate status before charging. The card `inactive_reason` lookup includes unsupported issuer, currency or card, temporary processing errors, undetermined, canceled and expired cases. The error table includes `payment_intent_mandate_invalid`, `india_recurring_payment_mandate_canceled`, `resource_already_exists` for duplicate references and `processing_error`. The separate decline codes cover unapproved debit and undelivered pre-debit notification (raw lines 71–101).

In a sandbox, the guide says an off-session intent spends about 15 minutes in `processing`, while the first on-session intent skips that state. The captured test tables cover renewals, pauses, notification delivery failures and canceled mandates. Failed setup simulations use a particular sandbox card and billing email patterns, on `2026-09-30.endive` or later (raw lines 103–145).

### Dated upgrade behavior

The upgrade describes an inactive Mandate returned on applicable failed card setup, with the Charge or SetupIntent mandate field populated. It adds the card failure reason and rejects duplicate references on pending as well as active mandates. A failure transitioning from pending to inactive sends `mandate.updated`. A mandate created inactive skips pending and emits no such update. The guide says the account already receives the behavior in its integration note and separately instructs an upgrade to `2026-09-30.endive` or later. The capture leaves actual account rollout open (raw lines 38–42 and 158–185).

## Related Pages

- [[stripe]] and [[stripe-index#Additional Stripe documentation|Additional Stripe documentation]]
- [[source-stripe-upi-autopay#Mandate setup and initial charge|UPI AutoPay setup]] and [[source-stripe-upi-autopay#Subsequent recurring payments|UPI recurring debit flow]]
- [[source-stripe-api-mandates-object#September 2026 Endive inactive India card mandate readback|Inactive India card mandate readback]]
- [[source-stripe-payment-intents#September 2026 Endive India pending mandate duplicate references|Pending-mandate duplicate-reference validation]]

## Raw Sources

- [[raw/stripe-india-recurring-payments-2026-11-07|November 2026 India recurring payments and e-mandates guide]]
