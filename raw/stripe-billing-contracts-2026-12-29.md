<!-- Source URL: https://docs.stripe.com/billing/contracts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Contracts

Bill each customer on the terms you negotiate with them, using the products and prices in your catalog.

Use contracts to create negotiated sales agreements with custom pricing, defined service periods, and mid-deal seat changes using your existing product catalog. Contracts provide a dedicated billing model for these agreements as the recommended alternative to [subscription schedules](https://docs.stripe.com/billing/subscriptions/subscription-schedules.md).

> Contracts is in public preview. The API and Dashboard might change before general availability (GA).

With contracts, you can:

- Create deals using the [products and prices](https://docs.stripe.com/products-prices.md) already in your catalog.
- Bill recurring prices for an agreed service period, with either a fixed end date or no end date.
- Apply negotiated rates for specific date ranges by replacing the list price or applying a percentage discount or markup.
- [Change seat or unit quantities](https://docs.stripe.com/billing/contracts.md#modify-terms-on-an-existing-contract) during the contract, and Stripe prorates the change.
- Bill [scheduled fees](https://docs.stripe.com/billing/contracts.md#create-a-contract-with-one-time-fees), such as setup or implementation fees, on the dates you choose.
- [Send invoices or charge automatically](https://docs.stripe.com/billing/contracts.md#choose-a-collection-method), and track whether the customer is paying on time.

Create and manage contracts on the [Contracts](https://dashboard.stripe.com/contracts) page in the Dashboard or with the [Contracts API](https://docs.stripe.com/api/v2/billing-contracts/contracts/object.md?api-version=2026-12-16.preview). Both use the same `Contract` objects, so you can create a contract in one and manage it in the other.

## Compare contracts and subscriptions

Contracts and [subscriptions](https://docs.stripe.com/api/subscriptions.md) support different billing models and can coexist on the same platform.

|  | Contracts | Subscriptions |
| --- | --- | --- |
| Optimized for | Flexibility, with different terms for each customer | Scale, with the same terms across many customers |
| Pricing | Negotiated rates through overrides on top of catalog pricing | Standard catalog pricing |
| Lifecycle | Defined service periods, with fixed or open-ended terms | Recurring with no end date unless canceled |
| Driven by | Sales-led negotiations | Customer self-service |

Contracts and subscriptions use the same [products](https://docs.stripe.com/api/products.md) and [prices](https://docs.stripe.com/api/prices.md). For example, you can reference a product priced at 50 USD per seat per month by both a subscription and a contract, with the contract applying negotiated pricing through overrides.

## Understand how contracts work

[Contracts](https://docs.stripe.com/api/v2/billing-contracts/contracts/object.md?api-version=2026-12-16.preview) include these building blocks for mapping to a negotiated deal:

- [Recurring price terms](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/object.md?api-version=2026-12-16.preview#v2_contract_term_object-recurring_price): Recurring prices from your catalog, with quantities and service periods.
- [Pricing override terms](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/object.md?api-version=2026-12-16.preview#v2_contract_term_object-pricing_override): The negotiated rates that differ from your standard catalog pricing (price override or percentage multiplier).
  - How overlapping overrides apply: When more than one pricing override term applies to the same term at the same time, Stripe uses the one with the lowest `priority` number. Overrides that you give a `priority` take precedence over overrides without one. Overrides without a `priority` are treated as equal. For example, for a 10 USD list price, override A (0.9, `priority` 40, January–May) and override B (8 USD, `priority` 60, January–September) result in prices of 9 USD for January–May, 8 USD for May–September, and 10 USD after that.
- [License quantity](https://docs.stripe.com/api/v2/billing-contracts/contract-term-quantity-changes/object.md?api-version=2026-12-16.preview): The seat or unit counts that you can change mid-contract period.
- [Billing settings](https://docs.stripe.com/api/v2/billing-contracts/contracts/object.md?api-version=2026-12-16.preview#v2_contract_object-billing_settings): The collection method and payment terms specific to the deal.
- Billing cycle anchor: The day that recurring prices bill on, for example, the first of each month. If you don’t set one, each recurring price term bills from its own start date.
- [Scheduled fees](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview#v2_create_contracts-terms-scheduled_fee): The products billed on explicit dates outside the recurring cycle, such as a setup or implementation fee.

### Contracts lifecycle

Contracts move through these statuses:

Contract lifecycle statuses (See full diagram at https://docs.stripe.com/billing/contracts)

```text
[Draft] -- Activate --> [Active]
[Active] -- Automatically, when nothing is left to bill --> [Ended]
[Active] -- Cancel --> [Canceled]
```

| Status | Description | Possible actions |
| --- | --- | --- |
| `draft` | The starting status for all contracts. The contract doesn’t bill the customer, and you can edit it. | - [Update](https://docs.stripe.com/billing/contracts.md#modify-terms-on-an-existing-contract) metadata and billing settings, and add, update, or remove terms. You can’t change an existing term’s price or product. To use a different price or product, remove the term and add a replacement. - Preview the first invoice. - [Activate](https://docs.stripe.com/billing/contracts.md#activate-a-contract) the contract to move it to `active`. It needs at least one `recurring_price` or `scheduled_fee` term. - Delete the contract. Deleting is permanent and only works on drafts. |
| `active` | The contract is in effect. Stripe creates invoices on the schedule that its terms define, and tracks payment in `collection_status`. | - [Update](https://docs.stripe.com/billing/contracts.md#modify-terms-on-an-existing-contract) the contract. You can add terms, change a term’s quantity or end date, and remove a term only before it starts (or a scheduled fee before its first bill date). You can’t change a term’s price or product, or its start date after it starts. Stripe prorates any changes. - [Cancel](https://docs.stripe.com/billing/contracts.md#cancel-a-contract) the contract to move it to `canceled`. You can’t delete an active contract. |
| `ended` | Nothing is left to bill: all recurring price terms ended, and Stripe billed every scheduled fee. A contract with an open-ended recurring price term doesn’t end by itself. | You can’t update, delete, or reactivate an ended contract. You can still retrieve it and [list its invoices](https://docs.stripe.com/billing/contracts.md#list-invoices-for-a-contract). Its `contract_number` becomes available to reuse. |
| `canceled` | You canceled the contract before it completed. It doesn’t bill anymore. | You can’t update, delete, or reactivate a canceled contract. You can still retrieve it and [list its invoices](https://docs.stripe.com/billing/contracts.md#list-invoices-for-a-contract). Its `contract_number` becomes available to reuse. |

Stripe keeps `ended` and `canceled` contracts so they stay available for your records.

The contract’s `status_transitions` object records when it was activated (`activated_at`), canceled (`canceled_at`), or ended (`ended_at`).

### Create a contract

Create a contract in `draft` status to map your billing cycle to your negotiated sales agreement, then activate it when you’re ready to begin billing.

#### Dashboard

To create a contract in the Dashboard:

1. On the [Contracts page](https://dashboard.stripe.com/contracts), click **Create contract**.
2. Select a customer and currency, then enter a contract number. The contract number is for your own reference, and it must be unique among your draft and active contracts. After a contract ends or you cancel it, you can reuse its number.
3. Choose a **Start date** and **End date**.
4. To add a recurring fee, click **Select recurring fees**, then choose an existing product and price.
5. Click **Continue**.
6. On the next screen, choose **Automatically charge default payment method on file** or **Email invoice to the customer to pay manually**. If you email the invoice, set **Payment due** to choose when the customer must pay it.
7. To apply a price adjustment to a recurring fee, click the plus symbol (+) next to the specific fee. Select **Change price**, **Apply discount**, or **Add markup**.
8. To apply a discount or markup, click the plus symbol (+) next to **Discounts and markup**, then enter the date range, the **Discount amount**, and whether it applies to **Everything** or to **Specific fees**.
9. Click **Save draft contract**. Stripe saves the contract in `draft` status.

#### API

[Create a contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview) with a recurring price term that references an existing price in your catalog. Add a pricing override term to replace its unit amount:

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "customer": "{{CUSTOMER_ID}}",
    "currency": "usd",
    "contract_number": "C-2026-0001",
    "terms": [
        {
            "type": "recurring_price",
            "lookup_key": "base_price",
            "recurring_price": {
                "price": "{{PRICE_ID}}",
                "quantity": "12",
                "starts_at": {
                    "type": "timestamp",
                    "timestamp": "2026-07-01T00:00:00Z"
                },
                "ends_at": {
                    "type": "timestamp",
                    "timestamp": "2027-07-01T00:00:00Z"
                }
            }
        },
        {
            "type": "pricing_override",
            "pricing_override": {
                "type": "overwrite",
                "starts_at": {
                    "type": "timestamp",
                    "timestamp": "2026-07-01T00:00:00Z"
                },
                "ends_at": {
                    "type": "timestamp",
                    "timestamp": "2027-07-01T00:00:00Z"
                },
                "criteria": [
                    {
                        "type": "include",
                        "terms": [
                            {
                                "type": "lookup_key",
                                "lookup_key": "base_price"
                            }
                        ]
                    }
                ],
                "overwrite": {
                    "unit_amount_decimal": "100"
                }
            }
        }
    ],
    "metadata": {},
    "billing_settings": {
        "collection_method": "send_invoice",
        "invoice_time_until_due": {
            "interval": "month",
            "interval_count": 1
        },
        "tax": {
            "type": "automatic"
        }
    }
  }'
```

Use `contract_number` for your own reference, up to 200 characters. It must be unique among your `draft` and `active` contracts. After a contract ends or you cancel it, you can reuse its number.

### Create a contract with scheduled fees 

Use scheduled fees to bill fixed charges that aren’t tied to the recurring billing cycle, such as setup fees, implementation charges, or one-off professional services. Each scheduled fee references a product from your catalog and specifies the amounts and dates to bill.

#### Dashboard

To add a scheduled fee when creating a contract in the Dashboard:

1. In the contract editor, click the plus symbol (+) next to **Scheduled fees**.
2. Select an existing product.
3. Enter the **Unit price**, **Quantity**, and **Bill date**.
4. Click **Save draft contract** for a new contract, or **Save changes** for an existing contract.

#### API

Include a `scheduled_fee` term when [creating a contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview). Set its `bill_schedule.type` to `custom` and specify the unit amount and bill date in `bill_schedule.custom`.

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "customer": "{{CUSTOMER_ID}}",
    "currency": "usd",
    "contract_number": "C-2026-0042",
    "terms": [
        {
            "type": "recurring_price",
            "recurring_price": {
                "price": "{{PRICE_ID}}",
                "quantity": "5",
                "starts_at": {
                    "type": "timestamp",
                    "timestamp": "2026-07-01T00:00:00Z"
                },
                "ends_at": {
                    "type": "timestamp",
                    "timestamp": "2027-07-01T00:00:00Z"
                }
            }
        },
        {
            "type": "scheduled_fee",
            "scheduled_fee": {
                "product": "{{PRODUCT_ID}}",
                "bill_schedule": {
                    "type": "custom",
                    "custom": [
                        {
                            "unit_amount_decimal": "50000",
                            "bill_at": {
                                "type": "now"
                            }
                        }
                    ]
                }
            }
        }
    ],
    "billing_settings": {
        "collection_method": "send_invoice",
        "invoice_time_until_due": {
            "interval": "month",
            "interval_count": 1
        },
        "tax": {
            "type": "automatic"
        }
    }
  }'
```

Use these parameters on the `scheduled_fee` term:

| Parameter | Description |
| --- | --- |
| [scheduled_fee.product](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview#v2_create_contracts-terms-scheduled_fee-product) | The ID of the product to bill. |
| [scheduled_fee.bill_schedule.custom[].unit_amount_decimal](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview#v2_create_contracts-terms-scheduled_fee-bill_schedule-custom-unit_amount_decimal) | A positive decimal string representing the unit price in the contract currency’s [minor units](https://docs.stripe.com/currencies.md#minor-units), before multiplying by `quantity`. The installment `quantity` defaults to `1` when omitted. For example, use `"50000"` with the default quantity to charge 500 USD. |
| [scheduled_fee.bill_schedule.custom[].bill_at](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview#v2_create_contracts-terms-scheduled_fee-bill_schedule-custom-bill_at) | When to bill this installment. Set `type` to `now` to bill immediately, or `timestamp` with a specific date. |
| [lookup_key](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview#v2_create_contracts-terms-lookup_key) | An optional user-provided key, unique across all terms on the contract, to identify this term for later updates or removal. |

To bill for a scheduled fee on a future date instead of immediately, set `bill_schedule.custom[].bill_at.type` to `timestamp`.

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "customer": "{{CUSTOMER_ID}}",
    "currency": "usd",
    "contract_number": "C-2026-0042",
    "billing_settings": {
        "collection_method": "send_invoice",
        "invoice_time_until_due": {
            "interval": "month",
            "interval_count": 1
        },
        "tax": {
            "type": "automatic"
        }
    },
    "terms": [
        {
            "type": "scheduled_fee",
            "lookup_key": "implementation_fee",
            "scheduled_fee": {
                "product": "{{PRODUCT_ID}}",
                "bill_schedule": {
                    "type": "custom",
                    "custom": [
                        {
                            "unit_amount_decimal": "100000",
                            "bill_at": {
                                "type": "timestamp",
                                "timestamp": "2026-10-01T00:00:00Z"
                            }
                        }
                    ]
                }
            }
        }
    ]
  }'
```

### Activate a contract

Activate a contract to finalize the draft and create the first invoice when applicable. After activation, the contract `status` changes to `active`.

#### Dashboard

To activate a contract in the Dashboard:

1. On the [Contracts page](https://dashboard.stripe.com/contracts), open a draft contract and click **Activate contract**.
2. Review the amount due, then click **Activate contract** to confirm.

#### API

[Activate the contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/activate.md?api-version=2026-12-16.preview).

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts/{{CONTRACT_ID}}/activate \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

### Modify terms on an existing contract

Update or remove recurring price terms on a draft or active contract. On an active contract, you can’t change a term’s start date or remove the term after it starts. Instead, update its end date to end it.

#### Dashboard

To modify terms in the Dashboard:

1. On the [Contracts page](https://dashboard.stripe.com/contracts), open the contract and click **Edit contract**.
2. Select an existing recurring fee, discount, or markup in the contract editor to update its details.
3. To add a new price term, click the plus symbol (+) next to **Recurring fees** or **Discounts and markups**.
4. To apply a price adjustment to an existing recurring fee, click the plus symbol (+) next to the specific fee. Select **Change price**, **Apply discount**, or **Add markup**.
5. To remove a pricing term, select it in the contract editor and click the remove symbol (:remove:). On an active contract, you can’t remove a pricing term after it starts.
6. Click **Save changes**.

#### API

[Update the contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/update.md?api-version=2026-12-16.preview) with `actions` to modify or remove a term. Select the term by its ID or `lookup_key`.

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts/{{CONTRACT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "actions": [
        {
            "type": "update_term",
            "update_term": {
                "term": {
                    "type": "lookup_key",
                    "lookup_key": "base_price"
                },
                "recurring_price": {
                    "quantity": "20"
                }
            }
        }
    ]
  }'
```

On an active contract, you can’t change `starts_at` after a term has started.

To remove a term, use the `remove_term` action type.

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts/{{CONTRACT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "actions": [
        {
            "type": "remove_term",
            "remove_term": {
                "term": {
                    "type": "lookup_key",
                    "lookup_key": "base_price"
                }
            }
        }
    ]
  }'
```

On an active contract, you can’t remove a term after it starts. Instead, update its `ends_at` to end it.

Responses include terms only when you pass `include: ["terms"]`. If a contract has more terms than the response contains, `terms.has_more` is `true`. [List contract terms](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/list.md?api-version=2026-12-16.preview) to get the rest.

### Manage scheduled fees on an existing contract 

After creating a contract, you can add scheduled fees, update their unbilled installments, or remove scheduled fees that the first bill date hasn’t passed for.

#### Dashboard

To manage scheduled fees in the Dashboard:

1. On the [Contracts page](https://dashboard.stripe.com/contracts), open the contract and click **Edit contract**.
2. To add a new scheduled fee, click the plus symbol (+) next to **Scheduled fees**, then select the product. Set a **Unit price**, **Quantity**, and **Bill date**.
3. To change an existing scheduled fee, select it in the contract editor and update its details. To remove it, select the fee and click **Remove scheduled fee**. You can’t update or remove a scheduled fee that has already been billed on an active contract.
4. Click **Save changes**.

#### API

[Update the contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/update.md?api-version=2026-12-16.preview) with [actions](https://docs.stripe.com/api/v2/billing-contracts/contracts/update.md?api-version=2026-12-16.preview#v2_update_contracts-actions) to manage scheduled fees.

To add a scheduled fee to an existing contract:

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts/{{CONTRACT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "actions": [
        {
            "type": "add_term",
            "add_term": {
                "type": "scheduled_fee",
                "scheduled_fee": {
                    "product": "{{PRODUCT_ID}}",
                    "bill_schedule": {
                        "type": "custom",
                        "custom": [
                            {
                                "unit_amount_decimal": "25000",
                                "bill_at": {
                                    "type": "now"
                                }
                            }
                        ]
                    }
                }
            }
        }
    ]
  }'
```

To update an existing scheduled fee, select it by ID or `lookup_key` and replace its remaining unbilled installments. This example changes the amount of a scheduled implementation charge while keeping its bill date:

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts/{{CONTRACT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "actions": [
        {
            "type": "update_term",
            "update_term": {
                "term": {
                    "type": "lookup_key",
                    "lookup_key": "implementation_fee"
                },
                "scheduled_fee": {
                    "bill_schedule": {
                        "type": "custom",
                        "custom": [
                            {
                                "unit_amount_decimal": "150000",
                                "bill_at": {
                                    "type": "timestamp",
                                    "timestamp": "2026-10-01T00:00:00Z"
                                }
                            }
                        ]
                    }
                }
            }
        }
    ]
  }'
```

To remove a scheduled fee before its first bill date:

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts/{{CONTRACT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "actions": [
        {
            "type": "remove_term",
            "remove_term": {
                "term": {
                    "type": "lookup_key",
                    "lookup_key": "implementation_fee"
                }
            }
        }
    ]
  }'
```

Updates replace the remaining unbilled installments. Billed installments are immutable. You can remove a scheduled fee only before its first bill date.

### Choose a collection method

Contracts support `send_invoice` and `charge_automatically` collection methods.

#### Dashboard

To choose a collection method in the Dashboard:

1. When creating a contract, go to **Billing and collections**. To update an existing contract, navigate to its details page and click **Edit contract**.
2. Select **Automatically charge default payment method on file** or **Email invoice to the customer to pay manually**. If you choose to email the invoice, set **Payment due** to choose when the customer must pay the invoice.
3. Click **Save draft contract** or **Save changes**.

#### API

Set [billing_settings.collection_method](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview#v2_create_contracts-billing_settings-collection_method) to one of the following values:

- `send_invoice`: Stripe sends the invoice to the customer, who pays it before the due date you set with [invoice_time_until_due](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview#v2_create_contracts-billing_settings-invoice_time_until_due). An outstanding invoice makes the contract’s `collection_status` become `past_due` after its due date, and `unpaid` 30 days after that due date.
- `charge_automatically`: Stripe attempts payment on each invoice using the default payment method. See [Collect contract payments automatically](https://docs.stripe.com/billing/contracts/automatic-collection.md) to set it up, monitor collection status, and recover failed payments.

To use a payment term other than 30 days, set `invoice_time_until_due` to the desired time.

For both collection methods, `collection_status` is separate from the contract’s lifecycle `status`. Use `past_due` as a grace period before an outstanding invoice reaches its unpaid deadline. An `unpaid` status means an invoice has reached that deadline, and you can suspend service according to your agreement with the customer. Stripe keeps new cycle invoices in draft while the contract is `unpaid`, for both collection methods. This status doesn’t cancel the contract, suspend service automatically, or stop collection on existing invoices. See [Monitor collection status](https://docs.stripe.com/billing/contracts/automatic-collection.md#monitor-collection-status) for all statuses, deadlines, and webhook events.

### Calculate tax

You can have [Stripe Tax](https://docs.stripe.com/tax.md) calculate tax on every contract invoice. The customer must have a recognized address, and your account must have [Stripe Tax set up with an origin address](https://docs.stripe.com/tax/set-up.md).

#### Dashboard

To set tax collection behavior in the Dashboard for a new or existing contract, select **Collect tax automatically** in the contract editor.

#### API

To calculate tax on every contract invoice, set `billing_settings.tax.type` to `automatic`. If you omit `tax`, Stripe doesn’t calculate tax (`off`). Scheduled fees use the product’s tax behavior (inclusive or exclusive).

### Cancel a contract

Cancel an active contract to stop further billing before it completes. You can specify whether to generate credit prorations for unused time.

#### Dashboard

To cancel a contract in the Dashboard:

1. Go to the [Contracts page](https://dashboard.stripe.com/contracts) and open an active contract.
2. Click the overflow menu (⋯), then select **Cancel contract**.
3. Choose whether to credit the customer for unused time.
4. Click **Cancel contract immediately**.

#### API

[Cancel the contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/cancel.md?api-version=2026-12-16.preview).

```curl
curl -X POST https://api.stripe.com/v2/billing/contracts/{{CONTRACT_ID}}/cancel \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "proration_behavior": "none"
  }'
```

The default `proration_behavior` is `prorated`. Set it to `none` to skip proration for all terms. To skip proration for only some terms, pass `terms[]` with a `proration_behavior` for each.

### List invoices for a contract

After activating a contract, Stripe generates [invoices](https://docs.stripe.com/api/invoices.md) according to its pricing and billing terms.

#### Dashboard

To view a contract’s invoices in the Dashboard:

1. On the [Contracts page](https://dashboard.stripe.com/contracts), open the contract and click the **Invoices** tab.
2. Select an invoice to open its invoice details page.

#### API

Use the [contract](https://docs.stripe.com/api/invoices/list.md?api-version=2026-12-16.preview#list_invoices-contract) parameter to [retrieve all invoices](https://docs.stripe.com/api/invoices/list.md) associated with a specific contract.

```curl
curl -G https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "contract={{CONTRACT_ID}}"
```

## Test contracts 

Use [test clocks](https://docs.stripe.com/billing/testing.md#test-clocks) to test your contract setup and simulate the advancement of time. Inspect the invoices and event notifications that Stripe generates as time advances.

## Limitations

Contracts don’t support all subscription features. Notable exceptions include the following.

- **Quotes**: [Quotes](https://docs.stripe.com/quotes.md) can’t create or update contracts.
- **Trials**: Contracts don’t have a trial status. To model a trial period, use pricing overrides to reduce pricing.
- **Discounts**: Contracts don’t support coupons and discounts. To reduce pricing, use pricing overrides.
- **Mandates**: Contract payments with `collection_method=charge_automatically` don’t support cards issued in India that require e-mandates.
- **Payment terms**: You can’t set `invoice_time_until_due` with `collection_method=charge_automatically`. Stripe attempts payment as soon as we finalize the invoice, so these invoices have no payment term.
- **Metered prices**: Contracts only support licensed recurring prices from your v1 product catalog. Metered prices aren’t supported.
- **Tax**: Contracts support automatic tax with Stripe Tax (`billing_settings.tax.type=automatic`), or no tax (`off`). You can’t attach tax rates to a contract or its terms. To charge a manual tax rate, add it to the contract’s draft invoice before Stripe finalizes it.
- **Checkout, payment links, and the customer portal**: You can’t create a contract from Checkout or payment links, and customers can’t view or manage contracts in the customer portal.
- **Connect**: Contracts don’t support `on_behalf_of`, `transfer_data`, or application fees.
- **Term limits**: A contract can have up to 30 terms, and you can create or change all of them in one request.
