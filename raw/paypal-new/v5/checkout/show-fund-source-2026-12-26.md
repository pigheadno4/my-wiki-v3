<!-- Source URL: https://developer.paypal.com/v5/checkout/show-fund-source.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Display funding source used
description: Customize your PayPal Checkout experience by displaying the funding
  source used by the buyer on the confirmation page or notification.
badges:
  - type: neutral
    text: JavaScript SDK v5
  - type: neutral
    text: STANDARD
---

# Display funding source used (/v5/checkout/show-fund-source)



Display the funding source used to your buyers to provide a unique experience.

If you have a confirmation page or notification in your checkout workflow, display the payment source the payer selected.

For example, if the payer paid with Venmo, show Venmo as the payment source on the confirmation page or notification.

## Know before you code [#know-before-you-code]

> **Info:**
>
> ### You need a developer account to get sandbox credentials [#you-need-a-developer-account-to-get-sandbox-credentials]
>
> PayPal uses the following REST API credentials, which you can get from the developer dashboard:
>
> * **Client ID**: Authenticates your account with PayPal and identifies an app in your sandbox.
> * **Client secret**: Authorizes an app in your sandbox. Keep this secret safe and don't share it.
>
> [Dashboard](/dashboard/)
>
> [Read the guide](/sandbox-testing/overview)

> **Info:**
>
> ### PayPal Checkout [#paypal-checkout]
>
> This feature modifies an existing PayPal Checkout integration and uses the following:
>
> * [JavaScript SDK:](/sdk/js/reference) Adds PayPal-supported payment methods.
> * [Orders REST API:](/api/orders/v2) Create, update, retrieve, authorize, and capture orders.
>
> [PayPal Checkout](/checkout)

> **Info:**
>
> ### Explore PayPal APIs with Postman [#explore-paypal-apis-with-postman]
>
> You can use Postman to explore and test PayPal APIs. Learn more in our [Postman guide](/api/rest/postman).

## Show funding source [#show-funding-source]

Your Checkout experience might have a confirmation page or a notification to the user that they're paying with PayPal. Ensure the funding source the user chose, such as Venmo, shows as expected or it might lead to confusion and reduced Checkout conversion.

Use an `onClick` handler to get the funding source and display it on a confirmation page.

```javascript lineNumbers
let fundingSource;

paypal.Buttons({
  onClick: (data) => {
    // fundingSource = "venmo"
    fundingSource = data.fundingSource;

    // Use this value to determine the funding source used to pay
    // Update your confirmation pages and notifications from "PayPal" to "Venmo"
  },
});
```

The following table shows supported `fundingSource` values:

| Funding source            | Description                                                                                                                        |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `paypal.FUNDING.PAYPAL`   | PayPal                                                                                                                             |
| `paypal.FUNDING.CARD`     | Credit or debit cards                                                                                                              |
| `paypal.FUNDING.PAYLATER` | Pay Later (US, UK), Pay in 4 (AU), 4X PayPal (France), Paga en 3 plazos (Spain), Paga in 3 rate (Italy), Später Bezahlen (Germany) |
| `paypal.FUNDING.CREDIT`   | PayPal Credit                                                                                                                      |
| `paypal.FUNDING.VENMO`    | Venmo                                                                                                                              |

## Next steps and customizations [#next-steps-and-customizations]

> **Info:** Test integration
>
> Test in the sandbox environment before going live.

> **Info:** Go live
>
> Move from PayPal's production environment to go live.

> **Info:** JavaScript SDK Reference
>
> Customize your integration with script config parameters.
