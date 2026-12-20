<!-- Source URL: https://docs.stripe.com/use-stripe-apps/salesforce-order-management -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe app for Salesforce Order Management

Learn about the Stripe app for Salesforce Order Management.

> For integrating with Salesforce CRM, Core, and Platform, we recommend using the [Stripe app for Salesforce Platform](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/overview.md).

The Stripe app for Salesforce Order Management is a managed package that you install on top of Order Management to enable payment capture and refund for the order servicing supported use cases. It comes with both an asynchronous and synchronous adapter to handle payments and refunds.

## Before you begin

1. A storefront hosted on Salesforce B2C Commerce Cloud and Salesforce Order Management on the Salesforce Core Platform.
2. Salesforce Commerce Cloud cartridge for collecting payments with Stripe *or* Salesforce payments on Commerce Cloud.
3. An integration enabled between SalesforceB2C Commerce Cloud and Salesforce Order Management.
4. Access to CommercePayments API enabled by the PaymentPlatform org permission.
5. Salesforce CommercePayments is only available for orgs with API version 49.0 and later. Commerce Payments is only available in the Lightning Experience.

## Core concepts

### PaymentIntent

A PaymentIntent is a Stripe term that refers to a transaction created at Stripe to track a payment from creation through the checkout process, which might trigger additional authentication steps. You do this by implementing the [Payment Intents API](https://docs.stripe.com/payments/payment-intents.md). Locate the payment intent in Salesforce Order Management by locating the Gateway Reference Number (`GatewayRefNumber`) field against the payment authorization record for an order summary.

### Payment authorization

A payment authorization is relevant to both Stripe and the Salesforce OMS. An authorized amount is a sum that a business transmits to a credit or debit card processor to make sure a customer has sufficient funds to complete a purchase—the approved amount of money to be charged.

There are two [capture modes](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-capture_method) in the Stripe LINK cartridge for Salesforce B2C Commerce Cloud—authorize and capture. If the LINK cartridge is set up to authorize a payment during checkout, then Salesforce Order Management creates a payment authorization record. You can view the payment authorization against an order summary using this route:

**Order Summary Record > Order Payment Summary Record > Payment Authorizations in Related Tab**

If you don’t see `Refunds` in the **Related** tab, contact your Salesforce administrator and include the payment authorization related list on the page layout (as shown):
![](https://b.stripecdn.com/docs-statics-srv/assets/sfom-payment-auth-sc1.bb4f7cb8c5bce6a76d45fa975c210894.png)

The PaymentIntent ID (pi_XXXXXX) at Stripe is stored in the Gateway Reference Number (`GatewayRefNumber`) field of the payment authorization record. The Processing Mode (`ProcessingMode`) is set as `External`, which implies that the payment authorization was processed outside the Salesforce payment platform.

### Payment

If the capture mode in the Stripe LINK cartridge is set to `Capture`, then the payment is captured from the customer. In this case, a payment record is created in Salesforce Order Management. You can view the payment against an order summary using this route:

**Order Summary Record > Order Payment Summary Record > Payments in Related Tab**

If you don’t see `Refunds` in the **Related** tab, contact your Salesforce administrator and include the payments related list on the page layout (as shown):
![](https://b.stripecdn.com/docs-statics-srv/assets/sfom-payment-sc1.8c48be7fc8849db13914a5f363fba750.png)

### Balance Transaction ID

The Balance Transaction ID (`txn_XXXXXXXXX`) against the PaymentIntent (`pi_XXXXXX`) at Stripe is stored in the Gateway Reference Number (`GatewayRefNumber`) field. The Processing Mode (`ProcessingMode`) field value is set as `External`, which means the payment was processed outside the Salesforce payment platform. In the event the payment was authorized in Salesforce B2C Commerce Cloud Storefront, and the amount was captured in Salesforce OMS later, the payment record is represented as shown:
![](https://b.stripecdn.com/docs-statics-srv/assets/sfom-baltxn-sc1.7eae0d579cb7f583f4270517d7bd5ab3.png)

The Salesforce Payment Gateway ID (`SFXXXXX`) against the Payment Intent (`pi_XXXXXX`) at Stripe is stored in the Gateway Reference Number (`GatewayRefNumber`) field. The Processing Mode (`ProcessingMode`) field value is set as `Salesforce`, which implies that the payment was processed by the Salesforce payment platform.

### Refund

If a refund is initiated from Salesforce OMS, you can trace it to a Refund record by following this route:

**Order Summary Record > Order Payment Summary Record > Refunds (in the Related tab)**

If you don’t see `Refunds` in the **Related** tab, contact your Salesforce administrator and include the Refunds related list in the page layout (as shown):
![](https://b.stripecdn.com/docs-statics-srv/assets/sfom-refund-sc1.6ac94b1ed3162b35735ca3bbf0e6bd70.png)

The Salesforce Payment Gateway ID (`SFXXXXX`) is stored in the Gateway Reference Number (`GatewayRefNumber`) field. The Processing Mode (ProcessingMode) is set as `Salesforce`, which implies that the refund was processed by the Salesforce payment platform.

### Payment gateway logs

You can view logs for the transactions made with the Salesforce Platform by navigating to **Order Summary Record > Order Payment Summary Record > Gateway Logs** in the **Related** tab. If you don’t see the gateway logs in the **Related** tab, contact your Salesforce administrator and include the gateway logs in the related page layout, or execute this SOQL in Developer Console or SOQL Builder in VS Code:

```sql
SELECT Id, OrderPaymentSummaryId, ReferencedEntityId, Request, Response, SfRefNumber, SfResultCode, GatewayRefNumber, GatewayAuthCode, GatewayDate, GatewayMessage, GatewayResultCode, GatewayResultCodeDescription, InteractionStatus FROM PaymentGatewayLog
```

## See also

- [Component Overview](https://docs.stripe.com/use-stripe-apps/salesforce-order-management/overview.md)
- [Installation Guide](https://docs.stripe.com/use-stripe-apps/salesforce-order-management/installation.md)
- [Operations and Maintenance](https://docs.stripe.com/use-stripe-apps/salesforce-order-management/operations-and-maintenance.md)
- [Testing](https://docs.stripe.com/use-stripe-apps/salesforce-order-management/testing.md)
