<!-- Source URL: https://developer.paypal.com/reference/guidelines/policiesAndGuidelines.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Development policies and guidelines
description: Find the requirements and restrictions that apply to applications
  that call PayPal API operations.
---

# Development policies and guidelines (/reference/guidelines/policiesAndGuidelines)



Follow these policies, guidelines, and best practices when you create applications that call PayPal API operations:

* To make API calls to the PayPal live servers, be a registered PayPal Developer and have a [PayPal Business account](https://www.paypal.com/webapps/mpp/merchant) in good standing.
* The merchant or seller of record must be the primary recipient for every PayPal transaction between a buyer and the associated seller.
* Read and follow the guidelines in the [PayPal Developer Agreement](https://www.paypal.com/webapps/mpp/ua/xdeveloper-full).
* Follow the *Branding Guidelines* in Chapter 2 of the PayPal [Interface Guide](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/PayPalX_Interface_Guide_Edition1_1.pdf) and use only authorized PayPal buttons on your payment page. Create PayPal buttons for your application through your PayPal account, or use the Button Manager API to create your own encrypted buttons.
* Follow the *Interface Design Principles* in Chapter 3 of the PayPal [Interface Guide](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/PayPalX_Interface_Guide_Edition1_1.pdf).
* Publicly post an [Acceptable Use Policy](https://www.paypal.com/webapps/mpp/ua/acceptableuse-full) (AUP) and legal agreement that aligns with PayPal's guidelines. You can link to PayPal's policies if you do not want to create your own.
* Meet PayPal's [security guidelines](/api/rest/reference/info-security-guidelines) if you use the Pre-approval or Authentication APIs.
* Provide your customers with information about your customer support policy and include a customer support email address. We also recommend that you provide a customer support telephone number and a support website.
* Publish a refund policy and a privacy policy.
* If your application supports 501(c)3 nonprofit organizations, each nonprofit that uses your application needs to be ready to provide proof of its nonprofit status.
* To learn how PayPal manages site traffic and when it applies rate limiting, see [Rate limiting guidelines](/api/rest/reference/rate-limiting/).

In addition to the previous guidelines, follow these restrictions:

* Do not provide an escrow service or any other type of holding service that violates PayPal's [Acceptable Use Policy](https://www.paypal.com/webapps/mpp/ua/acceptableuse-full).
* Do not use PayPal for payment aggregation. Aggregating money from unverifiable funding sources, either into or out of a PayPal account, is forbidden. All payments must flow directly from the buyer's PayPal account to the PayPal account of the entity who sold the associated good or service.
* Do not transfer fees to a buyer and do not add surcharges to the transactions provided through PayPal services.
* Do not store or collect PayPal user login credentials, passwords, PINs, or answers to security questions.
* Do not use PayPal API operation calls to provide personal payments in India, Mexico, Malaysia, Singapore, and Taiwan.
* Do not expand personal payments or provide remittance services for any transactions provided through PayPal services.
* Do not circumvent any PayPal policies or engage in any PayPal fee avoidance.

Before you make calls to the PayPal live servers, [register your application with PayPal](/api/rest/production/).

> **Note:** **Note:** If your application calls any advanced Adaptive API operations, PayPal reviews your application. For details about how to move your application to the live environment, see [Move your app to the live environment](/api/rest/production/).
