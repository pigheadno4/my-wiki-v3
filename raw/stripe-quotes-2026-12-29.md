<!-- Source URL: https://docs.stripe.com/quotes -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How quotes work

Learn how to provide price estimates to customers before starting a subscription or invoice.

Quotes allow you to provide your customers with a price estimate for requested goods or services. You can combine recurring and one-off line items, and include any discounts or taxes. After your customer accepts the quote, you can convert it into a recurring *subscription* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis) or a one-time *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice). Use the Dashboard or API to [create and send a quote](https://docs.stripe.com/quotes/create.md). 

Quotes can’t create or update [contracts](https://docs.stripe.com/billing/contracts.md). An accepted quote can only become an invoice, a subscription, or a subscription schedule. To bill a negotiated agreement as a contract, create the contract with the Contracts API or in the Dashboard after the customer accepts.

## Quote statuses 

Quotes can transition between these statuses:

How a quote status changes (See full diagram at https://docs.stripe.com/quotes)

```text
[Draft] --> [Open]
[Draft] --> [Canceled]
[Open] --> [Accepted]
[Open] --> [Canceled]
```

| Status | Description | Possible actions |
| --- | --- | --- |
| `draft` | The starting status for all quotes. You can still edit the quote when it’s in draft status. | - [Finalize](https://docs.stripe.com/quotes/create.md#create-quote-dashboard) the quote to move it to an `open` status. - [Cancel](https://docs.stripe.com/quotes/create.md#cancel) the quote to move it to a `canceled` status. |
| `open` | The quote is finalized and awaiting action from the customer. You can only edit a limited set of fields, such as the expiration date, metadata, collection method, and some invoice settings. | - [Accept](https://docs.stripe.com/quotes/create.md#accept-quote-dashboard) the quote to move it to an `accepted` status. - [Cancel](https://docs.stripe.com/quotes/create.md#cancel) the quote to move it to a `canceled` status. |
| `accepted` | The customer accepted the quote. The quote generates an invoice, subscription, or subscription schedule. | N/A |
| `canceled` | The quote expired or was canceled. You can no longer accept it. | N/A |

### Quote numbers 

[Finalizing a quote](https://docs.stripe.com/api/quotes/finalize.md) moves it from `draft` to `open` and assigns it a `number`. The number consists of these parts:

- The prefix `QT`
- The customer’s invoice prefix
- The quote sequence
- The revision sequence

For example, `QT-68BB114-0001-1` is the first quote for a customer, and the quote is on the first revision. Quote number `QT-68BB114-0001-2` is the same quote, but on the second revision. `QT-68BB114-0002-1` is the second quote for the customer.

### Accepted quotes 

Accepted quotes automatically generate an invoice, subscription, or subscription schedule:

- **Quotes with recurring prices**: Stripe creates a subscription schedule if the effective date on the quote is in the future. Otherwise, Stripe creates a subscription. The first invoice on the subscription is in `draft` status with `auto_advance` set to `true`.
- **Quotes without recurring prices**: Stripe creates a `draft` invoice with `auto_advance` set to `false`. You can modify the invoice before finalizing and sending it to your customer for payment.

## Manage quotes

- [Create and send a quote](https://docs.stripe.com/quotes/create.md)
- [Cancel a quote](https://docs.stripe.com/quotes/create.md#cancel)
- [Download a quote PDF](https://docs.stripe.com/quotes/create.md#quote_pdf)
- [Renegotiate a quote](https://docs.stripe.com/quotes/clone.md)
