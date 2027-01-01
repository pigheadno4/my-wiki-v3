<!-- Source URL: https://docs.stripe.com/billing/subscriptions/manage-subscriptions-requiring-attention -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Manage subscriptions that require attention

Find subscriptions that require attention and fix the issues that prevent their invoices from finalizing.

If a subscription invoice fails to finalize, use its error message to identify what needs to change in your billing setup. The invoice stays in `draft` and can’t accept payment. The subscription can remain `active` and continue generating invoices.

Check `collection_details.requires_attention` on the subscription for the most recently recorded invoice finalization failure. This read-only property doesn’t change the subscription’s status or your customer’s access.

## Find subscriptions that require attention

In the Dashboard, open the [Subscriptions page](https://dashboard.stripe.com/subscriptions?requires_attention_reason=failed_invoice_finalization) with the **Requires attention** filter applied.

To use the API instead, [retrieve a subscription](https://docs.stripe.com/api/subscriptions/retrieve.md) to check its collection details, or [search subscriptions](https://docs.stripe.com/api/subscriptions/search.md) for a recorded attention reason. Search results can temporarily show outdated data.

```curl
curl -G https://api.stripe.com/v1/subscriptions/search \
  -u "<<YOUR_SECRET_KEY>>:" \
  --data-urlencode "query=-collection_details.requires_attention.reason:null"
```

## Identify the failed invoice

In the Dashboard, open the details page for the invoice that failed to finalize. The error message on that page explains why the invoice couldn’t finalize.

To use the API instead, read `failed_invoice_finalization.invoice` when `reason` is `failed_invoice_finalization`. It identifies the invoice from the subscription’s most recently recorded failed finalization attempt. The `failed_invoice_finalization.failed_at` property records when that attempt failed as a Unix timestamp in seconds.

```json
{
  "id": "sub_123",
  "object": "subscription",
  "status": "active",
  "collection_details": {
    "requires_attention": {
      "reason": "failed_invoice_finalization",
      "failed_invoice_finalization": {
        "invoice": "in_123",
        "failed_at": 1797436800
      }
    }
  }
}
```

[Retrieve the referenced invoice](https://docs.stripe.com/api/invoices/retrieve.md) and read `last_finalization_error.message` in its [last finalization error](https://docs.stripe.com/api/invoices/object.md#invoice_object-last_finalization_error). This error describes a problem that prevents the invoice from becoming ready for payment, not a declined payment attempt.

## Fix the underlying issue

Use the table to identify common causes and how to resolve them.

If the subscription’s settings caused the issue, correct those settings for future invoices. Review the existing draft invoice separately before retrying.

| Error message | What to do |
| --- | --- |
| “When `automatic_tax[enabled]=true`, enough customer location information must be provided to accurately determine tax rates for the customer.” | Add or correct the customer’s billing location information for tax calculation. See [customer_tax_location_invalid](https://docs.stripe.com/error-codes.md#customer-tax-location-invalid). |
| “Your account cannot currently make live charges.” | Review your account status in the Dashboard and resolve any outstanding requirements before retrying. |
| “The account referenced in the `destination` parameter is missing the required capabilities: `transfers` or `legacy_payments` are required on the `destination` account.” | Resolve the destination account’s capability requirements or use an eligible destination. |
| “The currency {currency} is no longer supported. Use {substitute_currency} instead.” | Cancel the existing subscription and create a new subscription in a supported currency. You can’t delete a subscription invoice, and you must finalize it before you can void it. If the unsupported currency prevents finalization, leave the invoice in `draft` instead of retrying the same operation. |
| “Invoice amount_due is too small to pay with {payment_method_type}.” | Use a compatible payment method with a lower minimum. If additional amounts are due, include them on the invoice to meet the minimum. See [amount_too_small](https://docs.stripe.com/error-codes.md#amount-too-small). |
| “There are no payment method types available to pay this invoice.” | Review `payment_settings.payment_method_types` and your invoice defaults. Consider payment methods the customer has already provided, and include the default payment method’s type if it’s compatible with the invoice and its currency. See [invoice_no_payment_method_types](https://docs.stripe.com/error-codes.md#invoice-no-payment-method-types). |
| “The Connect application’s Stripe account must be activated in order to take application fees.” | Complete activation for the platform’s Stripe account before collecting application fees. |
| “Invoice amount_due is too large to pay with {payment_method_type}.” | Manually split the amount owed across multiple invoices that each stay within the payment method’s limit, or use a compatible payment method with a higher limit. See [amount_too_large](https://docs.stripe.com/error-codes.md#amount-too-large). |
| “The account referenced in the `destination` parameter is not connected to your account.” | Reconnect the destination account or correct `transfer_data.destination` where applicable. |
| “The account referenced in the `on_behalf_of` parameter is not connected to your account. Remove the `on_behalf_of` parameter or reconnect the account.” | Reconnect the account or correct the `on_behalf_of` setting where applicable. |

## Retry finalization and verify recovery

1. After you fix the issue for the referenced draft invoice, decide whether Stripe handles collection automatically or you manage it yourself. Set `auto_advance` accordingly, then [finalize the invoice](https://docs.stripe.com/api/invoices/finalize.md). For more details, see [Automatic invoice advancement](https://docs.stripe.com/invoicing/integration/automatic-advancement-collection.md).
2. [Retrieve the subscription](https://docs.stripe.com/api/subscriptions/retrieve.md) to check `collection_details`. Stripe clears it to `null` after the referenced invoice or an invoice created after the referenced invoice from the same subscription successfully finalizes, provided Stripe hasn’t recorded a failure after that successful finalization. Clearing happens asynchronously and can take time. Finalizing an invoice created before the referenced invoice doesn’t clear the current failure.
3. Review older draft invoices separately. Clearing `collection_details` doesn’t finalize, void, or collect payment on them. Before finalizing an older draft, decide whether to collect payment, void it, or mark it uncollectible. If you need to finalize it before making that decision, set `auto_advance` to `false` to prevent automatic collection. You can also leave it as a draft.
