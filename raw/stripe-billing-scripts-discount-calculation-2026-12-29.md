<!-- Source URL: https://docs.stripe.com/billing/scripts/discount-calculation -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Customize discount calculations

Use scripts to calculate discounts using custom coupons.

You can use custom coupons without requesting preview access. [Create a custom coupon](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md#create-a-custom-coupon) using an available Stripe-authored script, or [author your own discount calculation script](https://docs.stripe.com/billing/scripts/discount-calculation.md#author-your-own-script).

Discount calculation extensions let you replace the default coupon discount calculation options provided by Stripe with your own business logic. Use custom coupons to calculate discounts from customer metadata, apply different discounts to different products, or enforce a maximum discount amount.

Example use cases include:

- Apply a percentage discount only to selected products or prices.
- Give different customers different discounts based on metadata.
- Cap a percentage discount at a maximum amount.
- Apply a discount based on the quantities of products purchased.

## Customize discount calculations 

> You’re responsible for ensuring your configuration is correct. Stripe doesn’t take responsibility for any issues that arise as a result of your configuration.
> 
> If your script raises an error (for example, returns an invalid result, throws an exception, or times out), Stripe defaults to standard functionality for the operation that caused the failure.

[Set up real-time failure notifications](https://docs.stripe.com/extensions/scripts/monitor-and-debug.md#receive-failures-in-real-time) to understand when and why Billing scripts fail.

Stripe includes two coupon types that you can use to calculate discounts: `percent_off` and `amount_off`. This extension point allows you to customize the discount calculation logic using a `custom` coupon type.

Your script receives the runtime context, configured values, and the item being evaluated, then returns the amount to subtract from the item’s gross amount.

### Author your own script

To customize discount calculation behavior, [author your own script](https://docs.stripe.com/billing/scripts/author-your-own.md#before-you-begin).

1. Create and upload your app using the [prorations extension walkthrough](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md), with `commerce.discount_calculation` as the extension point ID instead of `billing.prorations`.
2. Complete [upload review](https://docs.stripe.com/extensions/scripts/build-prorations-extension.md#upload), and [install the app](https://docs.stripe.com/stripe-apps/upload-install-app.md) in the account or sandbox where you create the coupon. For live mode, Stripe must approve your script before you can install and use it.
3. Configure the installed extension when you [create a custom coupon](https://docs.stripe.com/billing/scripts/discount-calculation.md#configure-your-extension-with-a-coupon), instead of activating it on the Billing customizations page.

> #### Verify your script
> 
> You’re responsible for verifying that your script reflects your desired functionality. Make sure you don’t enter any proprietary, confidential information (for example, *PII* (Personally identifiable information (PII) is information that, when used alone or with other relevant data, can identify an individual. Examples include passport numbers, driver's license, mailing address, or credit card information)), or malicious code.

## Before you begin

Before implementing a discount calculation script, familiarize yourself with [Coupons](https://docs.stripe.com/billing/subscriptions/coupons.md), [Discounts](https://docs.stripe.com/api/discounts/object.md), invoice finalization, and the [Billing scripts overview](https://docs.stripe.com/billing/scripts.md).

You also need:

- A [sandbox](https://docs.stripe.com/sandboxes.md) for development and testing.
- The [Stripe CLI](https://docs.stripe.com/cli.md), Node.js, pnpm, and the Stripe Apps CLI plugins required to build extensions.

In addition to the [global limitations for user-authored scripts](https://docs.stripe.com/billing/scripts/author-your-own.md#before-you-begin), discount calculation scripts have the following limitations:

- The script can’t change the items included on an invoice or modify the underlying prices.
- Multiple custom coupons can’t be applied to the same `Subscription`.
- Custom coupons can’t be applied to a `Customer` directly.
- Custom coupons can’t be used to provide direct invoice item level discounts. Calculated discounts are distributed evenly across all invoice items on the invoice.
- The returned discount amount must use the same currency as the item’s gross amount and must be non-negative.

## Use custom coupons on quotes

You can apply an extension-backed custom coupon to a quote using the quote’s `discounts` parameter or the Dashboard. Stripe runs the extension to calculate the quote’s discount. When you accept the quote, Stripe recalculates the discount for the resulting invoice or subscription. Your script should return the same amount for the same inputs.

Legacy script-backed coupons remain unsupported on quotes. You can’t apply extension-backed coupons directly to quote line items.

## Example implementation

Stripe provides this implementation as the [Percent off up to maximum](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md#percent-off-up-to-maximum) Stripe-authored script, which you can configure and use without writing code. The example below shows how the script applies a configurable percentage discount and caps the result at a maximum amount:

```typescript
import type { Commerce, Context, MonetaryAmount } from '@stripe/extensibility-sdk';
import { Decimal } from '@stripe/extensibility-sdk';

export interface PercentOffUpToMaximumConfig extends Record<string, unknown> {
  /**
   * Percentage of the invoice total to discount.
   * @displayName Percentage discount
   * @format percent
   */
  percentageDiscount: number;

  /**
   * Maximum monetary amount that can be discounted.
   * @displayName Maximum discount
   * @minimum :amount 0
   */
  maximumDiscount: MonetaryAmount;
}

function minimum(left: Decimal, right: Decimal): Decimal {
  return left.lte(right) ? left : right;
}

export default class PercentOffUpToMaximum implements Commerce.DiscountCalculation<PercentOffUpToMaximumConfig> {
  computeDiscounts(
    request: Commerce.DiscountCalculation.DiscountableItem,
    config: PercentOffUpToMaximumConfig,
    _context: Context
  ): Commerce.DiscountCalculation.DiscountResult {
    const { grossAmount } = request;
    const zero = Decimal.zero;

    if (
      grossAmount.currency !== config.maximumDiscount.currency ||
      !grossAmount.amount.isPositive() ||
      !config.maximumDiscount.amount.isPositive() ||
      config.percentageDiscount <= 0
    ) {
      return { discount: { amount: { amount: zero, currency: grossAmount.currency } } };
    }

    const percentage = Math.min(config.percentageDiscount, 1);
    const percentageDiscount = grossAmount.amount.mul(percentage);
    const cappedDiscount = minimum(
      minimum(percentageDiscount, config.maximumDiscount.amount),
      grossAmount.amount
    );

    return {
      discount: {
        amount: {
          amount: cappedDiscount.isNegative() ? zero : cappedDiscount,
          currency: grossAmount.currency,
        },
      },
    };
  }
}
```

### Key implementation points

This example illustrates the following best practices, which you should also follow when you author your own script:

- **Use configuration when needed**: If your script needs configurable values, define them as a configuration schema so account administrators can change the values without editing the script. Scripts that don’t need configurable values can omit configuration fields.
- **Non-negative result**: This script enforces that the returned amount is non-negative.

### Extension method

Implement the `computeDiscounts` function to define your custom discount logic:

```typescript
export default class MyDiscountCalculation implements Commerce.DiscountCalculation<MyDiscountCalculationConfig> {
  computeDiscounts(
    request: Commerce.DiscountCalculation.DiscountableItem,
    config: MyDiscountCalculationConfig,
    context: Context,
  ): Commerce.DiscountCalculation.DiscountResult {
    // ...
  }
}
```

#### Parameters

`computeDiscounts` receives the runtime context, configured values, and one `DiscountableItem`.

| Parameter | Description |
| --- | --- |
| `context` | A `Context` containing the extension invocation ID, extension type, livemode, and other runtime information. |
| `config` | The values configured for this extension. Define its TypeScript type and annotations so Stripe can validate and render the configuration form. |
| `request` | The gross amount of the invoice and the billing data that your discount logic can inspect. |

#### Returns

Return a `DiscountResult` containing one `discount.amount`. The amount is subtracted from the gross amount. Return zero when the item isn’t eligible or when your configuration can’t be applied.

### Input and output types

#### Input type

The `DiscountableItem` contains the following values:

| Field | Type | Description | **Description** |
| --- | --- | --- | --- |
| `grossAmount` | `MonetaryAmount` | The total amount before discounts. It includes a decimal `amount` and an ISO currency code. |
| `lineItems` | `Array<DiscountableLineItem>` | The individual items that make up the gross amount. Each item includes a subtotal, optional quantity, billing period, and optional price. |
| `billingReason` | `BillingReason` | The reason for billing, when available. |
| `customer` | `Customer` | The customer ID and metadata, when a customer is associated with the item. |

#### Billing reasons

The `billingReason` can be one of the following values:

- `automatic_pending_invoice_item_invoice`
- `contract_activate`
- `contract_cancel`
- `contract_cycle`
- `contract_update`
- `manual`
- `quote_accept`
- `subscription`
- `subscription_cancel`
- `subscription_create`
- `subscription_cycle`
- `subscription_threshold`
- `subscription_trial_ended`
- `subscription_update`
- `upcoming`

#### Line items, products, and prices

Each line item can include a price with its ID, metadata, product, price type, billing scheme, unit amount, and tiers. Recurring prices also include their interval, interval count, usage type, and meter. Products include their ID, name, and metadata.

Periods are either a one-time event or a time range with a start and end date. Use line-item data to apply discounts to selected products, prices, quantities, or service periods.

### Configuration

Configuration values are set when an account installs or configures your extension in a custom coupon. Define configuration as a TypeScript interface and use the supported SDK types, such as `MonetaryAmount`, `Decimal`, and `Timestamp`.

Use TSDoc annotations to provide Dashboard labels, defaults, and validation constraints. For example:

```typescript
import type {MonetaryAmount} from '@stripe/extensibility-sdk';

interface DiscountConfiguration extends Record<string, unknown> {
  /**
   * @displayName Percentage discount
   * @format percent
   */
  percentageDiscount: number;

  /**
   * @displayName Maximum discount
   * @minimum :amount 0
   */
  maximumDiscount: MonetaryAmount;
}
```

See [define configuration and custom input](https://docs.stripe.com/extensions/scripts/define-config-and-schemas.md) for supported types and annotations.

### Validation and errors

Your script must:

- Return a `DiscountResult` with `discount.amount.amount` and `discount.amount.currency` on every invocation.
- Return a non-negative discount amount.
- Return a discount amount that doesn’t exceed `grossAmount.amount`.
- Return a currency that matches `grossAmount.currency`.
- Preserve decimal precision by using the SDK’s decimal type instead of converting amounts to native JavaScript numeric values and possibly losing precision.

Stripe validates the result before applying it. Invalid results or runtime script failures cause the extension call to fail, and Stripe doesn’t retry failed discount-calculation requests. Return a zero discount when an item isn’t eligible or when required values don’t match. If the script fails, Stripe falls back to a zero discount amount.

## Test your extension

Write unit tests for each business rule in your extension’s `src/index.test.ts`. Include tests for:

- Percentage calculations and maximum caps.
- Currency mismatches and zero or empty inputs.
- Multiple line items, quantities, and tiered prices.
- Each billing reason your extension supports.
- Customer and subscription metadata rules.
- Invalid configuration and validation boundaries.

Test in a sandbox before activating the extension for live invoices. Build the app to regenerate and validate its configuration schema, then upload and install it in the sandbox. After you confirm the results, configure and activate the extension for the intended account.

## Configure your extension with a coupon

Configure your extension by creating a new `custom` coupon from either the Dashboard or the API.

#### Dashboard

1. Go to the [Create a coupon](https://dashboard.stripe.com/coupons/create) page in the Dashboard.
2. Enter a coupon name. Under **Type**, select **Custom**.
3. Select **Customize**, then select **Change** in the **Discount calculator** dialog.
4. Select your installed extension or an available Stripe-authored script, which starts app installation if needed. Wait for installation to finish.
5. If required, set the configuration for the extension, then select **Save**.
6. Set the coupon’s other options, then select **Create coupon**.

#### API

1. Use [Create a coupon](https://docs.stripe.com/api/coupons/create.md) to create a new coupon.
2. Set `custom.extension.id` to your [extension ID](https://docs.stripe.com/billing/scripts/discount-calculation.md#find-extension-id).
3. To select a specific version, set the optional `custom.extension.version` field to the extension’s semantic version.
4. If your extension requires configuration, set `custom.configuration` to its configuration values.
5. Set the `type` field with value `custom`.
6. Set other valid fields for the coupon.
7. Send the request to create the coupon.

### Find your extension ID 

After you upload and install your app, find the extension ID in the Dashboard:

1. Open [Installed apps](https://dashboard.stripe.com/apps/installed) in the account or sandbox where you installed your app.
2. Select your app, then select **Extensions**.
3. Open the row actions menu for your discount calculation extension and select **Integration details**.
4. Copy the **Extension ID**, which starts with `extnpro_`. Use it as `custom.extension.id` when creating the coupon.

Use the extension ID rather than your app ID or the extension point ID, `commerce.discount_calculation`. The **Version** field in the same dialog shows the extension’s semantic version.

After creating the coupon, [apply it to a subscription](https://docs.stripe.com/billing/subscriptions/coupons.md#discount-subscriptions) in your sandbox. Check the resulting invoice to verify that the calculated discount matches your configuration before using the coupon in live mode.

## Use custom coupons as retention offers

Use custom coupons as retention offers in customer portal cancellation flows. These offers display the coupon’s name and duration, not a predicted discounted price or savings amount. Stripe calculates the discount after applying the coupon.

To configure and test a retention offer in a sandbox:

1. In your sandbox, [create a custom coupon](https://docs.stripe.com/billing/scripts/discount-calculation.md#configure-your-extension-with-a-coupon) with a descriptive **Name** that explains the discount to your customers.
2. Open [customer portal settings](https://dashboard.stripe.com/settings/billing/portal), expand **Cancellations**, and select your coupon under **Retention Coupon**. See [Deflect cancellations in the customer portal](https://docs.stripe.com/customer-management/cancellation-page.md#cancellation-deflection).
3. Open the [Customers page](https://dashboard.stripe.com/customers) in your sandbox and select a customer with an active subscription. On the customer’s details page, open the overflow menu and select **Open customer portal**.
4. Start the subscription cancellation flow, verify the coupon’s name and duration, and accept the retention offer.
5. Check the resulting invoice to verify that the calculated discount matches your coupon’s configuration.

You can’t use custom coupons in customer portal subscription-update confirmation flows or as retention offers on subscriptions with active [prebilling](https://docs.stripe.com/billing/subscriptions/prebilling.md).

## Best practices

- Check currencies before calculating a discount and return a zero discount on a mismatch.
- Keep the calculation deterministic by using only the request, configuration, and context. Discount calculation scripts can’t make network calls or reference external state.
- Use SDK types such as `Decimal` and `MonetaryAmount` along with TSDoc annotations to get built-in configuration validation.
- Use customer, product, and price metadata for eligibility instead of hard-coding IDs.
- Test invoices with several line items to verify that the intended discount applies to the invoice’s gross amount.

## See also

- [Define configuration and custom input](https://docs.stripe.com/extensions/scripts/define-config-and-schemas.md)
- [Billing scripts](https://docs.stripe.com/billing/scripts.md)
