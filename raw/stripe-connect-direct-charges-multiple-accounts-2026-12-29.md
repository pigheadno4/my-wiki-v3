<!-- Source URL: https://docs.stripe.com/connect/direct-charges-multiple-accounts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Share payment methods across multiple accounts for direct charges

Save payment details on your platform and clone them to connected accounts for making direct charges.



To create direct charges on multiple connected accounts using the same saved payment information, use this approach. Otherwise, use [our guide for creating direct charges](https://docs.stripe.com/connect/direct-charges.md).

## Save payment details on your platform 

When collecting payment details from your customer, set them up for future use and save them on your platform. You only need to set up each payment method once.

### Create a customer on your platform 

On your platform, use the [Customers API](https://docs.stripe.com/api/customers.md) to create a `Customer` object representing your customer.

```curl
curl https://api.stripe.com/v1/customers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "name=Jenny Rosen"
```

### Create a SetupIntent on your platform 

When you collect the customer’s payment method details, use the [Setup Intents API](https://docs.stripe.com/api/setup_intents.md) to create a *SetupIntent* (The Setup Intents API lets you build dynamic flows for collecting payment method details for future payments. It tracks the lifecycle of a payment setup flow and can trigger additional authentication steps if required by law or by the payment method) on your platform and associate it with the customer.

```curl
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}"
```

If your platform is in a different country than your connected accounts, the setup performed on your platform might not be sufficient. For example, if your platform is in the US, the setup process might not trigger the authentication required for direct charges in countries subject to [SCA enforcement](https://docs.stripe.com/strong-customer-authentication.md#sca-enforcement). To make sure that your setup meets the requirements of the connected account’s country, you might need to use [on_behalf_of](https://docs.stripe.com/api/setup_intents/create.md#create_setup_intent-on_behalf_of) to specify a connected account in that country.

> You can accept a payment on your platform (not a direct charge on the connected account) when collecting payment details to save and clone to connected accounts. To do so, instead of creating a SetupIntent, create a PaymentIntent with [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-setup_future_usage). The funds from the PaymentIntent on your platform account go directly to your platform’s balance.

### Confirm the SetupIntent 

Send the SetupIntent’s [client_secret](https://docs.stripe.com/api/setup_intents/object.md#setup_intent_object-client_secret) to your front end and use our client-side SDKs or UI components to collect payment details and confirm the SetupIntent. For example, you can [use the Payment Element to collect payment information and confirm the SetupIntent](https://docs.stripe.com/payments/save-and-reuse.md?payment-ui=elements#collect-payment-details).

Confirming on the client allows the customer to go through any flows required to set up their payment details for future use, such as authentication with *3D Secure* (3D Secure (3DS) provides an additional layer of authentication for credit card transactions that protects businesses from liability for fraudulent card payments).

A successful confirmation creates a *PaymentMethod* (PaymentMethods represent your customer's payment instruments, used with the Payment Intents or Setup Intents APIs) and attaches it to the customer for future use.

## Clone the PaymentMethod and create direct charges on connected accounts 

After you have a PaymentMethod set up for future use on your platform, clone it to a connected account and create a direct charge.

### Clone the PaymentMethod to the connected accounts 

Use the Payment Methods API to clone the PaymentMethod saved on your platform account to each desired connected account, as shown in the following example. Specify the connected account ID as the Stripe account, and pass the IDs of the Customer and PaymentMethod saved on your platform.

> You can clone only certain types of PaymentMethods. Cloning supports PaymentMethods that have `type` set to either `card` or `us_bank_account`.

```curl
curl https://api.stripe.com/v1/payment_methods \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "customer={{PLATFORM_CUSTOMER_ID}}" \
  -d "payment_method={{PAYMENT_METHOD_ID}}"
```

The cloned PaymentMethod is an independent object with a unique ID. It isn’t linked to, or kept in sync with, the PaymentMethod on your platform. However, the cloned PaymentMethod inherits the setup performed on your platform account, so you don’t need to set it up again on the connected account.

For India-issued cards and UPI, cloning a PaymentMethod doesn’t clone its e-mandate. You must [recreate the mandate on the connected account](https://docs.stripe.com/india-recurring-payments.md?integration=paymentIntents-setupIntents#cloning).

### Create and confirm a PaymentIntent on a connected account 

Use the [Payment Intents API](https://docs.stripe.com/api/payment_intents.md) to create and confirm a *PaymentIntent* (The Payment Intents API tracks the lifecycle of a customer checkout flow and triggers additional authentication steps when required by regulatory mandates, custom Radar fraud rules, or redirect-based payment methods) on a connected account using the cloned PaymentMethod:

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d currency=USD \
  -d amount=1099 \
  -d off_session=true \
  -d confirm=true
```

Creating a charge with the cloned PaymentMethod consumes it, because it’s not attached to a customer. However, consuming the clone doesn’t affect the original PaymentMethod saved on your platform. You can’t reuse the consumed clone, but you can clone the platform PaymentMethod again and use the new clone for another charge.

### Set up recurring payments on a connected account 

To use a cloned PaymentMethod for recurring direct charges on a connected account, you must create a Customer object on the connected account and attach the cloned PaymentMethod to it. Then, instead of creating PaymentIntents, create a *Subscription* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis) using the cloned PaymentMethod and attached Customer.

> The Customer object you create on the connected account has no association with the original object stored on your platform. You must update all instances to keep information updates in sync.

For India-issued cards and UPI, cloning a PaymentMethod doesn’t clone its e-mandate. You must [set up the cloned PaymentMethod for a Subscription](https://docs.stripe.com/india-recurring-payments.md?integration=subscriptions#subscription-cloning) to create a new mandate.

## Handle customer and payment updates 

If you don’t collect recurring payments, you don’t need to create a Customer and persistent PaymentMethod on the connected account. To update customer or payment method data, you only need to update the objects on your platform. You clone the PaymentMethod for each direct charge, which ensures that you always use the current platform version.

If you collect recurring payments, and you update the Customer or PaymentMethod on your platform, you must also update the corresponding objects saved on any connected accounts. If you update the original PaymentMethod on your platform, clone it again and attach the new clone to the Customer and subscription on the connected account. Repeat the process for each connected account that stores a clone for recurring payments.
