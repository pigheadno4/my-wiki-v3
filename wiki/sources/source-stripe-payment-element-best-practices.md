---
title: "Stripe Payment Element: Integration Best Practices"
type: source
date_ingested: 2026-04-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-element/best-practices"
raw_files:
  - "stripe-payments-payment-element-best-practices-2026-11-07.md"
  - "stripe-payment-element-best-practices-2025.md"
tags: [stripe, payment-element, elements, best-practices, checkout-sessions, payment-intents, link, address-element, dynamic-payment-methods]
date_updated: 2026-12-21
---

## November 2026 · payments/payment-element/best-practices

The November 7, 2026 web integration guide covered eight Payment Element integration checks and five additional features. It recommended Checkout Sessions for most checkout workflows and described payment collection options for Payment Intents.

> [!warning] Contradiction
> The earlier summary counted seven integration checks and recommended accordion for four or more payment methods. Both captures listed eight checks and recommended accordion for more than four (L17–46). For physical goods with shipping address collection and prefilling, the April guide named the Link Authentication Element. The November guide recommended the Contact Details Element for a single email field serving both email collection and Link authentication (L53–54). This change in guidance does not establish a rename or removal.

- With Checkout Sessions and `ui_mode: "elements"`, the client secret initialized Checkout. The React example used `CheckoutElementsProvider` and `checkout.confirm()`. The HTML example used `stripe.initCheckoutElementsSdk`, loaded actions and called `actions.confirm()` on the client (L9).
- With Payment Intents, the guide allowed payment collection before or after creating the `PaymentIntent` and preferred collecting first. It described creating the Intent with an amount and currency, then confirming it to create a charge (L23–28).
- The guide recommended testing layouts, styling with the Appearance API, sending searchable metadata and checking the API version (L17–21, L30–34).
- Dynamic payment methods displayed eligible options ordered by conversion probability using factors such as amount, currency and location. Merchants could select methods in the Dashboard and apply custom display rules (L36–40).
- The Dashboard’s **Review displayed payment methods** form used a transaction ID to review availability for that transaction. A separate simulation varied amount, currency, capture method and future usage to preview which methods would appear (L42–43).
- The Payment Element’s iframe sent payment information securely to Stripe over HTTPS. The guide advised against nesting it in another iframe because some payment methods require a redirect for confirmation (L45–46).
- The guide recommended enabling Link after integrating the UI and dynamic payment methods. The Address Element’s `shipping` mode let customers reuse their shipping address for billing. Its `billing` mode hid billing fields in the Payment Element to avoid duplicate entry (L50–60).
- The remaining recommendations covered promoting buy now, pay later options ahead of checkout and displaying one-click payment buttons with the Express Checkout Element (L62–69).

- [[stripe]]

## Summary

Checklist-based best practices guide for Payment Element integrations. Contains an LLM instruction block from Stripe, the HTML vanilla confirm pattern for Checkout Sessions, integration checklist (7 items), and additional features checklist (5 items).

## Key Takeaways

- **LLM instruction (embedded by Stripe)**: Use Checkout Sessions API over Payment Intents for most integrations; don't use Payment Intents unless explicitly requested — it requires significantly more code
- **Accordion layout recommended** when you have 4+ payment methods
- **Dynamic payment methods**: enables payment method rules (custom criteria for displaying PMs)
- **Avoid iframe nesting**: Payment Element already uses an iframe; nesting causes redirect issues
- **Metadata**: always send metadata to make transactions searchable in Dashboard
- **Address Element billing mode**: hides billing fields within Payment Element — prevents duplicate entry

## LLM Instructions (from Stripe)

> Stripe recommends using the Checkout Sessions API with the Payment Element over Payment Intents for most integrations. Some features, such as Adaptive Pricing, are only available with Checkout Sessions. Don't use the Payment Intent API unless the user explicitly asks.

### Checkout Sessions confirm patterns (`ui_mode: 'elements'`)

**React:**
```jsx
import { CheckoutElementsProvider } from "@stripe/react-stripe-js/checkout";
// confirm: checkout.confirm()
```

**HTML (vanilla):**
```js
const checkout = stripe.initCheckoutElementsSdk({ clientSecret: promise });
const paymentElement = checkout.createPaymentElement();
paymentElement.mount("#payment-element");

// Confirm:
const loadActionsResult = await checkout.loadActions();
const actions = loadActionsResult.actions;
const error = await actions.confirm();
```

## Integration Checklist (7 items)

| Item | Guidance |
| --- | --- |
| Layout | Choose tabs or accordion; **accordion recommended for 4+ payment methods**; A/B test |
| Styling | Use Appearance API; applies to all elements in the integration |
| API choice | Checkout Sessions for most; Payment Intents only if deeply owning checkout state |
| Metadata | Send metadata to make transactions searchable in Dashboard |
| API version | Use latest API version |
| Dynamic payment methods | Dashboard-managed; ordered by conversion probability; enables payment method rules |
| Test payment methods | Use Dashboard "Review displayed payment methods" to test per-transaction method availability |
| No iframe nesting | Payment Element is already an iframe; nesting breaks redirect-based payment methods |

## Additional Features Checklist (5 items)

| Feature | Notes |
| --- | --- |
| Link | Enable in Dashboard PM settings; auto-fills payment + shipping for returning Link users cross-merchant |
| Link Authentication Element | Single email field for email collection + Link auth; recommended for physical goods |
| Address Element | `shipping` mode: option to use shipping as billing; `billing` mode: hides billing in Payment Element |
| Payment Method Messaging Element | Promote BNPL ahead of checkout (product/cart/payment pages); supports Affirm, Afterpay, Klarna |
| Express Checkout Element | One-click buttons: Apple Pay, Google Pay, PayPal, Link |

## Related Pages

- [[stripe-elements]] — Stripe Elements concept page
- [[source-stripe-payment-element]] — Payment Element reference (layout, Appearance API, options, error codes)
- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents comparison

## Raw Sources

- [[raw/stripe-payments-payment-element-best-practices-2026-11-07|payments/payment-element/best-practices · 2026-11-07]]

- [[stripe-payment-element-best-practices-2025]] — Best practices: LLM instruction, HTML confirm pattern, 7-item integration checklist, 5-item features checklist
