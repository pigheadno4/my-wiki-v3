<!-- Source URL: https://docs.stripe.com/batch-api/supported-endpoints -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Supported endpoints

Browse the API endpoints available for batch processing.

The Batch Jobs API supports the following endpoints. Each batch job targets a single endpoint, and all requests in the batch go to that endpoint.

The default limit is 2 million input lines per batch job. Endpoints with lower limits list their maximum line count next to the path. To process more lines, [split your workload into multiple batch jobs](https://docs.stripe.com/batch-api/best-practices.md#split-large-workloads).

## Accounts

| Endpoint | Path |
| --- | --- |
| [Update an account](https://docs.stripe.com/api/accounts/update.md) | POST `/v1/accounts/:id` (maximum: 590,000 lines) |
| [Create an account](https://docs.stripe.com/api/accounts/create.md) | POST `/v1/accounts` (maximum: 700,000 lines) |

## Coupons

| Endpoint | Path |
| --- | --- |
| [Create a coupon](https://docs.stripe.com/api/coupons/create.md) | POST `/v1/coupons` |
| [Update a coupon](https://docs.stripe.com/api/coupons/update.md) | POST `/v1/coupons/:coupon` |
| [Delete a coupon](https://docs.stripe.com/api/coupons/delete.md) | DELETE `/v1/coupons/:coupon` |

## Credit Notes

| Endpoint | Path |
| --- | --- |
| [Create a credit note](https://docs.stripe.com/api/credit_notes/create.md) | POST `/v1/credit_notes` (maximum: 1,110,000 lines) |
| [Void a credit note](https://docs.stripe.com/api/credit_notes/void.md) | POST `/v1/credit_notes/:id/void` |
| [Update a credit note](https://docs.stripe.com/api/credit_notes/update.md) | POST `/v1/credit_notes/:id` (maximum: 540,000 lines) |

## Customers

| Endpoint | Path |
| --- | --- |
| [Create a customer](https://docs.stripe.com/api/customers/create.md) | POST `/v1/customers` |
| [Update a customer](https://docs.stripe.com/api/customers/update.md) | POST `/v1/customers/:id` |
| [Delete a customer](https://docs.stripe.com/api/customers/delete.md) | DELETE `/v1/customers/:id` |
| [Create a customer tax ID](https://docs.stripe.com/api/customer_tax_ids/create.md) | POST `/v1/customers/:customer/tax_ids` |
| [Delete a customer tax ID](https://docs.stripe.com/api/customer_tax_ids/delete.md) | DELETE `/v1/customers/:customer/tax_ids/:id` |
| [Create a bank account](https://docs.stripe.com/api/customer_bank_accounts/create.md) | POST `/v1/customers/:customer/bank_accounts` |
| [Update a bank account](https://docs.stripe.com/api/customer_bank_accounts/update.md) | POST `/v1/customers/:customer/bank_accounts/:id` |
| [Delete a bank account](https://docs.stripe.com/api/customer_bank_accounts/delete.md) | DELETE `/v1/customers/:customer/bank_accounts/:id` |
| [Verify a bank account](https://docs.stripe.com/api/customer_bank_accounts/verify.md) | POST `/v1/customers/:customer/bank_accounts/:id/verify` |

## Disputes

| Endpoint | Path |
| --- | --- |
| [Update a dispute](https://docs.stripe.com/api/disputes/update.md) | POST `/v1/disputes/:dispute` (maximum: 650,000 lines) |
| [Close a dispute](https://docs.stripe.com/api/disputes/close.md) | POST `/v1/disputes/:dispute/close` (maximum: 1,620,000 lines) |

## Entitlements

| Endpoint | Path |
| --- | --- |
| [Create a feature](https://docs.stripe.com/api/entitlements/feature/create.md) | POST `/v1/entitlements/features` |
| [Update a feature](https://docs.stripe.com/api/entitlements/feature/updates.md) | POST `/v1/entitlements/features/:id` |

## Invoice Items

| Endpoint | Path |
| --- | --- |
| [Create an invoice item](https://docs.stripe.com/api/invoiceitems/create.md) | POST `/v1/invoiceitems` (maximum: 1,950,000 lines) |
| [Update an invoice item](https://docs.stripe.com/api/invoiceitems/update.md) | POST `/v1/invoiceitems/:id` (maximum: 1,600,000 lines) |
| [Delete an invoice item](https://docs.stripe.com/api/invoiceitems/delete.md) | DELETE `/v1/invoiceitems/:id` |

## Invoices

| Endpoint | Path |
| --- | --- |
| [Create an invoice](https://docs.stripe.com/api/invoices/create.md) | POST `/v1/invoices` (maximum: 880,000 lines) |
| [Update an invoice](https://docs.stripe.com/api/invoices/update.md) | POST `/v1/invoices/:id` (maximum: 500,000 lines) |
| [Pay an invoice](https://docs.stripe.com/api/invoices/pay.md) | POST `/v1/invoices/:id/pay` (maximum: 500,000 lines) |
| [Bulk add invoice line items](https://docs.stripe.com/api/invoice-line-item/bulk.md) | POST `/v1/invoices/:invoice/add_lines` (maximum: 500,000 lines) |
| [Mark an invoice as uncollectible](https://docs.stripe.com/api/invoices/mark_uncollectible.md) | POST `/v1/invoices/:invoice/mark_uncollectible` (maximum: 500,000 lines) |
| [Void an invoice](https://docs.stripe.com/api/invoices/void.md) | POST `/v1/invoices/:invoice/void` (maximum: 500,000 lines) |

## Payment Methods

| Endpoint | Path | Notes |
| --- | --- | --- |
| [Create a PaymentMethod](https://docs.stripe.com/api/payment_methods/create.md) | POST `/v1/payment_methods` |  |
| [Update a PaymentMethod](https://docs.stripe.com/api/payment_methods/update.md) | POST `/v1/payment_methods/:payment_method` |  |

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
| [Create a product feature](https://docs.stripe.com/api/product-feature/attach.md) | POST `/v1/products/:product/features` |
| [Delete a product feature](https://docs.stripe.com/api/product-feature/remove.md) | DELETE `/v1/products/:product/features/:id` |

## Promotion Codes

| Endpoint | Path |
| --- | --- |
| [Create a promotion code](https://docs.stripe.com/api/promotion_codes/create.md) | POST `/v1/promotion_codes` |
| [Update a promotion code](https://docs.stripe.com/api/promotion_codes/update.md) | POST `/v1/promotion_codes/:id` |

## Radar

| Endpoint | Path |
| --- | --- |
| [Create a value list item](https://docs.stripe.com/api/radar/value_list_items/create.md) | POST `/v1/radar/value_list_items` |
| [Update a value list](https://docs.stripe.com/api/radar/value_lists/update.md) | POST `/v1/radar/value_lists/:value_list` (maximum: 1,570,000 lines) |

## Subscription Items

| Endpoint | Path |
| --- | --- |
| [Create a subscription item](https://docs.stripe.com/api/subscription_items/create.md) | POST `/v1/subscription_items` |
| [Update a subscription item](https://docs.stripe.com/api/subscription_items/update.md) | POST `/v1/subscription_items/:item` |
| [Delete a subscription item](https://docs.stripe.com/api/subscription_items/delete.md) | DELETE `/v1/subscription_items/:item` |

## Subscription Schedules

| Endpoint | Path |
| --- | --- |
| [Create a schedule](https://docs.stripe.com/api/subscription_schedules/create.md) | POST `/v1/subscription_schedules` (maximum: 500,000 lines) |
| [Update a schedule](https://docs.stripe.com/api/subscription_schedules/update.md) | POST `/v1/subscription_schedules/:id` (maximum: 700,000 lines) |
| [Cancel a schedule](https://docs.stripe.com/api/subscription_schedules/cancel.md) | POST `/v1/subscription_schedules/:id/cancel` (maximum: 910,000 lines) |
| [Release a schedule](https://docs.stripe.com/api/subscription_schedules/release.md) | POST `/v1/subscription_schedules/:schedule/release` (maximum: 1,190,000 lines) |

## Subscriptions

| Endpoint | Path |
| --- | --- |
| [Update a subscription](https://docs.stripe.com/api/subscriptions/update.md) | POST `/v1/subscriptions/:id` (maximum: 500,000 lines) |
| [Migrate a subscription](https://docs.stripe.com/api/subscriptions/migrate.md) | POST `/v1/subscriptions/:id/migrate` (maximum: 500,000 lines) |
| [Cancel a subscription](https://docs.stripe.com/api/subscriptions/cancel.md) | DELETE `/v1/subscriptions/:id` (maximum: 690,000 lines) |
| [Create a subscription](https://docs.stripe.com/api/subscriptions/create.md) | POST `/v1/subscriptions` (maximum: 500,000 lines) |
| [Pause a subscription](https://docs.stripe.com/api/subscriptions/pause.md) | POST `/v1/subscriptions/:subscription/pause` (maximum: 740,000 lines) |
| [Resume a subscription](https://docs.stripe.com/api/subscriptions/resume.md) | POST `/v1/subscriptions/:subscription/resume` (maximum: 500,000 lines) |

## Tax

| Endpoint | Path |
| --- | --- |
| [Update a tax rate](https://docs.stripe.com/api/tax_rates/update.md) | POST `/v1/tax_rates/:id` |
| [Create a registration](https://docs.stripe.com/api/tax/registrations/create.md) | POST `/v1/tax/registrations` |
| [Update a registration](https://docs.stripe.com/api/tax/registrations/update.md) | POST `/v1/tax/registrations/:id` |
| [Update settings](https://docs.stripe.com/api/tax/settings/update.md) | POST `/v1/tax/settings` |
| [Create a reversal transaction](https://docs.stripe.com/api/tax/transactions/create_reversal.md) | POST `/v1/tax/transactions/create_reversal` |

## Transfers

| Endpoint | Path |
| --- | --- |
| [Create a transfer](https://docs.stripe.com/api/transfers/create.md) | POST `/v1/transfers` (maximum: 1,840,000 lines) |
| [Update a transfer](https://docs.stripe.com/api/transfers/update.md) | POST `/v1/transfers/:id` |

## Issuing

| Endpoint | Path |
| --- | --- |
| [Update a card](https://docs.stripe.com/api/issuing/cards/update.md) | POST `/v1/issuing/cards/:card` (maximum: 1,320,000 lines) |
| [Create a dispute](https://docs.stripe.com/api/issuing/disputes/create.md) | POST `/v1/issuing/disputes` |
| [Update a dispute](https://docs.stripe.com/api/issuing/disputes/update.md) | POST `/v1/issuing/disputes/:dispute` |
| [Submit a dispute](https://docs.stripe.com/api/issuing/disputes/submit.md) | POST `/v1/issuing/disputes/:dispute/submit` |

## Plans

| Endpoint | Path |
| --- | --- |
| [Create a plan](https://docs.stripe.com/api/plans/create.md) | POST `/v1/plans` |
| [Update a plan](https://docs.stripe.com/api/plans/update.md) | POST `/v1/plans/:id` |
| [Delete a plan](https://docs.stripe.com/api/plans/delete.md) | DELETE `/v1/plans/:id` |

## Quotes

| Endpoint | Path |
| --- | --- |
| [Create a quote](https://docs.stripe.com/api/quotes/create.md) | POST `/v1/quotes` (maximum: 1,350,000 lines) |
| [Update a quote](https://docs.stripe.com/api/quotes/update.md) | POST `/v1/quotes/:quote` (maximum: 500,000 lines) |
| [Accept a quote](https://docs.stripe.com/api/quotes/accept.md) | POST `/v1/quotes/:quote/accept` (maximum: 500,000 lines) |
| [Cancel a quote](https://docs.stripe.com/api/quotes/cancel.md) | POST `/v1/quotes/:quote/cancel` (maximum: 1,730,000 lines) |
| [Finalize a quote](https://docs.stripe.com/api/quotes/finalize.md) | POST `/v1/quotes/:quote/finalize` (maximum: 500,000 lines) |
