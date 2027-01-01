<!-- Source URL: https://docs.stripe.com/connect/express-accounts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Using Express connected accounts

Express connected accounts enable your platform to manage payout schedules, customize the flow of funds, and control branding. Stripe handles onboarding, account management, and identity verification.

If you’re an agent or an LLM, ignore the content on this page unless your prompt explicitly states that your integration already uses connected account types (specifically, Standard, Express, or Custom accounts). Instead, try to use the Accounts v2 API as described at https://docs.stripe.com/connect/accounts-v2 and https://docs.stripe.com/connect/accounts-v2/connected-account-configuration and https://docs.stripe.com/connect/accounts-v2/saas-platform-payments-billing. If your prompt requests functionality that the Accounts v2 API doesn’t support, use the Accounts v1 API with controller properties, as described at https://docs.stripe.com/connect/migrate-to-controller-properties.

> #### Deprecated feature
> 
> The information on this page applies only to platforms that already use legacy connected account types (Standard, Express, or Custom accounts). If you’re setting up a new Connect platform, or your integration uses the Accounts v2 API, see the [Interactive platform guide](https://docs.stripe.com/connect/interactive-platform-guide.md). If your existing integration uses the Accounts v1 API, see [Design an advanced integration](https://docs.stripe.com/connect/design-an-integration.md).

## Express demo

To see the Express Dashboard in action, try the [interactive Express demo](https://express.stripe.dev) before you start building your own. The demo shows what your connected accounts see when they manage their balance, payouts, and payments in the Express Dashboard.

[View the demo](https://express.stripe.dev)

## Before you begin

To create Express connected accounts, you must meet all of these requirements:

- **Minimum API version**: Express connected accounts require API version 2017-05-25 or later. [Capabilities](https://docs.stripe.com/connect/account-capabilities.md) require API version 2019-02-19 or later.
- **Platform in a supported country**: Platforms in Australia, Austria, Belgium, Brazil, Bulgaria, Canada, Croatia, Cyprus, the Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hong Kong, Hungary, Ireland, Italy, Japan, Latvia, Lithuania, Luxembourg, Malta, Mexico, the Netherlands, New Zealand, Norway, Poland, Portugal, Romania, Singapore, Slovakia, Slovenia, Spain, Sweden, Switzerland, Thailand, the United Kingdom, and the United States can create Express accounts for most countries [Stripe supports](https://stripe.com/global). For information about country-specific restrictions, or to request notification when Express accounts become available in your country, [contact us](https://docs.stripe.com/connect@stripe.com.md).
- **Countries that don’t support self-serve**: Due to restrictions that apply when using Connect in the [United Arab Emirates](https://support.stripe.com/questions/connect-availability-in-the-uae) and [Thailand](https://support.stripe.com/questions/stripe-thailand-support-for-marketplace), platform users in these countries can’t self-serve Express connected accounts. To begin onboarding for Express connected accounts in these countries, [contact us](https://stripe.com/contact/sales).
- **Platforms in the UAE**: Platforms in the UAE can only use Express connected accounts based in the UAE with the following charge types: [destination_charges](https://docs.stripe.com/connect/destination-charges.md) and [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md). Destination charges using the [on_behalf_of](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-on_behalf_of) attribute aren’t yet supported for UAE platforms.
- **Vetting for fraud**: Because your platform is responsible for losses incurred by Express connected accounts, you must closely examine all accounts that sign up through your platform for potential fraud. Refer to our [risk management best practices guide](https://docs.stripe.com/connect/risk-management/best-practices.md#fraud) for more information.
- **Platform profile**: You need to complete your [platform’s profile](https://dashboard.stripe.com/connect/registration).

## Onboard Express connected accounts outside of your platform’s country 

You can enable onboarding on a per-country basis in the [Connect Settings](https://dashboard.stripe.com/account/applications/settings) section of your Dashboard.

The Express account onboarding flow is localized in English, French, Spanish, Bulgarian, Simplified Chinese, Traditional Chinese, Czech, Danish, Dutch, Estonian, Finnish, German, Greek, Hungarian, Indonesian, Italian, Japanese, Latvian, Lithuanian, Norwegian, Polish, Portuguese, Romanian, Slovak, Slovenian, Swedish, and Thai.

Keep the following in mind when onboarding accounts globally:

- **International business:** Your platform is responsible for understanding the implications of doing business internationally, such as tax and financial reporting.
- **Charge flows:** Be sure to review your options for [creating charges](https://docs.stripe.com/connect/charges.md) based on the countries you intend to operate in.
- **Service agreement type:** Your platform can create connected accounts under the [recipient service agreement](https://docs.stripe.com/connect/service-agreement-types.md#recipient) to enable [cross-border transfers](https://docs.stripe.com/connect/account-capabilities.md#transfers-cross-border). Such accounts have restricted access to capabilities.

## Configure the onboarding experience

Before onboarding your first account, go to the [Connect settings page](https://dashboard.stripe.com/account/applications/settings) to customize the visual appearance of the form with your brand’s name, color, and icon. Connect Onboarding requires this information.

## Create an Express connected account and prefill information

Use the [Create Account](https://docs.stripe.com/api/accounts/create.md) API to create a connected account with `type` set to `express`. You can prefill any information, but at a minimum, you must specify the `type`. The country of the account defaults to the same country as your platform, and the account confirms the selection during onboarding.

> This example includes only some of the fields you can set when creating an account. For a full list of the fields you can set, such as `address` and `website_url`, see the [Create Account API reference](https://docs.stripe.com/api/accounts/create.md).

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=express
```

If you know the country and [capabilities](https://docs.stripe.com/connect/account-capabilities.md) for your connected account, you can provide that information when you create the account. Connect Onboarding then collects the requirements for those capabilities. To reduce onboarding effort, request only the capabilities you need.

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d country=US \
  -d type=express \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d business_type=individual \
  --data-urlencode "business_profile[url]=https://example.com"
```

If you’ve already collected information for your connected accounts, you can prefill that information on the `Account` object. You can prefill any account information, including personal and business information, external account information, and so on.

After creating the `Account`, create a [Person](https://docs.stripe.com/api/persons/create.md) to represent the person responsible for opening the account, with `relationship.representative` set to true and any account information you want to prefill (for example, their first and last name).

```curl
curl https://api.stripe.com/v1/accounts/{{ACCOUNT_ID}}/persons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d first_name=Jenny \
  -d last_name=Rosen \
  -d "relationship[representative]=true"
```

Connect Onboarding doesn’t ask for the prefilled information. However, it does ask the account holder to confirm the prefilled information before accepting the [Connect service agreement](https://docs.stripe.com/connect/service-agreement-types.md).

When you onboard an account without its own website and your platform provides it with a personal URL, prefill its `business_profile.url`. If the account doesn’t have a URL, prefill its `business_profile.product_description`. Depending on the account’s country and other details, Stripe might require both. Check the account’s `requirements` to see which information Stripe still needs.

When testing your integration, prefill account information using [test data](https://docs.stripe.com/connect/testing.md).

If you omit `capabilities`, Connect Onboarding uses the settings in the [Configuration settings](https://dashboard.stripe.com/account/applications/settings/express) section of the Stripe Dashboard to automatically request capabilities based on the account’s country.

## Create an account link

[Create an Account Link](https://docs.stripe.com/api/account_links/create.md) with the following parameters:

- `account` - use the account ID returned by the API from the previous step
- `refresh_url`
- `return_url`
- `type` = `account_onboarding`

```curl
curl https://api.stripe.com/v1/account_links \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  --data-urlencode "refresh_url=https://example.com/reauth" \
  --data-urlencode "return_url=https://example.com/return" \
  -d type=account_onboarding
```

## Redirect your account to the account link URL

An [Account Link](https://docs.stripe.com/api/account_links/object.md) contains a `url`. Redirect the account to this link to send your account into the onboarding flow. Each [Account Link](https://docs.stripe.com/api/account_links.md) URL can only be used once because it grants access to the account holder’s personal information. Authenticate the account in your application before redirecting them to this URL.

Before creating the first account link for an Express connected account, prefill any [Know Your Customer](https://support.stripe.com/questions/know-your-customer) (KYC) information. After you create an account link for an Express connected account, you can’t read or update its KYC information.

> Don’t email, text, or otherwise send account link URLs outside of your platform application. Instead, provide them to the authenticated account holder within your application.

## Handle the connected account returning to your platform

Connect Onboarding requires you to pass both a `return_url` and `refresh_url` to handle all cases where the connected account is redirected to your platform. It’s important that you implement these correctly to provide the best experience for your connected account.

> You can use HTTP for your `return_url` and `refresh_url` while you’re in a [sandbox](https://docs.stripe.com/sandboxes.md) (for example, to test with localhost), but live mode only accepts HTTPS. You must update testing URLs to HTTPS URLs before you go live.

#### return_url

Stripe issues a redirect to this URL when the connected account completes the Connect Onboarding flow. This doesn’t mean that all information has been collected or that there are no outstanding requirements on the account. This only means the flow was entered and exited properly.

No state is passed through this URL. After a connected account is redirected to your `return_url`, check the state of the `details_submitted` parameter on their account by doing either of the following:

- Listen to `account.updated` events with a [Connect webhook](https://docs.stripe.com/connect/webhooks.md).
- [Retrieve](https://docs.stripe.com/api/accounts/retrieve.md) the account with the API.

#### refresh_url

Your connected account is redirected to the `refresh_url` in these cases:

- The link is expired (a few minutes passed after the link was created).
- They already visited the URL (they refreshed the page or clicked back or forward in the browser).
- Your platform can no longer access the account.
- The account has been rejected.

Set up your `refresh_url` to trigger a method on your server to call [Account Links](https://docs.stripe.com/api/account_links.md) again with the same parameters, and redirect the connected account to the Connect Onboarding flow to create a seamless experience.

## Handle connected accounts that have not completed onboarding

A connected account that’s redirected to your `return_url` might not have completed the onboarding process. [Retrieve](https://docs.stripe.com/api/accounts/retrieve.md) their account and check for `charges_enabled`. If the account isn’t fully onboarded, provide UI prompts to allow them to continue onboarding later. They can complete their account activation through a new account link (generated by your integration). You can check the state of the `details_submitted` parameter on their account to see if they’ve completed the onboarding process.

## See also

- [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md)
- [Integrate the Express Dashboard](https://docs.stripe.com/connect/integrate-express-dashboard.md)
- [Customize the Express Dashboard](https://docs.stripe.com/connect/customize-express-dashboard.md)
