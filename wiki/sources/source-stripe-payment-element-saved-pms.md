---
title: "Save and Retrieve Customer Payment Methods"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/save-customer-payment-methods"
raw_files:
  - "stripe-payments-save-customer-payment-methods-2026-12-29.md"
  - "stripe-payments-save-customer-payment-methods-2026-11-07.md"
  - "stripe-payment-element-saved-payment-methods-2025.md"
tags: [stripe, payment-element, saved-payment-methods, allow-redisplay, cvc-recollection, link, customer-session, subscription]
---

## December 29, 2026 · Save and retrieve customer payment methods

With the Payment Intents API, businesses can use the Payment Element to save payment methods with GDPR-compliant customer consent for one-time or recurring transactions and display them for future purchases. Stripe directs Elements integrations using the Checkout Sessions API to a separate guide.

- For recurring payments, selecting the future-purchases checkbox when it appears at confirmation sets `allow_redisplay` to `always` for the subscription and future sessions. Leaving it unchecked sets `limited` for the current subscription only. Removing a reusable method from **Saved** also removes it from any ongoing subscription using it. Stripe recommends disabling removal there and managing changes on an account page showing subscriptions. (L43–51)
- Customer-attached methods with `allow_redisplay` set to `unspecified` are hidden by default. With proper consent obtained when saving, update an individual method to `always`, or configure redisplay filters to include `unspecified`. Both paths require a Customer Session. (L53–63)

> [!warning] Contradiction
> The earlier Link integration summary says business-saved methods appear before Link methods. Both captures confirm visibility after page load without specifying their relative order. The recurring-payment section gives the customer's default method priority, followed by the most recently added methods. (2026-11-07 L22–23, L41–45 and 2026-12-29 L24–25, L43–47)

On 2026-11-07 the guide addressed Payment Element integrations generally and linked existing integrations to `payments/save-during-payment.md` (L7, L16). On 2026-12-29 it explicitly covers Payment Intents, points existing integrations to `payments/advanced/save-during-payment.md`, selects `payment-ui=elements` for design guidance and directs Checkout Sessions users to `payments/checkout/save-customer-payment-methods.md` (L7, L16–18). The consent, redisplay and subscription removal instructions stayed the same (2026-11-07 L12–14, L41–67 and 2026-12-29 L12–14, L43–69).

Evidence — [[raw/stripe-payments-save-customer-payment-methods-2026-12-29|Save and retrieve customer payment methods, December 29]] · L7–18 for API selection, L20–25 for Link, L33–41 for card CVC re-collection, L43–51 for recurring consent and removal, L53–63 for existing methods and L65–69 for external consent.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/save-customer-payment-methods

The November 7, 2026 Payment Element guide described saving payment methods with GDPR-compliant customer consent for one-time payments and recurring transactions. It covered saving with a business or Link, redisplaying existing methods and managing methods used by subscriptions.

- New customers could save a payment method with a specific business only, with Link only, or with both. Link required no additional configuration for this feature. Customers with both kinds of saved method saw their business-saved method after the page loaded. (L18–23)
- For a subscription or recurring transaction, selecting the future-purchases checkbox when it appeared at confirmation set `allow_redisplay` to `always`, indicating consent for the subscription and future sessions. Leaving it unchecked set `limited`, restricting use to the subscription being set up. The guide described redisplay in order of most recently added, with the customer's default method first if set. (L41–45)
- Removing a reusable method from **Saved** also removed it from an ongoing subscription if that subscription used the method. Stripe recommended disabling removal in the Payment Element and managing changes on an account page showing existing subscriptions. (L47–49)
- Existing customer-attached methods with `allow_redisplay` set to `unspecified` did not appear by default. With proper consent collected when saving, the business could update an individual method to `always`. Alternatively, it could include `unspecified` in the Customer Session redisplay filters. Both approaches required a Customer Session. (L51–61)
- When collecting consent outside the Payment Element, an integration could override the checkbox-derived value by passing an explicit `allow_redisplay` to `stripe.confirmPayment`, `stripe.confirmSetup` or `stripe.createConfirmationToken`. (L63–67)
- For additional security on a card transaction, the integration could request CVC re-collection with `payment_method_options.card.require_cvc_recollection`. (L31–39)

> [!warning] Contradiction
> The earlier summary and concept say business-saved methods appear before Link methods. The November guide confirms visibility after page load but gives no relative ordering between those two groups. Its default-first and most-recently-added ordering appears in the subscription or recurring transaction section. (L22–23, L41–45)

- [[stripe]]

## Summary

Reference for the Payment Element's Saved Payment Methods feature. Covers `allow_redisplay` semantics, CVC re-collection, subscription removal warning, handling legacy `unspecified` PMs, Link integration, and consent override.

## Supported Payment Methods

`card`, `us_bank_account`, `acss_debit`, `sepa_debit`, `bacs_debit`, `au_becs_debit`, `nz_bank_account`

## Link Integration

Works without extra config. Business-saved PMs shown first (before Link PMs) after page loads.

![Payment Element with Link and saved PM checkbox](../raw/assets/stripe-payment-element-spm-with-link.png)
![Payment Element with saved PM selected](../raw/assets/stripe-payment-element-spm-saved.png)

## `allow_redisplay` Values

| Value | Meaning | When set |
| --- | --- | --- |
| `always` | PM renders and can be reused for future sessions | Customer checks "Save for future" |
| `limited` | PM won't display for future purchases | Checkbox unchecked; subscription auto-save |
| `unspecified` | PM won't render in Payment Element by default | Legacy PMs (saved outside checkout) |

**Display order**: most recently added first; default PM always first.

- [[source-stripe-payment-methods#Create a PaymentMethod directly]] — Direct Create API default for allow_redisplay and its separate saved-payment policy.

## CVC Re-Collection

```js
payment_method_options: { card: { require_cvc_recollection: true } }
// Set on the PaymentIntent
```

## Subscription Removal Warning

Removing a saved PM from the Payment Element's Saved section **also removes it from active subscriptions**. To prevent this:

```js
// In CustomerSession options
components: {
  payment_element: {
    features: { payment_method_remove: 'disabled' }  // prevent removal
  }
}
```

Manage payment method changes through an account settings page that shows existing subscriptions instead.

- [[source-stripe-payment-methods#Detach a PaymentMethod API]] — Dated REST Detach operation and the permanence of detaching the same object.

## Legacy PMs with `allow_redisplay: 'unspecified'`

PMs saved from Card Element, direct API use, etc. have `unspecified` and won't display. Fix:

1. **Update individually**: `stripe.paymentMethods.update(id, { allow_redisplay: 'always' })` — only if proper consent was collected. See [[source-stripe-payment-methods#Update an existing PaymentMethod]] for the dated REST Update operation and its Customer attachment scope.
2. **CustomerSession filter**: configure `features.payment_method_allow_redisplay_filters` to include `unspecified`

CustomerSession is required for Payment Element to display any saved PMs.

## Consent Override

If collecting consent outside the Payment Element (e.g. in T&C text):

```js
stripe.confirmPayment({
  elements,
  confirmParams: {
    payment_method_data: {
      allow_redisplay: 'always'  // overrides checkbox value
    }
  }
});
```

Also works with `confirmSetup` and `createConfirmationToken`.

## Payment Intents Path: CustomerSession Required

For the PI path, create a CustomerSession alongside the PaymentIntent and pass `customerSessionClientSecret` to Elements:

```js
stripe.elements({
  clientSecret: piSecret,
  customerSessionClientSecret: csSecret,
});
```

Features configured on CustomerSession: `payment_method_redisplay`, `payment_method_save`, `payment_method_save_usage`, `payment_method_remove`.

> `setup_future_usage` on PaymentIntent and `payment_method_save_usage` on CustomerSession are **mutually exclusive** — setting both causes an integration error.

## Related Pages

- [[stripe-saved-payment-methods]] — concept page
- [[source-stripe-checkout-save-during-payment]] — Checkout Sessions save-during-payment patterns
- [[stripe-payment-intents]] — Payment Intents concept page
- [[stripe-link-authentication-element]] — Link authentication and autofill

## Raw Sources

- [[raw/stripe-payments-save-customer-payment-methods-2026-12-29|December 29, 2026 · Save and retrieve customer payment methods]]

- [[raw/stripe-payments-save-customer-payment-methods-2026-11-07|payments/save-customer-payment-methods · 2026-11-07]]

- [[stripe-payment-element-saved-payment-methods-2025]] — verbatim saved PMs guide
