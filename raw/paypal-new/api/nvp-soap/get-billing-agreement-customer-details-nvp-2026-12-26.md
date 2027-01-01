<!-- Source URL: https://developer.paypal.com/api/nvp-soap/get-billing-agreement-customer-details-nvp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: GetBillingAgreementCustomerDetails API operation (NVP)
badges:
  - type: neutral
    text: API
---

# GetBillingAgreementCustomerDetails API operation (NVP) (/api/nvp-soap/get-billing-agreement-customer-details-nvp)



> **Note:** **Important:** This API operation has been deprecated starting with API version 54.0 and later.

## Get customer details [#get-customer-details]

To get customer details on an existing billing agreement, use the [`GetExpressCheckoutDetails`](/api/nvp-soap/get-express-checkout-details-nvp/) or the
[`BAUpdate`](/api/nvp-soap/ba-update-nvp/) operations.

If you get a status of canceled or that the agreement does not exist, you'll need to create a billing agreement.

## Set up a billing agreement [#set-up-a-billing-agreement]

1. Initiate an Express Checkout transaction using [`SetExpressCheckout`](/api/nvp-soap/set-express-checkout-nvp/) and set the amount value to zero.
2. Check your buyer's checkout status or get their information with [`GetExpressCheckoutDetails`](/api/nvp-soap/get-express-checkout-details-nvp/).
3. Use [`CreateBillingAgreement`](/api/nvp-soap/create-billing-agreement-nvp/)  to create the billing agreement.

## Additional information [#additional-information]

* [Setting up a billing agreement](/archive/express-checkout/integration-guide/ECReferenceTxns#billing-agreements)
* [API error codes](/api/nvp-soap/errors/)
