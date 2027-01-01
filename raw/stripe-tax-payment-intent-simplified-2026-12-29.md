<!-- Source URL: https://docs.stripe.com/tax/payment-intent/simplified -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Basic Stripe Tax API

Use the basic Stripe Tax API integration with PaymentIntents for automatic tax transaction management.

The basic Stripe Tax API integration lets you calculate tax and link calculations to PaymentIntents. Stripe automatically manages tax transactions and reversals in the payment lifecycle. This is the recommended approach for most PaymentIntents use cases.

Stripe Tax offers more than one way to integrate with PaymentIntents, depending on how much control you need.

> #### Choose the right tax integration
> 
> Stripe offers two ways to handle tax with PaymentIntents. Choose your method based on how much control you need:
> 
> - Use **this basic integration** if you want Stripe to handle tax transactions and reversals automatically. Refund reversals use flat-amount distribution.
> - Use the [custom Stripe Tax API](https://docs.stripe.com/tax/payment-intent/custom.md) if you need line-item level control over tax reversals, or control over when transactions are recorded.

Stripe only calculates tax in jurisdictions where you have an active [tax registration](https://docs.stripe.com/tax/registering.md). Without a registration in the customer’s location, the calculation returns zero tax. To learn more, see [Understand zero tax amounts](https://docs.stripe.com/tax/zero-tax.md).

A diagram providing a high level overview of the tax api integration outlined in this doc (See full diagram at https://docs.stripe.com/tax/payment-intent/simplified)

```text
[Server] -- Calculate tax with API --> [Stripe]
[Stripe] -- Total amount and tax breakdown --> [Server]
[Server] -- Adjust total amount and display tax information --> [Client]
[Client] -- Submit payment --> [Server]
[Server] -- Submit payment with Tax Calculation --> [Stripe]
[Stripe] -- Record Tax Transaction --> [Stripe]
[Client] -- Request a refund --> [Server]
[Server] -- Request a refund --> [Stripe]
[Stripe] -- Record a Tax Reversal --> [Stripe]
[Stripe] -- Report for filing taxes with all recorded transactions and refunds --> [Server]
```

## Calculate tax

Calculating tax typically requires your customer’s location. You can:

You can also use a [two-step confirmation](https://docs.stripe.com/payments/build-a-two-step-confirmation.md) integration to calculate tax with a Payment Element between the payment collection and confirmation steps.

- Use the [Address Element](https://docs.stripe.com/elements/address-element.md) to take advantage of autocomplete and localization features to collect your customer’s full address. This helps ensure the most accurate tax calculation.
- Estimate tax based on the customer’s [IP address](https://docs.stripe.com/tax/payment-intent/simplified.md#calculate-tax).
- Collect address details using your own custom form.

Pass the transaction details and customer address information to the [calculate tax](https://docs.stripe.com/api/tax/calculations/create.md) API to get a new Tax `Calculation` object.

```curl
curl https://api.stripe.com/v1/tax/calculations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d currency=usd \
  -d "line_items[0][amount]=1000" \
  -d "line_items[0][reference]=L1" \
  -d "line_items[0][tax_code]=txcd_99999999" \
  -d "customer_details[address][line1]=920 5th Ave" \
  -d "customer_details[address][city]=Seattle" \
  -d "customer_details[address][state]=WA" \
  -d "customer_details[address][postal_code]=98104" \
  -d "customer_details[address][country]=US" \
  -d "customer_details[address_source]=shipping"
```

The response includes the total amount and a tax breakdown. See the [Tax Calculation object](https://docs.stripe.com/api/tax/calculations/object.md) for the full response structure.

```json
// Tax Calculation response (minimized)
{
  "id": "taxcalc_1234567890",
  "amount_total": 1082,
  "tax_amount_exclusive": 82,
  "tax_amount_inclusive": 0,
  ...
}
```

## Link tax calculation to the PaymentIntent

[Create or modify a PaymentIntent](https://docs.stripe.com/payments/quickstart-payment-intents.md) on your server. Set `hooks.inputs.tax.calculation` to the Tax `Calculation` ID and `amount` to `tax_calculation.amount_total` from the [Tax Calculation](https://docs.stripe.com/api/tax/calculations/object.md) response. Storing the calculation ID in `metadata` alone doesn’t link it or enable automatic tax transaction recording.

For an existing Payment Element integration, update the PaymentIntent before confirmation and display the calculated total to your customer. If the cart or customer address changes, create a new calculation, update both `amount` and `hooks.inputs.tax.calculation`, and refresh the displayed total.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1082 \
  -d currency=usd \
  -d "automatic_payment_methods[enabled]=true" \
  -d "hooks[inputs][tax][calculation]={{CALCULATION_ID}}"
```

### Supported endpoints

The following endpoints support setting a calculation on a PaymentIntent.

- Create: [/v1/payment_intents](https://docs.stripe.com/api/payment_intents/create.md)
- Update: [/v1/payment_intents/:id](https://docs.stripe.com/api/payment_intents/update.md)
- Confirm: [/v1/payment_intents/:id/confirm](https://docs.stripe.com/api/payment_intents/confirm.md)
- Capture: [/v1/payment_intents/:id/capture](https://docs.stripe.com/api/payment_intents/capture.md)

### Limitations

- You can only link new calculations to a PaymentIntent until it transitions to a `succeeded` state.
- A tax calculation can transition to only one tax `Transaction`. If multiple PaymentIntents transition to a `succeeded` state with the same linked calculation, accounting reflects only the first one.

## Resulting Stripe actions 

If the PaymentIntent is correctly linked to the Tax `Calculation` object, Stripe automatically:

- Creates a tax transaction from the calculation after the PaymentIntent transitions to a `succeeded` state
- Performs a [flat amount](https://docs.stripe.com/tax/payment-intent/custom.md#reversals-partial-flat-amount) tax reversal of a tax transaction for any refunds (created with API or Dashboard) for the PaymentIntent
- Creates a tax reversal for a reversal, if a refund has failed
- Includes the total tax information in `PaymentIntent` receipts

Don’t duplicate automatic recording with `create_from_calculation`, refund-reversal calls, or a tax-recording webhook. Keep your fulfillment webhook and [verify its signature](https://docs.stripe.com/webhooks.md#verify-events).

> #### Tax transaction reporting
> 
> Stripe automatically records tax transactions for this integration. These transactions have a `source_type` of `external` in the [Stripe Data schema](https://docs.stripe.com/data/schema.md). Stripe creates them from the linked Tax Calculation, not directly from the PaymentIntent. The `id` column in [tax reports](https://docs.stripe.com/tax/reports.md#itemized-exports) contains the ID number of the associated PaymentIntent.
> 
> The `payment_intent` source type is deprecated and might appear in historical data.

Stripe won’t:

- Recalculate tax based on PaymentIntent changes
- Change the PaymentIntent amount based on the linked tax calculation
- Alter the tax transaction amount based on the PaymentIntent captured amount
- Automatically create a tax reversal for disputes

## Integrate taxes for your Connect platform with the Stripe Tax and Payment Intents APIs

The Payment Intents API works with connected accounts on your Connect platform. This means that if you calculate tax using a connected account, you can link the tax calculation to a PaymentIntent created using that connected account.

> This integration doesn’t support destination charges when you create a tax calculation on a connected account and a `PaymentIntent` on the platform account. Using `on_behalf_of` doesn’t change the account requirement. If `automatic_tax[liability]` assigns liability to the connected account, create the tax calculation and `PaymentIntent` on the connected account. If the platform is liable, create both on the platform account. To use a destination charge with connected-account tax liability, use the [custom integration](https://docs.stripe.com/tax/payment-intent/custom.md).

## Optional: Retrieve automatically committed tax transactions

Use the [/v1/tax/associations/find](https://docs.stripe.com/api/tax/associations/find.md) endpoint to retrieve information about the tax transactions that Stripe created (or failed to create) for a PaymentIntent. This allows you to verify that your integration works as intended, handle card dispute cases, or review what was created automatically.

```curl
curl -G https://api.stripe.com/v1/tax/associations/find \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "payment_intent={{PAYMENT_INTENT_ID}}"
```

If your PaymentIntent succeeds and is refunded afterwards, you might receive the following response.

> The Tax reversals are only recorded and appear in the Tax Association object after several minutes.

```json
// TaxAssociation find response
{
  "id": "taxa_1PXmsbE5ebw4kUHWxtSTF08x",
  "object": "tax.association",
  "calculation": "taxcalc_1PXmsRE5ebw4kUHW9SOln70o",
  "payment_intent": "pi_1PXmsSE5ebw4kUHWK7FIhQlS",
  "tax_transaction_attempts": [
    {
      "source": "pi_1PXmsSE5ebw4kUHWK7FIhQlS",
      "status": "committed",
      "committed": {
        "transaction": "tax_1PXmsRE5ebw4kUHWLyVEiMis"
      }
    },
    {
      "source": "re_1PXmsSE5ebw4kUHWK7FIhQlS",
      "status": "committed",
      "committed": {
        "transaction": "tax_1PXmsgE5ebw4kUHW7Gg8jvpX"
      }
    }
  ]
}
```

## See also

- [Custom Stripe Tax API](https://docs.stripe.com/tax/payment-intent/custom.md)
- [Test your tax integration](https://docs.stripe.com/tax/testing.md)
- [Reporting and filing](https://docs.stripe.com/tax/reports.md)
- [Use Stripe Tax with Connect](https://docs.stripe.com/tax/connect.md)
- [Stripe Tax with Checkout](https://docs.stripe.com/tax/checkout.md)
