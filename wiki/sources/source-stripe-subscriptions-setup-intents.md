---
title: "Stripe — Set Up Payment Methods for Subscriptions with No Initial Payment"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/deferred-payment"
raw_files:
  - "stripe-billing-subscriptions-deferred-payment-2026-12-29.md"
  - "stripe-billing-subscriptions-deferred-payment-2026-11-07.md"
  - "stripe-subscriptions-setup-intents-2026.md"
tags: [stripe, subscriptions, setup-intent, free-trial, off-session, authentication, authorization]
---

## December 29, 2026 · Set up payment methods for subscriptions with no initial payment

Stripe automatically creates a SetupIntent when a subscription requires no initial payment so the integration can prepare the customer’s payment method for a future off-session charge. The December guide clarifies that customer credit balances record invoice adjustments and are distinct from billing credit grants.

- When authentication and authorization succeed or are unnecessary, `subscription.pending_setup_intent` is `null`. Stripe recommends resolving failures on the front end while the customer is on-session.
- For `requires_action`, call `stripe.confirmCardSetup` with the SetupIntent’s client secret so the customer can authenticate. Authorization follows if required. For `requires_payment_method`, collect a replacement and update the Customer’s or Subscription’s default payment method.
- Ending a subscription does not automatically cancel its pending SetupIntent. Listen for `customer.subscription.deleted` and cancel the SetupIntent manually if needed. The older wiki summary overstated this as mandatory in every case.

On November 7, 2026, line 9 listed applied customer credit balances among the circumstances that often produce an invoice requiring no immediate payment. On December 29, 2026, line 9 added that a customer credit balance is also called a customer invoice balance and records invoice adjustments rather than billing credit grants. Both captures retain the same automatic setup, conditional cancellation and client-side recovery instructions (lines 25–27 and 31–83 in each).

Evidence — [[raw/stripe-billing-subscriptions-deferred-payment-2026-12-29|Set up payment methods for subscriptions with no initial payment, December 29]] · December 29, 2026, lines 7–11 and 13–27 for credit balances, automatic setup and cancellation, lines 31–56 for authentication failures and lines 58–83 for authorization failures.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

SetupIntents for subscriptions that don't require an initial payment (free trials, usage-based, coupons, credit balances). Covers auto-creation, failure handling, and the critical cancellation footgun.

## When SetupIntents Are Auto-Created

Stripe auto-creates a SetupIntent when a subscription has no initial payment. `subscription.pending_setup_intent` is `null` when auth + authorization succeed or aren't required.

- [[source-stripe-api-setup-intents-object]] — Generic SetupIntent object fields. The subscription flow remains separate.

## Critical: SetupIntent Doesn't Auto-Cancel

`pending_setup_intent` does **not** cancel when the subscription ends. Must manually cancel on `customer.subscription.deleted` event.

The two guide captures say to cancel manually **if needed** after this event. See [[#November 2026 deferred subscription payment]] for both dated authorities.

## Two Failure Modes

| Failure | SetupIntent status | Handle by |
| --- | --- | --- |
| Authentication | `requires_action` | `stripe.confirmCardSetup(client_secret)` |
| Authorization | `requires_payment_method` | Collect new payment method |

```js
const { client_secret, status } = subscription.pending_setup_intent;

if (status === 'requires_action') {
  await stripe.confirmCardSetup(client_secret);
} else if (status === 'requires_payment_method') {
  // Collect new payment method
}
```

## November 2026 deferred subscription payment

The [November 7, 2026 deferred-payment guide](https://docs.stripe.com/billing/subscriptions/deferred-payment) covers subscriptions with no initial payment, such as free trials, usage-based charges, coupons or applied customer credits. Stripe automatically creates a SetupIntent for collection, authentication and authorization without charging the first invoice. If the necessary steps succeed or are unnecessary, `subscription.pending_setup_intent` is `null`. Successful setup prepares for the first non-zero off-session payment without guaranteeing its result (November raw lines 7–25).

- **Authentication failure** sets `requires_action`. While the customer is on-session, expand `pending_setup_intent` and use its client secret with `stripe.confirmCardSetup`. After authentication, authorization runs if required. The field clears if required authorization succeeds or authorization is unnecessary (November raw lines 31–56).
- **Authorization failure** sets `requires_payment_method`. Collect a replacement and update the Customer’s or Subscription’s default payment method. The sample only marks the branch where the new method is collected (November raw lines 58–83).

The May and November captures are at distinct URLs and both qualify manual cancellation as **if needed** after `customer.subscription.deleted`. A Subscription ending leaves a pending SetupIntent outside automatic cancellation, but neither capture specifies every manual cleanup condition. Treat the older summary’s unconditional instruction as overly broad. The two captures establish the same cleanup wording (May raw line 26 and November raw line 27). See [[source-stripe-subscriptions-webhooks#Key takeaways]] for the event route and [[stripe-setup-intents#Lifecycle and confirmation]] for SetupIntent lifecycle context.

## Related Pages

- [[stripe-subscriptions]] — concept page (updated with SetupIntent for zero-payment subs)

## Raw Sources

- [[raw/stripe-billing-subscriptions-deferred-payment-2026-12-29|December 29, 2026 · Set up payment methods for subscriptions with no initial payment]]

- [[raw/stripe-billing-subscriptions-deferred-payment-2026-11-07|November 2026 deferred subscription payment guide (83 lines)]]
- [[stripe-subscriptions-setup-intents-2026]] — verbatim guide (82 lines, 2 SVG diagrams downloaded)
