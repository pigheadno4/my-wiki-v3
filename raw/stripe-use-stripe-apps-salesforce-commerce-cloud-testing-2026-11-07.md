<!-- Source URL: https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/testing -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe app for Salesforce B2C Commerce Cloud Testing integration

Learn about testing your SFRA integration.

After you install the cartridge and integrate it according to the instructions, try to place an order on your sandbox to test the storefront functionality.

You can find a number of [test credit card numbers](https://docs.stripe.com/testing.md) that you can use to test a variety of scenarios. However, the test cards only work while using your test secret and publishable API keys. You can’t use real credit card numbers with your test API keys.

Monitor and test the integration against the Stripe Dashboard before going live. Stripe functions largely the same with both test and live transactions (aside from what credit card numbers you can use). After you’ve completed and tested your integration, change your two Stripe API keys to take your integration live.

## Checkout

1. Add a product into the cart and view the cart page or expand the mini cart.

2. Click **Checkout** and check out as a Guest or log into your account.

3. Fill the shipping address or select shipping address from the saved address and select the shipping method.

4. Click **Next: Payment**.

5. Fill in the billing address or select the billing address from the saved address, fill in the email and phone number and select the payment method as **Credit card** and enter test data from the [Stripe docs](https://docs.stripe.com/testing.md) or use the card number `4242424242424242` and any CVV and expiration date.
![](https://b.stripecdn.com/docs-statics-srv/assets/testing-billing.5b22eb5c55cfd346eb8f6875486e137c.png)
   
6. Click **Next: Place Order**.
![](https://b.stripecdn.com/docs-statics-srv/assets/testing-confirmation.3f48225e4cccaefe1a62fdeff435646e.png)
   
   If your test transaction was successful, the confirmation page will open.

## Checkout using the Payment Request Button

1. Make sure you have at least one saved address and one credit card in your browser (Chrome).

2. Add a product into the cart and view the cart page or expand the mini cart.

3. Click **Checkout** and check out as a Guest or log into your account.

4. Fill in the shipping address or select the shipping address from a saved address and select the shipping method.

5. Click **Next: Payment**.

6. Click **Pay now**.
![](https://b.stripecdn.com/docs-statics-srv/assets/testing-paynow-button.d007d96ba5fd7c218c217e8f0c433ef2.png)
   
7. When the dialog opens, fill in the payment information and click the **Pay**.
![](https://b.stripecdn.com/docs-statics-srv/assets/testing-paymentsheet.db72272e07c385adf33c688bffad7149.png)
   
8. Enter any CVC code and click **Confirm**.
![](https://b.stripecdn.com/docs-statics-srv/assets/testing-paymentsheet-cvc.a3e176633d118ce3c186c174193bb39e.png)
   
9. Clicking **Confirm** redirects you to the last page of the checkout. Click **Place Order**.
![](https://b.stripecdn.com/docs-statics-srv/assets/testing-placeorder.edd7d82e1f398e4242e780b4dd36cee6.png)
   
   The confirmation page opens.
![](https://b.stripecdn.com/docs-statics-srv/assets/testing-order-confirmation.07971ecaf576cebf3f5099ce6acbbc4d.png)
