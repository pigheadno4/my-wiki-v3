---
title: "Stripe — Build a custom storefront for Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/custom-storefront"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-custom-storefront-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide described how to use the Stripe module’s GraphQL extensions for headless Adobe Commerce checkout, 3D Secure authentication and saved payment methods. It also documented how to enable the same order-first authentication flow with REST.

## Key takeaways and detail locators

- The module used REST on its checkout page. The custom storefront guide used GraphQL. To initialize Stripe.js and the payment form, the front end needed the publishable key configured in the admin area. The prose called `getStripeConfiguration` a mutation, but the example used a `query` operation (L9–L35).
- After the customer clicked **Place Order**, the example submitted the Payment Element and called `stripe.createPaymentMethod`. The storefront then had to call `setPaymentMethodOnCart` with the new or saved payment method ID. `save_payment_method` controlled whether to save the method. If CVC verification was enabled for saved cards, `cvc_token` supplied the verification token (L38–L108).
- The storefront could then call `placeOrder` and request `order.client_secret`, a field added by the Stripe module. Depending on the payment method, `stripe.handleNextAction(client_secret)` could present inline card authentication, display a printable voucher or redirect the customer for authentication (L110–L125).
- For `card` or `link` payments requiring 3DS, the guide described placing the order in `Pending Payment` and passing the client secret to the front end. After successful authentication, the client collected payment and redirected the customer to the success page. When the server received `charge.succeeded`, the module changed the order status to `processing`. The guide called the preceding status `Payment Pending` in this last step (L129–L135).
- This order-first flow was the GraphQL default. REST required enabling **Place order first (REST API)** under **Admin > Stores > Configuration > Sales > Payment Methods > Stripe > Advanced Configuration** (L137).
- `listStripePaymentMethods` retrieved saved methods for a customer in an active checkout session. `addStripePaymentMethod` saved a tokenized payment method ID to the customer’s account (L139–L183).
- For most uses, the guide recommended passing a fingerprint to `deleteStripePaymentMethod`, which deleted all matching methods from the customer’s account. The list operation removed duplicates, so deleting by ID alone could cause an older method with the same fingerprint to reappear (L185–L200).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-custom-storefront-2026-11-07|use-stripe-apps/adobe-commerce/payments/custom-storefront · 2026-11-07]]
