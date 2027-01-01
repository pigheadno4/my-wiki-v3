<!-- Source URL: https://developer.paypal.com/platforms/seller-onboarding/after-payment.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Onboard sellers after payment
description: Connect your sellers to PayPal after they accept their first
  payment on your platform, streamlining the onboarding process.
badges:
  - type: neutral
    text: API
---

# Onboard sellers after payment (/platforms/seller-onboarding/after-payment)



## How it works [#how-it-works]

You can connect your sellers to PayPal after they accept the first payment from a buyer on your platform.

## Know before you code [#know-before-you-code]

> **Info:**
>
> ### To use this integration, you must [#to-use-this-integration-you-must]
>
> * Be an [approved partner](/platforms/get-started).
> * Have an access token
> * Inform your sellers of [PayPal's Seller Protection policy](https://www.paypal.com/webapps/mpp/security/seller-protection), so they are aware of use cases that invalidate that protection, such as shipping to an address other than the one in the transaction confirmation.
>
> [Get access token](/platforms/get-started#exchange-your-api-credentials-for-an-access-token)

> **Info:**
>
> ### This integration uses the Partner Referrals API: [#this-integration-uses-the-partner-referrals-api]
>
> * The payment features available to your sellers vary by the type of onboarding you choose. See [onboarding options](/platforms/seller-onboarding) for more information.
> * Use Postman to explore and test PayPal APIs.
>
> [See Partner Referrals API](/api/partner-referrals/v2)

## Seller eligibility [#seller-eligibility]

The first payment from the buyer will be pending until the seller goes through the full onboarding flow, which includes confirming their PayPal Business account.

If a seller doesn't have a PayPal Business account, they must create one during the onboarding flow. PayPal sends an email to the seller which includes a link to go through onboarding, create their account, and grant you permissions. If the seller doesn't create an account before **30 days**, the transaction is canceled and the payment is returned to the buyer.

In the first transaction before **a seller without a PayPal Business account** onboards, the following features are available:

* Only the PayPal Branded Checkout which is the PayPal button.
* Immediate capture of payments which are funds that are taken from the buyer immediately with an instant and delayed disbursement.

In the first transaction before **a seller with an existing PayPal Business account** onboards, the full capabilities of [PayPal Checkout](/platforms/checkout/standard/) are available.

After a seller goes through the onboarding flow, the following features will be available:

* Authorization payments which are funds that are placed on hold on the buyer's card.
* PayPal Credit, Venmo, Pay Later, and Alternative payment methods.
* [Multiseller payments](/platforms/checkout). If you are using multiseller payments, you must create an account before you onboard. Sellers cannot create an account during the onboarding flow when using multiseller payments.

**Onboarding after payment doesn't support:**

* PayPal personal accounts. All sellers must use a PayPal Business account.
* Expanded Checkout with card field customization.
* [Saving payment methods](/platforms/checkout/save-payment-methods/).

## 1. Set up webhooks [#1-set-up-webhooks]

Webhooks are HTTP callbacks that receive notification messages for events. You can subscribe to webhooks from the developer portal or by making an API call.

Subscribe to the following webhooks for onboarding:

* `MERCHANT.ONBOARDING.COMPLETED`: This webhook is triggered when the seller has fulfilled all required onboarding and has given you permissions.
* `MERCHANT.PARTNER-CONSENT.REVOKED`: This webhook is triggered when the seller has removed your permissions.

To subscribe to webhooks from the developer portal:

1. Select **Apps & Credentials**.
2. Select the name of your REST app.
3. Go to **Sandbox Webhooks > Add Webhook**.
4. Enter the URL for your listener.
5. Add the event name by clicking the associated check boxes and select **Save**.

You can also subscribe to webhooks by making an API call, see [Webhooks](/api/webhooks/v1/webhooks-post) for the sample requests and responses.

## 2. Make payment [#2-make-payment]

To make a payment from a buyer to a seller, follow the steps on [Set up payments](/platforms/checkout/standard). To create an order, pass the email address of the seller you want to onboard in the `email_address` field of the `payee` object. Set intent to CAPTURE to capture funds immediately. For more information on your BN code (build notation code), see [PayPal-Partner-Attribution-ID](/api/rest/requests/#paypal-partner-attribution-id).

### Modify the code [#modify-the-code]

Copy the sample request and modify it as follows:

* Replace `ACCESS-TOKEN` with your access token.
* Replace `BN-CODE` with your BN code.

### Sample request [#sample-request]

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
 -H 'Content-Type: application/json' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
 -d '{
 "intent": "CAPTURE",
 "purchase_units": [{
   "amount": {
     "currency_code": "USD",
     "value": "100.00"
   },
   "payee": {
     "email_address": "seller@example.com"
   },
   "payment_instruction": {
     "disbursement_mode": "INSTANT",
     "platform_fees": [{
       "amount": {
         "currency_code": "USD",
         "value": "25.00"
       }
     }]
   }
 }]
}'
```

> **Info:** **Important:** If Onboard After Payment isn't enabled in the REST app settings in the developer portal, and the `email_address` field of the `payee` object isn't associated with a PayPal account connected to your platform, an HTTP 422 error is returned. For more information, see [HTTP status codes](/api/rest/responses#http-status-codes).

## 3. Send seller signup link [#3-send-seller-signup-link]

Sellers are notified by email that a payment is pending when they receive payment. The seller must sign up or log in to their PayPal account with the email that the notification was sent. The seller is then asked to grant you permission to act on their account on their behalf. If the seller wants to use a different email address, the seller will still need to sign up for an account with the email address where the notification was sent before creating a new account with a different email.

> **Info:** **Note:** Several countries have additional regulations related to receiving payment. Tell the seller to check their accounts after logging in for any pending tasks.

## 4. Track seller onboarding status [#4-track-seller-onboarding-status]

Seller onboarding is complete when the seller:

* Creates a PayPal account.
* Grants you permission to perform payment.
* Confirms the email address of the account.

After the seller is notified of payment, the seller has 30 days to complete onboarding. If the seller doesn't complete onboarding within 30 days, the payment is returned to the buyer.

The `MERCHANT.ONBOARDING.COMPLETED` webhook sends a notification when a seller has fulfilled all onboarding requirements.

## 5. Refund pending transactions [#5-refund-pending-transactions]

You will not be able to refund a payment on behalf of the seller until they have onboarded. Merchants cannot cancel pending transactions.

The following are options for cancelling pending payments:

* Tell the seller to complete onboarding, then refund the payment (recommended).
* Wait 30 days. The payment will be automatically cancelled after 30 days of pending.
* Request the buyer to cancel the payment in their account.

## Next steps [#next-steps]

> **Info:** PayPal Checkout
>
> Integrate PayPal Checkout to accept payments.
