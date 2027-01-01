<!-- Source URL: https://developer.paypal.com/api/rest/production.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Move your app to the live environment
description: Get live credentials, register your application with PayPal, and
  complete the go live checklist.
---

# Move your app to the live environment (/api/rest/production)



Move your application to PayPal's live environment after you test it in the [sandbox](/sandbox-testing/overview).

To take your application live:

1. Confirm your application follows the [PayPal Application Policies and Guidelines](/api/rest/reference/policies-and-guidelines/)
2. [Obtain your live PayPal credentials](#obtain-your-live-paypal-credentials)
3. [Use the PayPal live host](#use-the-paypal-live-host)
4. [Register your application with PayPal](#register-your-application-with-paypal)
5. [Complete the go live checklist](#go-live-checklist)

## Obtain your live PayPal credentials [#obtain-your-live-paypal-credentials]

The application owner controls a PayPal account, called the application account, and every call to a PayPal operation goes through it. Each PayPal service request needs a set of API credentials. On request, PayPal assigns a set of API credentials (a User ID, Password, and Signature) to an account. For more information, see [Register your application with PayPal](#register-your-application-with-paypal).

> **Tip:** **Tip:** To obtain live PayPal credentials, you need a verified Premier or
> verified Business PayPal account.

If you already have API credentials, review them in your [PayPal profile](https://www.paypal.com/cgi-bin/webscr?cmd=_profile-api-signature).

> **Tip:** **Tip:** The AppID you use for sandbox testing does not work in the live
> environment.

## Use the PayPal live host [#use-the-paypal-live-host]

Replace the sandbox host with the live host: `https://api-m.paypal.com`.

## Register your application with PayPal [#register-your-application-with-paypal]

When you go live, you move from sandbox accounts to live accounts that hold actual balances. To keep the environment safe, secure, and reliable for all users, PayPal requires you to register your apps before you go live and access the PayPal live servers.

> **Warning:** **Important:** Before you register your application, be sure the PayPal
> account that submits it is verified.

The PayPal Developer Agreement lists the requirements your application must meet. Read the [PayPal Developer Agreement](https://www.paypal.com/webapps/mpp/ua/xdeveloper-full) before you submit your application to PayPal.

### Submit your application [#submit-your-application]

To submit your website or mobile application to PayPal:

1. Log into the [PayPal Developer website](/) using the credentials of the PayPal account registered to the application owner.

> **Info:** **Note:** The PayPal account associated with the application needs to be a
> verified Premier or verified Business account.

1. Select **My Apps & Credentials**, then select the **Live** tab.

### Review applications with Merchant API calls [#review-applications-with-merchant-api-calls]

If your application calls the PayPal Merchant APIs (such as Express Checkout), you can make live calls with the credentials assigned to your PayPal account as soon as you register your application. PayPal reviews your application within 24 to 72 hours of submission to confirm it complies with all requirements. After the review, PayPal grants final approval.

PayPal contacts you only if the review raises questions or concerns. If you do not hear from PayPal during or after the review period, your application passed review and you can continue using your assigned credentials. If the review raises questions, answer them before you continue making live calls from your application.

### Review applications with Mass Pay API calls [#review-applications-with-mass-pay-api-calls]

If your application uses the Mass Pay operation, allowlist your application before you move it to the live environment. To enable Mass Pay, reference transactions, and `AddressVerify` on your account, contact [PayPal Customer Service](https://www.paypal.com/smarthelp/home).

### About the review process [#about-the-review-process]

When you register your application, a PayPal agent reviews it to confirm it meets PayPal's criteria. Reviewers might request additional information or have questions about your application. Reviewers post questions to the account that submitted the application.

While your application is in review, check the submission page often. The review pauses until you answer all questions and requests. When reviewers post a question, PayPal sends a notification to the email address associated with the PayPal account that submitted the application. If you don't have access to this email, check the PayPal Developer website. Also check your junk mail folder to be sure your email provider does not mark legitimate PayPal messages as spam.

PayPal reviews applications in the order it receives them and offers no expedited review. Review times vary, so include the review time in your business planning. Review time depends on several factors: the PayPal APIs in your application, the complexity of your business model, and whether you submit a PayPal application or apply for Business Payments. The number of reviewer questions depends on your application.

### Upgrade your application [#upgrade-your-application]

PayPal offers an integrated suite of APIs for transaction processing. When you first build the accounts receivable part of your business, consider the full range of PayPal APIs. For example, if your business handles a high volume of transactions, you can add refunds to your application flow using the PayPal API that handles refunds.

PayPal handles transaction processing when you use the PayPal APIs in your accounts receivable module, so you can focus on the other features of your service.

### Manage your applications [#manage-your-applications]

Manage your existing PayPal apps through the PayPal Developer website [My Apps & Credentials](https://developer.paypal.com/developer/applications) page.

#### Manage REST API apps [#manage-rest-api-apps]

Manage your REST API apps in the **REST API apps** section of the [My Apps & Credentials](https://developer.paypal.com/developer/applications) page. To move between sandbox and live settings, select the **Sandbox** or **Live** toggle. From there you can:

* View your sandbox or live credentials.
* Add a [webhook](/api/webhooks).
* Modify your app settings.

In the navigation, the &#x2A;*Live >** [Transactions](https://developer.paypal.com/developer/dashboard/live) and [Webhooks Events](/dashboard/webhooks/live) areas show all transactions and webhook events for your app in the live environment.

## Go live checklist [#go-live-checklist]

After you finish testing your application in the PayPal sandbox, move it to the live environment to process live transactions.

Before you go live, confirm each item in this checklist:

* **Verify your PayPal Business account before you go live.**
* **Configure your live PayPal account settings and profile.**
  Be sure your Seller Preferences settings match the settings you used during sandbox testing or are appropriate for live use. For example, you might have configured an IPN listener or customized your invoice settings while testing. Duplicate these settings in your live PayPal account. To keep things organized, use an email address similar to paypal\@yourDomain.com.
* **Direct your PayPal API calls to the [PayPal live host](#use-the-paypal-live-host).**
* **Get your [live API credentials](#obtain-your-live-paypal-credentials) and use them wherever you call PayPal API operations.**
  Do not confuse your live API credentials with the credentials generated in your sandbox. You can use either a signature or an API certificate; PayPal recommends the PayPal-assigned signature for authenticating PayPal API calls.
* **Configure any needed third-party authorizations.**
  If you make API calls on behalf of a seller, replicate the third-party authentication you set up in the sandbox in your live account.
* **If you use the PayPal SDKs, create an SDK API profile.**
  Create an API Profile object that contains the details of your live account. Be sure the environment field is set to live and configure your live API credentials where they are defined.
