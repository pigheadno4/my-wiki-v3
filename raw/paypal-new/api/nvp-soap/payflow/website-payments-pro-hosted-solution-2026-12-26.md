<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/website-payments-pro-hosted-solution.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Website Payments Pro Hosted Solution
---

# Website Payments Pro Hosted Solution (/api/nvp-soap/payflow/website-payments-pro-hosted-solution)



> **Note:** **Important**: PayPal isn't accepting new users for this feature, and we require existing users to upgrade to our Advanced Debit and Credit solution that supports EMV 3D Secure 2.0 for PSD2. Our Advanced Debit and Credit solution enables highly customizable custom-card fields and reduced PCI Compliance requirements. For more information, see [Set up Advanced Credit and Debit Card Payments](/platforms/checkout/advanced/integrate).

Website Payments Pro Hosted Solutions offers merchants a way to securely accept credit and debit card or PayPal payments without capturing or storing card information on their website. Payment information is collected by PayPal using an in-line frame.

## Country-specific names [#country-specific-names]

Website Payments Pro Hosted Solutions is available in several countries using varying names. For details, see [International availability and fees](#international-availability-and-fees).

## How it works [#how-it-works]

Customers shop as usual on the merchant's website and pay using either a credit or debit card or their PayPal account. PayPal collects payment information from customers using an in-line frame (iframe) on the merchant's website or on a fully customizable page hosted by PayPal. PayPal processes the transaction and returns the data to the merchants' website for fulfillment and order tracking.

The specific features of Website Payments Pro Hosted Solutions vary from country to country.

## Why use Website Payments Pro Hosted Solutions [#why-use-website-payments-pro-hosted-solutions]

Implementing Website Payments Pro Hosted Solutions allows merchants to:

* Your PayPal Business account is your merchant account.
* Get reports, statements, billing information, and account support for all their payment needs from PayPal and avoid dealing with multiple companies.
* View and download sales and transaction reports.
* Authorize payments to be captured later.
* Customize the payment page hosted by PayPal so it looks just like their website or integrate the payment page in an iframe. Using an iframe allows the merchant to hide the PayPal button and branding completely.
* Enable multi-user access, allowing employees or other designated individuals access to print shipping labels or view transaction history.
* Choose from multiple integration methods, from simple HTML POST to deeper integration using APIs.
* Protect their business and loss of data. Website Payments Pro Hosted Solutions handles customers' payment card information, helping protect merchants from fraud. PayPal adheres to international PCI (Payment Card Industry) and CISP (Cardholder Information Security Program) standards for data protection, helping merchants achieve PCI compliance.
* Take advantage of automatic fraud screening, including card verification (CVV2), at no extra charge. (Only available in certain countries.)
* Add Virtual Terminal to their account and accept off-line payments.

In addition to Website Payments Pro Hosted Solutions, PayPal recommends that you implement the PayPal Express Checkout button on your website. The button appears much earlier in the payment flow and gives existing PayPal account holders the opportunity to use PayPal, thereby increasing the transaction completion rate.

## How to get started [#how-to-get-started]

Depending on your country, your company may have to meet certain requirements to sign up for Website Payments Pro Hosted Solutions.

1. Check your account status. Log in to [PayPal](https://www.paypal.com/).   Click your profile name in the top right corner of your account and then click **Account Settings**.  In the left menu, click **My settings** to confirm that your Account Type is either Premier or Business, or upgrade your account.
2. If you will integrate using APIs, verify your API settings. Log in to [PayPal](https://www.paypal.com/) and access your profile as described in the preceding step. In the left menu, click **My selling tools**. In the Selling online section, click **Update** next to **API access**, and then click the **Request API credentials** link to request an API signature or certificate. If you have already established your API signature or certificate, click the **View API Signature** or **View API Certificate** link to verify your API access.
3. Apply for Website Payments Pro Hosted Solutions. Click the link for your country:
   * [United Kingdom](https://www.paypal-business.co.uk/process-online-payments-with-paypal/index.htm)
   * [France](https://www.paypal.com/merchantapps/appcenter/acceptpayments/checkout)
   * [Australia](https://www.paypal-business.com.au/our-products/website-payments-pro-hosted-solution)
   * [Hong Kong](https://www.paypalobjects.com/webstatic/en_HK/developer/docs/pdf/hostedsolution_hk.pdf)
   * [Italy](https://www.paypal.com/merchantapps/appcenter/acceptpayments/checkout)
   * [Spain](https://www.paypal.com/es/webapps/mpp/hosted)
   * [Japan](https://www.paypal.jp/jp/contents/service/web-payment-plus/)  PayPal usually reviews and approves applications within five to seven business days.
4. Choose your integration solution.
   * Use HTML to integrate. Create a POST checkout form and customize the checkout pages hosted by PayPal so they look like your website. When customers complete the checkout form, it redirects them to PayPal where they enter their payment information.
   * Use the Button Manager API to integrate. Insert the payment form into a compact iframe. Customize the iframe hosted by PayPal. Add the payment button using either HTML or an API operation.
   * Integrate through shopping carts and ecommerce platforms. Check with the local PayPal team about which partners have integrated with Website Payments Pro Hosted.

## US fees [#us-fees]

Website Payments Pro Hosted Solution is not available in the United States.

## International availability and fees [#international-availability-and-fees]

Website Payments Pro Hosted Solutions is available in the following countries. The product name might vary from country to country. For complete information on all fees, see the country-specific website.

| **Country**                                                                                       | **Country-specific name**            |
| ------------------------------------------------------------------------------------------------- | ------------------------------------ |
| [United Kingdom](https://www.paypal-business.co.uk/process-online-payments-with-paypal/index.htm) | Website Payments Pro Hosted Solution |
| [France](https://www.paypal.com/fr/webapps/mpp/paypal-fees)                                       | PayPal Intégral Evolution            |
| [Australia](https://www.paypal.com/au/webapps/mpp/paypal-fees)                                    | Website Payments Pro Hosted Solution |
| [Hong Kong](https://www.paypal.com/hk/webapps/mpp/paypal-fees)                                    | Website Payments Pro Hosted Solution |
| [Italy](https://www.paypal.com/it/webapps/mpp/paypal-fees)                                        | PayPal Pro                           |
| [Spain](https://www.paypal.com/es/webapps/mpp/paypal-fees)                                        | Pasarela Integral                    |
| [Japan](https://www.paypal.com/jp/webapps/mpp/paypal-fees)                                        | Website Payments Plus                |

[PayPal Merchant Fees](https://www.paypal.com/webapps/mpp/merchant-fees) provides more information about pricing for PayPal merchant solutions.

## Developer and merchant support [#developer-and-merchant-support]

* For answers to PayPal frequently asked questions, go to our [Help Center](https://www.paypal.com/cgi-bin/helpweb?cmd=_help).
* For more help, visit [Merchant Technical Support](https://www.paypal.com/mts).
* To discuss issues and share ideas, visit the [PayPal stackoverflow forum](https://stackoverflow.com/questions/tagged/paypal).

## Join the PayPal Partner Program [#join-the-paypal-partner-program]

Join the PayPal Partner Program in your country and enjoy many valuable benefits, including access to solutions integration information, marketing tools and a listing in our Partner Directory. It's free to join! For details, visit the [Partner Program website](https://www.paypal-marketing.com/emarketing/partner/global/home.page) and select your region and country.

## Related information [#related-information]

### Development and integration [#development-and-integration]

Website Payments Pro Hosted Solution Integration Guide:

* [Australia](https://www.paypalobjects.com/webstatic/en_AU/developer/docs/pdf/hostedsolution_au.pdf)
* [Spain](https://www.paypalobjects.com/webstatic/en_ES/developer/docs/pdf/pasarelaintegral.pdf)
* [Spain (Spanish)](https://www.paypalobjects.com/webstatic/es_ES/developer/docs/pdf/pasarelaintegral_es.pdf)
* [France](https://www.paypalobjects.com/webstatic/en_FR/developer/docs/pdf/integralevolution.pdf)
* [France (French)](https://www.paypalobjects.com/webstatic/fr_FR/developer/docs/pdf/integralevolution_fr.pdf)
* [Hong Kong](https://www.paypalobjects.com/webstatic/en_HK/developer/docs/pdf/hostedsolution_hk.pdf)
* [Italy](https://www.paypal.com/merchantapps/appcenter/acceptpayments/checkout)
* [Italy (Italian)](https://www.paypalobjects.com/webstatic/it_IT/developer/docs/pdf/paypalpro_it.pdf)
* [Japan](https://www.paypalobjects.com/webstatic/en_JP/developer/docs/pdf/paymentsplus.pdf)
* [Japan (Japanese)](https://www.paypalobjects.com/webstatic/ja_JP/developer/docs/pdf/paymentsplus_jp.pdf)
* [United Kingdom](https://www.paypalobjects.com/webstatic/en_GB/developer/docs/pdf/hostedsolution_uk.pdf)

Website Payments Pro Hosted Solution Integration Guide, Payflow Edition

* [United Kingdom](https://www.paypalobjects.com/webstatic/en_GB/developer/docs/pdf/hostedsolution_payflowedition.pdf)

### Code samples [#code-samples]

* [Java code sample](/api/nvp-soap/nvpsoap-sdks/)

### Forums [#forums]

* To discuss issues and share ideas, visit the [PayPal stackoverflow forum](https://stackoverflow.com/questions/tagged/paypal).
