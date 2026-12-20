<!-- Source URL: https://docs.stripe.com/batch-api/supported-endpoints -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Supported endpoints

Browse the API endpoints available for batch processing.

The Batch Jobs API supports the following endpoints. Each batch job targets a single endpoint, and all requests in the batch go to that endpoint.

## Accounts

| Endpoint | Path |
| --- | --- |
| [Update an account](https://docs.stripe.com/api/accounts/update.md) | POST `/v1/accounts/:id` |
| [Create an account](https://docs.stripe.com/api/accounts/create.md) | POST `/v1/accounts` |

## Coupons

| Endpoint | Path |
| --- | --- |
| [Create a coupon](https://docs.stripe.com/api/coupons/create.md) | POST `/v1/coupons` |
| [Update a coupon](https://docs.stripe.com/api/coupons/update.md) | POST `/v1/coupons/:coupon` |
| [Delete a coupon](https://docs.stripe.com/api/coupons/delete.md) | DELETE `/v1/coupons/:coupon` |

## Credit Notes

| Endpoint | Path |
| --- | --- |
| [Create a credit note](https://docs.stripe.com/api/credit_notes/create.md) | POST `/v1/credit_notes` |

## Customers

| Endpoint | Path |
| --- | --- |
| [Create a customer](https://docs.stripe.com/api/customers/create.md) | POST `/v1/customers` |
| [Update a customer](https://docs.stripe.com/api/customers/update.md) | POST `/v1/customers/:id` |
| [Delete a customer](https://docs.stripe.com/api/customers/delete.md) | DELETE `/v1/customers/:id` |
| [Create a bank account](https://docs.stripe.com/api/customer_bank_accounts/create.md) | POST `/v1/customers/:customer/bank_accounts` |
| [Update a bank account](https://docs.stripe.com/api/customer_bank_accounts/update.md) | POST `/v1/customers/:customer/bank_accounts/:id` |
| [Delete a bank account](https://docs.stripe.com/api/customer_bank_accounts/delete.md) | DELETE `/v1/customers/:customer/bank_accounts/:id` |
| [Verify a bank account](https://docs.stripe.com/api/customer_bank_accounts/verify.md) | POST `/v1/customers/:customer/bank_accounts/:id/verify` |

## Disputes

| Endpoint | Path |
| --- | --- |
| [Update a dispute](https://docs.stripe.com/api/disputes/update.md) | POST `/v1/disputes/:dispute` |
| [Close a dispute](https://docs.stripe.com/api/disputes/close.md) | POST `/v1/disputes/:dispute/close` |

## Entitlements

| Endpoint | Path |
| --- | --- |
| [Create a feature](https://docs.stripe.com/api/entitlements/features/create.md) | POST `/v1/entitlements/features` |
| [Update a feature](https://docs.stripe.com/api/entitlements/features/update.md) | POST `/v1/entitlements/features/:id` |

## Invoice Items

| Endpoint | Path |
| --- | --- |
| [Create an invoice item](https://docs.stripe.com/api/invoiceitems/create.md) | POST `/v1/invoiceitems` |
| [Update an invoice item](https://docs.stripe.com/api/invoiceitems/update.md) | POST `/v1/invoiceitems/:id` |
| [Delete an invoice item](https://docs.stripe.com/api/invoiceitems/delete.md) | DELETE `/v1/invoiceitems/:id` |

## Invoices

| Endpoint | Path |
| --- | --- |
| [Update an invoice](https://docs.stripe.com/api/invoices/update.md) | POST `/v1/invoices/:id` |
| [Pay an invoice](https://docs.stripe.com/api/invoices/pay.md) | POST `/v1/invoices/:id/pay` |
| [Bulk add invoice line items](https://docs.stripe.com/api/invoice-line-item/bulk.md) | POST `/v1/invoices/:invoice/add_lines` |
| [Mark an invoice as uncollectible](https://docs.stripe.com/api/invoices/mark_uncollectible.md) | POST `/v1/invoices/:invoice/mark_uncollectible` |
| [Void an invoice](https://docs.stripe.com/api/invoices/void.md) | POST `/v1/invoices/:invoice/void` |

## Prices

| Endpoint | Path |
| --- | --- |
| [Update a price](https://docs.stripe.com/api/prices/update.md) | POST `/v1/prices/:id` |

## Products

| Endpoint | Path |
| --- | --- |
| [Create a product](https://docs.stripe.com/api/products/create.md) | POST `/v1/products` |
| [Update a product](https://docs.stripe.com/api/products/update.md) | POST `/v1/products/:id` |
| [Delete a product](https://docs.stripe.com/api/products/delete.md) | DELETE `/v1/products/:id` |
| [Create a product feature](https://docs.stripe.com/api/product_features/create.md) | POST `/v1/products/:product/features` |
| [Delete a product feature](https://docs.stripe.com/api/product_features/delete.md) | DELETE `/v1/products/:product/features/:id` |

## Promotion Codes

| Endpoint | Path |
| --- | --- |
| [Create a promotion code](https://docs.stripe.com/api/promotion_codes/create.md) | POST `/v1/promotion_codes` |
| [Update a promotion code](https://docs.stripe.com/api/promotion_codes/update.md) | POST `/v1/promotion_codes/:id` |

## Radar

| Endpoint | Path |
| --- | --- |
| [Create a value list item](https://docs.stripe.com/api/radar/value_list_items/create.md) | POST `/v1/radar/value_list_items` |

## Subscription Items

| Endpoint | Path |
| --- | --- |
| [Create a subscription item](https://docs.stripe.com/api/subscription_items/create.md) | POST `/v1/subscription_items` |
| [Update a subscription item](https://docs.stripe.com/api/subscription_items/update.md) | POST `/v1/subscription_items/:item` |
| [Delete a subscription item](https://docs.stripe.com/api/subscription_items/delete.md) | DELETE `/v1/subscription_items/:item` |

## Subscription Schedules

| Endpoint | Path |
| --- | --- |
| [Create a schedule](https://docs.stripe.com/api/subscription_schedules/create.md) | POST `/v1/subscription_schedules` |
| [Update a schedule](https://docs.stripe.com/api/subscription_schedules/update.md) | POST `/v1/subscription_schedules/:id` |
| [Cancel a schedule](https://docs.stripe.com/api/subscription_schedules/cancel.md) | POST `/v1/subscription_schedules/:id/cancel` |
| [Release a schedule](https://docs.stripe.com/api/subscription_schedules/release.md) | POST `/v1/subscription_schedules/:schedule/release` |

## Subscriptions

| Endpoint | Path |
| --- | --- |
| [Update a subscription](https://docs.stripe.com/api/subscriptions/update.md) | POST `/v1/subscriptions/:id` |
| [Migrate a subscription](https://docs.stripe.com/api/subscriptions/migrate.md) | POST `/v1/subscriptions/:id/migrate` |
| [Cancel a subscription](https://docs.stripe.com/api/subscriptions/cancel.md) | DELETE `/v1/subscriptions/:id` |
| [Create a subscription](https://docs.stripe.com/api/subscriptions/create.md) | POST `/v1/subscriptions` |
| [Pause a subscription](https://docs.stripe.com/api/subscriptions/pause.md) | POST `/v1/subscriptions/:subscription/pause` |

## Tax

| Endpoint | Path |
| --- | --- |
| [Update a tax rate](https://docs.stripe.com/api/tax_rates/update.md) | POST `/v1/tax_rates/:id` |
| [Create a registration](https://docs.stripe.com/api/tax/registrations/create.md) | POST `/v1/tax/registrations` |
| [Update a registration](https://docs.stripe.com/api/tax/registrations/update.md) | POST `/v1/tax/registrations/:id` |
| [Update settings](https://docs.stripe.com/api/tax/settings/update.md) | POST `/v1/tax/settings` |

## Transfers

| Endpoint | Path |
| --- | --- |
| [Create a transfer](https://docs.stripe.com/api/transfers/create.md) | POST `/v1/transfers` |
| [Update a transfer](https://docs.stripe.com/api/transfers/update.md) | POST `/v1/transfers/:id` |

## Plans

| Endpoint | Path |
| --- | --- |
| [Create a plan](https://docs.stripe.com/api/plans/create.md) | POST `/v1/plans` |
| [Update a plan](https://docs.stripe.com/api/plans/update.md) | POST `/v1/plans/:id` |
| [Delete a plan](https://docs.stripe.com/api/plans/delete.md) | DELETE `/v1/plans/:id` |
