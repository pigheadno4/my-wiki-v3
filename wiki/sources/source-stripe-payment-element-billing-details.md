---
title: "Control Billing Details Collection in the Payment Element"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-element/control-billing-details-collection"
raw_files:
  - "stripe-payments-payment-element-control-billing-details-collection-2026-12-29.md"
  - "stripe-payments-payment-element-control-billing-details-collection-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-strict-billing-details-validation-2026-11-07.md"
  - "stripe-payment-element-billing-details-2025.md"
tags: [stripe, payment-element, billing-details, address-collection, fields, if_required, never, auto]
---

## December 29, 2026 · Control billing details collection

Configure `fields.billingDetails` to control which billing fields the Payment Element collects. With `never`, your integration must supply omitted fields at confirmation. The December `stripe.confirmPayment()` example puts the address under `confirmParams.payment_method_data.billing_details.address`.

- `auto` lets Stripe choose fields per payment method and requires no additional billing details at confirmation. `always` collects the billing name, and payment-method-specific settings override the top-level setting.
- `if_required` collects only the required billing address fields. It can reduce friction but may increase network fees on network cost plus pricing and affect authorization rates. For a full address, the Address Element in billing mode attaches collected details automatically at confirmation.

On November 7, 2026 (L33–49), the `stripe.confirmPayment()` example supplied the hidden address under `payment_method.billing_details.address`. On December 29, 2026 (L33–53), it used `confirmParams.payment_method_data.billing_details.address` and showed `elements`, `confirmParams.return_url` and an example `state`. Both guides required manually supplying omitted fields at confirmation. The revised example establishes no new requirement for `state` or change in SDK behavior.

Evidence — [[raw/stripe-payments-payment-element-control-billing-details-collection-2026-12-29|Control billing details collection, December 29]] · L11–16 for collection modes, L18–53 for hiding and confirming fields, L55–69 for minimum address collection, L71–100 for name overrides and L102–104 for full addresses.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/payment-element/control-billing-details-collection

The November 7, 2026 web guide described how to configure Payment Element billing fields, including an `always` option for billing names and payment-method-specific overrides.

> [!warning] Contradiction
> The earlier three-mode summary omitted `always` and described `if_required` too broadly. The November guide documented `always` for billing names and limited `if_required` to billing address fields (L11–16, L53–55, L67–81).

- All fields defaulted to `auto`. Stripe selected fields for each payment method based on customer friction and authorization success rates. This mode required no additional billing details at confirmation (L14–16).
- Setting `fields.billingDetails.name` to `always` collected the billing name even when a payment method normally omitted it. Method-specific settings took precedence. The example set `fields.klarna.billingDetails.name` to `always` while leaving the top-level name setting at `auto` (L67–96).
- `if_required` collected only the billing address fields needed to complete payment with the selected method. It could reduce friction but might increase network fees for businesses on network cost plus pricing and affect authorization rates (L53–65).
- `never` hid all billing fields or selected fields collected elsewhere. The standalone `stripe.confirmPayment()` example required the integration to supply omitted fields manually and illustrated an address under `payment_method.billing_details`. The example did not establish Endive Checkout Sessions validation rules (L11, L18–48).
- For a full billing address, the guide described pairing the Payment Element with the Address Element in billing mode. The collected details attached automatically at confirmation (L98–100).

See [[stripe-elements]].

- [[stripe]]

## Summary

Reference guide for the `fields.billingDetails` option on the Payment Element. Three modes control how billing details (address, name, email) are collected.

## The Three Modes

| Mode | Behavior | Trade-off |
| --- | --- | --- |
| `auto` (default) | Stripe decides per payment method based on friction vs auth rate | Best balance |
| `never` | Field hidden for all payment methods; **must** pass value manually at confirm time | Requires manual injection at confirm |
| `if_required` | Collect only fields strictly required per payment method | Higher network fees (IC+ pricing); potential auth rate impact |

Can be set globally (all billing fields) or per-field: `address`, `name`, `email`.

- [[source-stripe-js-elements-object-create-payment-element]] — November 2026 Stripe guide — Create the Payment Element.

## `never` Pattern

```js
// Create — hide address
elements.create('payment', { fields: { billingDetails: { address: 'never' } } });

// Confirm — must manually supply hidden fields
stripe.confirmPayment({
  payment_method: {
    billing_details: {
      address: { line1: '123 Main Street', city: 'Anytown', country: 'US', postal_code: '12345' }
    }
  }
});
```

**Critical**: failing to pass hidden fields at confirm time will break payment methods that require them.

### September 2026 Endive Stripe.js required billing details

In Endive Stripe.js, Elements with Checkout Sessions must supply any required billing field whose collection is disabled with `fields.billingDetails` set to `never`. If required data is still missing at `checkout.confirm()`, Stripe.js throws an integration error. Optional fields such as `address.line2` are exempt. Previous Stripe.js major versions retain the earlier behavior. Leave fields you do not collect as `auto`, so the Element can collect them when required. Use the global `never` setting only if your integration supplies all applicable details (changelog raw lines 9–25).

- **Name and address.** Use `updateBillingAddress()`, the `billingAddress` confirmation option, or the Billing Address Element.
- **Automatic tax.** With Payment Element billing-address collection disabled, Stripe directs you to supply the tax address through the Address Element or `updateBillingAddress()`, and to omit `billingAddress` at confirmation. See [[source-stripe-checkout-collect-taxes#Address Collection for Tax|address collection for tax]].
- **Email.** Use `updateEmail()` before confirming, or supply `email` to `checkout.confirm()`.
- **Phone.** Enable `phone_number_collection.enabled` on the Checkout Session, call `updatePhoneNumber()`, or pass `phoneNumber` to `checkout.confirm()`.

The capture gives no exact error code or exhaustive required-fields matrix. This browser change applies to the Checkout Sessions SDK. The standalone `stripe.confirmPayment()` example above follows its own path. See [[source-stripe-collect-addresses#API Path Differences|address collection API paths]] (changelog raw lines 27–44).

- [[source-stripe-js-custom-checkout-create-payment-element]] — November 2026 Stripe guide — Create a Payment Element.

## `if_required` Pattern

```js
elements.create('payment', { fields: { billingDetails: { address: 'if_required' } } });
```

Reduces friction but may increase network fees (IC+ pricing plans) and affect authorization rates.

## Address Element Integration

For full billing address collection, use the Address Element in billing mode alongside the Payment Element — billing details attach automatically at confirmation.

## Related Pages

- [[source-stripe-payment-element]] — primary Payment Element source
- [[stripe-address-element]] — Address Element for full billing address collection

## Raw Sources

- [[raw/stripe-payments-payment-element-control-billing-details-collection-2026-12-29|December 29, 2026 · Control billing details collection]]

- [[raw/stripe-payments-payment-element-control-billing-details-collection-2026-11-07|payments/payment-element/control-billing-details-collection · 2026-11-07]]

- [[raw/stripe-changelog-endive-2026-09-30-strict-billing-details-validation-2026-11-07|September 30, 2026 Endive Stripe.js billing details validation changelog]]
- [[stripe-payment-element-billing-details-2025]] — verbatim billing details control guide
