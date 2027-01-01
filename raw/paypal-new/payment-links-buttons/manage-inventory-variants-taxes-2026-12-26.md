<!-- Source URL: https://developer.paypal.com/payment-links-buttons/manage-inventory-variants-taxes.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Manage inventory, variants, and taxes
description: Configure inventory limits, variants, and item-level taxes,
  discounts, and fees.
badges:
  - type: neutral
    text: No-code
  - type: neutral
    text: UI Editor
---

# Manage inventory, variants, and taxes (/payment-links-buttons/manage-inventory-variants-taxes)



Use the Payment Links and Buttons dashboard to build flexible purchase experiences while configuring pricing, variants, taxes, inventory behavior, and alerts to fit your platform's needs.

## Prerequisites [#prerequisites]

1. Log in to your [PayPal Business Account](https://www.paypal.com/business/open-business-account?_ga=2.49411041.673139926.1760916697-1259758161.1760473483).
2. From the navigation menu, select **Pay & Get Paid** > **Create Payment Links and Buttons** or **Create Shopping Cart Buttons**.

## Manage inventory [#manage-inventory]

Keep product quantities accurate with inventory tracking and alerts.

1. Select **Show More Options** in your dashboard and turn on **Inventory**.
2. Enter **Item ID**, **Quantity in stock**, and **Alert quantity** to receive email notifications when inventory is low or out of stock.
3. Choose whether customers can purchase out-of-stock items.

## Variants [#variants]

Variants let you offer up to five variations per item, such as color, size, or type.

1. In the dashboard, select **Show More Options** and turn on **Variants**.
2. Enter a variant name and list up to 10 options for that variant.
3. Images and prices are supported only for the options of the first variant.

## Taxes, discounts, and fees [#taxes-discounts-and-fees]

Use the **Checkout** tab to configure taxes, discounts, and fees for each item. These settings help customers see accurate prices at checkout.

### Shipping address collection [#shipping-address-collection]

In the **Checkout** tab, turn off **Shipping address** if you do not want to collect a shipping address. You can use this for digital goods or services that do not require any shipping.

### Set shipping fees [#set-shipping-fees]

1. In the **Checkout** tab, turn on **Shipping fee**.
2. From the **Shipping fee** dropdown, choose one of the following options:

* **Use shipping from my settings** to apply the domestic and international shipping rates in your account settings.
* **Use a quantity-based shipping fee** to charge different shipping amounts based on the quantity purchased.
* **Use a specific shipping fee** to charge a flat amount, regardless of the quantity purchased.
* **Free shipping** does not charge shipping and shows **FREE** at checkout.
* **Shipping not applicable** hides shipping fee options at checkout.

The following table describes other options you can turn on in the **Checkout** tab.

| Type         | Description                                                                                                                                         | How to set it                                                                                                                                                                                 |
| :----------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Taxes        | Set tax rates for each item, including custom rates. If your country requires tax-inclusive pricing, make sure the item price already includes tax. | In the **Checkout** tab, turn on **Taxes**. Then select **Use tax from my settings** or **Use a specific tax rate**, and choose **Percentage**, **Flat amount**, or **Taxes not applicable**. |
| Discounts    | Apply automatic discounts to each item and variant.                                                                                                 | In the **Checkout** tab, turn on **Discounts**. Then choose **Amount Off** (fixed amount), **Percentage** (percentage off the price), or **No discount** from the drop-down menu.             |
| Handling fee | Add a single handling fee for this item, regardless of how many units a customer buys.                                                              | In the **Checkout** tab, turn on the **Handling fee** and enter the fee amount.                                                                                                               |
