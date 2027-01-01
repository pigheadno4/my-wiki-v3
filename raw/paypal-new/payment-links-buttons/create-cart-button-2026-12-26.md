<!-- Source URL: https://developer.paypal.com/payment-links-buttons/create-cart-button.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Create shopping cart button
description: Create shopping cart buttons and add them to your website.
badges:
  - type: neutral
    text: No-code
  - type: neutral
    text: UI Editor
---

# Create shopping cart button (/payment-links-buttons/create-cart-button)



You can add Add to Cart and View Cart buttons to your website without building a custom integration. Use the PayPal Business Dashboard to define product details, pricing, and checkout behavior, then copy the generated code snippets into your site. You can also customize the layout and styling of your buttons to match the look and feel of your website and brand.

* Add to Cart button helps customers select and store products in their shopping cart so they can continue browsing or shopping before completing the purchase.
* View Cart button helps customers review the items they add, modify quantities, and proceed to checkout.

## Prerequisites [#prerequisites]

* [PayPal business account](https://www.paypal.com/business/open-business-account?_ga=2.49411041.673139926.1760916697-1259758161.1760473483)
* Website HTML access

## Create shopping cart buttons [#create-shopping-cart-buttons]

1. Log in to your [PayPal business account](https://www.paypal.com/business/open-business-account?_ga=2.49411041.673139926.1760916697-1259758161.1760473483).
2. In the navigation menu, select **Pay & Get Paid** > **Create Shopping Cart Buttons**.
3. Enter the details in the **Product**, **Checkout**, and **Confirmation** tabs.
4. Select **Build it**.
5. Copy the generated code snippets to place the buttons on your website. A downloadable PDF with detailed instructions is available on this page.
6. Select **More Actions** > **Settings** > **Cart buttons** to customize button appearance and preview the customization.

**Note**: If you select **Settings** while you are still building a button, the editor is replaced by the **Settings** page, and any unsaved changes are lost.

For more information on customization, see [Customize checkout](/payment-links-buttons/customize).

## Add shopping cart buttons [#add-shopping-cart-buttons]

Add both the View Cart and Add to Cart buttons after you create your shopping cart buttons so the cart works correctly.

### Add the View Cart button [#add-the-view-cart-button]

1. Open your website editor.
2. Copy the **Part 1 View Cart** code from the UI:
   * Paste it once into your site's `<head>` on each page.
   * If you can't edit the `<head>`, paste it at the top of the `<body>`.
3. Copy the **Part 2 View Cart** code:
   * Paste it into a visible location in the `<body>` that appears on every page, such as the site navigation.
   * You can paste Part 2 in more than one location if needed.
4. Save your changes.

### Add the Add to Cart button [#add-the-add-to-cart-button]

1. Open your website editor.
2. In the page's `<body>`, paste the Add to Cart button code where you want it to appear, ideally near the product.
3. Save changes.
4. Repeat steps for each product on the page.

## Test buttons [#test-buttons]

Test the workflow to ensure the buttons function correctly.

1. Refresh your website to confirm all buttons appear correctly.
2. Make a test purchase on your site.
3. Verify the transaction in your PayPal account.
4. Refund the test transaction when finished.

## Common issues [#common-issues]

**Site builder doesn't expose the HTML `<head>`**

* If your site builder doesn't allow access to the `<head>`, paste the Part 1 code at the top of your page's `<body>`, above the Part 2 code.
