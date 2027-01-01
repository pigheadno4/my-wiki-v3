<!-- Source URL: https://docs.stripe.com/api/coupons -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Coupons

## Endpoints

### Create a coupon

- [POST /v1/coupons](https://docs.stripe.com/api/coupons/create.md)

### Update a coupon

- [POST /v1/coupons/:id](https://docs.stripe.com/api/coupons/update.md)

### Retrieve a coupon

- [GET /v1/coupons/:id](https://docs.stripe.com/api/coupons/retrieve.md)

### List all coupons

- [GET /v1/coupons](https://docs.stripe.com/api/coupons/list.md)

### Delete a coupon

- [DELETE /v1/coupons/:id](https://docs.stripe.com/api/coupons/delete.md)

## Events

- `coupon.created`
Occurs whenever a coupon is created.

- `coupon.deleted`
Occurs whenever a coupon is deleted.

- `coupon.updated`
Occurs whenever a coupon is updated.

A coupon defines a fixed or custom discount. Fixed discounts take a percentage or amount off, while [custom coupons](https://docs.stripe.com/billing/subscriptions/script-coupons.md) use scripts to calculate discounts dynamically for subscriptions and invoices. You can apply coupons to customers’ [subscriptions](https://docs.stripe.com/api/coupons.md#subscriptions), [invoices](https://docs.stripe.com/api/coupons.md#invoices), [Checkout Sessions](https://docs.stripe.com/api/checkout/sessions.md), [quotes](https://docs.stripe.com/api/coupons.md#quotes), and other supported billing objects. The optional [applies_to.products](https://docs.stripe.com/api/coupons/object.md#coupon_object-applies_to-products) property limits which product line items are eligible for the discount, independently of where you apply the coupon. Coupons don’t work with conventional one-off [charges](https://docs.stripe.com/api/charges/create.md) or [payment intents](https://docs.stripe.com/api/payment_intents.md).
