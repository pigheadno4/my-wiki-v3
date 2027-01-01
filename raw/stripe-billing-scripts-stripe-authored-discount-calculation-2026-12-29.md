<!-- Source URL: https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Discount calculation

Configure Stripe-authored scripts to customize discount calculation behavior.

You can use custom coupons without requesting preview access. [Create a custom coupon](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md#create-a-custom-coupon) using an available Stripe-authored script, or [author your own discount calculation script](https://docs.stripe.com/billing/scripts/discount-calculation.md#author-your-own-script).

Use the following scripts to customize how discounts are calculated for custom coupons. Configure these scripts when you create a coupon in the Dashboard or with the API.

> You’re responsible for making sure your configuration is correct. Stripe doesn’t take responsibility for any issues that arise as a result of your configuration.
> 
> In preview, if customization fails for any reason or causes harm, Stripe reserves the right to default to standard functionality and/or pause subscription processing. To understand the default behavior, see the descriptions of each [available script](https://docs.stripe.com/billing/scripts/stripe-authored.md#use-cases).

## Create a custom coupon 

Review the [custom coupon limitations](https://docs.stripe.com/billing/scripts/discount-calculation.md#customize-discount-calculations). You don’t need to upload an app to use a Stripe-authored script.

#### Dashboard

In the Dashboard, go to the [Create a coupon](https://dashboard.stripe.com/coupons/create) page.

1. Enter a coupon name. Under **Type**, select **Custom**.
2. Select **Customize**, then select **Change** in the **Discount calculator** dialog.
3. Select an available Stripe-authored script to install its app if needed. Wait for installation to finish.
4. Set the script’s configuration options, then select **Save**.
5. Set the coupon’s other options, then select **Create coupon**.

#### API

To create a custom coupon with the API, use [Create a coupon](https://docs.stripe.com/api/coupons/create.md) with `type=custom`, the script’s extension ID in `custom.extension.id`, and its configuration in `custom.configuration`. The following sections include a request for each script.

Creating a custom coupon with one of these Stripe-authored extensions automatically installs its app if needed. You don’t need to install the app in the Dashboard first.

[Apply the coupon to a subscription](https://docs.stripe.com/billing/subscriptions/coupons.md#discount-subscriptions) in your [sandbox](https://docs.stripe.com/sandboxes.md) and check the resulting invoice to verify the discount before using the coupon in live mode.

## Percent off up to maximum 

This script applies a percentage discount to the invoice total and caps the discount at a maximum monetary amount. The maximum amount must use the invoice currency. If the currencies don’t match, Stripe applies no discount.

Use this script to offer a percentage discount while limiting the maximum discount exposure on an invoice.

[View the source code on GitHub](https://github.com/stripe/coupon-extensions/tree/main/extensions/percent_off_up_to_maximum).

### Configuration options 

#### Dashboard

In the [custom coupon flow](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md#create-a-custom-coupon), select **Percent off up to maximum** and set:

- **Percentage discount**: The percentage of the invoice total to discount.
- **Maximum discount**: The largest monetary amount the coupon can discount.

#### API

Create a coupon for 20% off, up to 50 USD. Set `percentage_discount` to a fraction between 0 and 1, and `maximum_discount.amount` in the [currency’s minor unit](https://docs.stripe.com/currencies.md#minor-units).

```curl
curl https://api.stripe.com/v1/coupons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=custom \
  -d duration=once \
  -d "custom[extension][id]=extnpro_61VNBQZHk9pFy0u0v41CyIAestM89Jwe" \
  -d "custom[configuration][percentage_discount]=0.2" \
  -d "custom[configuration][maximum_discount][amount]=5000" \
  -d "custom[configuration][maximum_discount][currency]=usd"
```

### Example 

Configure the script for 20% off, up to a maximum of 50 USD.

**Discount below the maximum**

- Invoice total: 200 USD
- Percentage discount: 40 USD
- Discount applied: 40 USD
- Customer pays: 160 USD

**Discount reaches the maximum**

- Invoice total: 400 USD
- Percentage discount: 80 USD
- Discount applied: 50 USD
- Customer pays: 350 USD

## Buy one, get one free and quantity promos 

This script supports buy one, get one free (BOGO) and other quantity promotions by letting you configure the number of units a customer must purchase and the number of additional units they can receive for free.

It selects products using an exact metadata key and value, combines quantities when the same product appears on multiple invoice lines, and discounts the cheapest eligible units first. Allows targeted quantity discounts for specific products with no purchase requirement when **Purchase quantity** is set to 0.

Use this script for quantity-based promotions on selected products.

[View the source code on GitHub](https://github.com/stripe/coupon-extensions/tree/main/extensions/buy_x_get_y_free).

### Configuration options 

#### Dashboard

Before creating the coupon, add the metadata key and value to each eligible product.

In the [custom coupon flow](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md#create-a-custom-coupon), select **BOGO and quantity promos** and set:

- **Purchase quantity**: The number of units the customer must purchase before free units are available. Can be 0.
- **Free quantity**: The maximum number of additional units that can be free.
- **Product metadata key** and **Product metadata value**: Identify eligible products. Metadata matching is exact and case-sensitive.

#### API

Create a coupon that discounts up to 2 additional units after purchasing 3 units of each eligible product. Add `promo=bogo` to each eligible product’s metadata. Set `purchase_quantity` to an integer of 0 or greater and `free_quantity` to an integer of 1 or greater.

```curl
curl https://api.stripe.com/v1/coupons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=custom \
  -d duration=once \
  -d "custom[extension][id]=extnpro_61VNBQZ5l596XHhc441CyIAestM89KK0" \
  -d "custom[configuration][purchase_quantity]=3" \
  -d "custom[configuration][free_quantity]=2" \
  -d "custom[configuration][metadata_matcher][key]=promo" \
  -d "custom[configuration][metadata_matcher][value]=bogo"
```

### Example 

An eligible product costs 20 USD per unit. Set the **Purchase quantity** to 3 and the **Free quantity** to 2.

- Buying 3 units applies no discount.
- Buying 4 units discounts 1 unit, for a 20 USD discount.
- Buying 5 or more units discounts 2 units, for a maximum 40 USD discount.

The purchase quantity and free quantity apply independently to each eligible product.

## Price-targeted amount off 

This script applies a fixed monetary discount once to each invoice line item whose price has an exact metadata key and value. Stripe caps each line’s discount at its subtotal and caps the combined discount at the invoice total. The configured amount must use the invoice currency.

Use this script to take a fixed amount off selected prices without discounting unrelated invoice items.

[View the source code on GitHub](https://github.com/stripe/coupon-extensions/tree/main/extensions/price_targeted_amount_off).

### Configuration options 

#### Dashboard

Before creating the coupon, add the metadata key and value to each eligible price.

In the [custom coupon flow](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md#create-a-custom-coupon), select **Price-targeted amount off** and set:

- **Fixed amount off**: The amount to discount from each matching line item.
- **Price metadata key** and **Price metadata value**: Identify eligible prices. Metadata matching is exact and case-sensitive.

#### API

Create a coupon for 10 USD off each matching line item. Add `promo=amount_off` to each eligible price’s metadata. Set `fixed_amount_off.amount` in the [currency’s minor unit](https://docs.stripe.com/currencies.md#minor-units).

```curl
curl https://api.stripe.com/v1/coupons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=custom \
  -d duration=once \
  -d "custom[extension][id]=extnpro_61VNBQZybCuP90CS241CyIAestM89ERE" \
  -d "custom[configuration][fixed_amount_off][amount]=1000" \
  -d "custom[configuration][fixed_amount_off][currency]=usd" \
  -d "custom[configuration][metadata_matcher][key]=promo" \
  -d "custom[configuration][metadata_matcher][value]=amount_off"
```

### Example 

Configure a 10 USD discount for prices with matching promotion metadata. An invoice contains matching line items with subtotals of 50 USD and 8 USD, plus a nonmatching line item of 30 USD.

- First matching line discount: 10 USD
- Second matching line discount: 8 USD, capped at its subtotal
- Nonmatching line discount: 0 USD
- Total discount: 18 USD

## Price-targeted percent off 

This script applies a percentage discount to each invoice line item whose price has an exact metadata key and value. Stripe adds the discounts from all matching lines and applies the combined amount to the invoice.

Use this script to apply a percentage promotion to selected prices without discounting unrelated invoice items.

### Configuration options 

#### Dashboard

Before creating the coupon, add the metadata key and value to each eligible price.

In the [custom coupon flow](https://docs.stripe.com/billing/scripts/stripe-authored/discount-calculation.md#create-a-custom-coupon), select **Price-targeted percent off** and set:

- **Percentage off**: The percentage to discount from each matching line item’s subtotal.
- **Price metadata key** and **Price metadata value**: Identify eligible prices. Metadata matching is exact and case-sensitive.

#### API

Create a coupon for 25% off matching line items. Add `promo=percent_off` to each eligible price’s metadata. Set `percentage_off` to a fraction between 0 and 1.

```curl
curl https://api.stripe.com/v1/coupons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=custom \
  -d duration=once \
  -d "custom[extension][id]=extnpro_61VNBQZg1wGBsG6SF41CyIAestM89XaC" \
  -d "custom[configuration][percentage_off]=0.25" \
  -d "custom[configuration][metadata_matcher][key]=promo" \
  -d "custom[configuration][metadata_matcher][value]=percent_off"
```

### Example 

Configure a 25% discount for prices with matching promotion metadata. An invoice contains matching line items with subtotals of 80 USD and 20 USD, plus a nonmatching line item of 40 USD.

- First matching line discount: 20 USD
- Second matching line discount: 5 USD
- Nonmatching line discount: 0 USD
- Total discount: 25 USD

## See also

- [Stripe-authored scripts](https://docs.stripe.com/billing/scripts/stripe-authored.md)
- [Customize discount calculations](https://docs.stripe.com/billing/scripts/discount-calculation.md)
