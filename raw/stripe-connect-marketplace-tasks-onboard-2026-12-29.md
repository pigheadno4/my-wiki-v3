<!-- Source URL: https://docs.stripe.com/connect/marketplace/tasks/onboard -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Onboard your connected account

Choose between Stripe-hosted or embedded onboarding to collect requirements from your connected accounts.

After you [create and prefill a connected account](https://docs.stripe.com/connect/marketplace/tasks/create.md), you must provide a way for the account to complete onboarding requirements. You can use Stripe-hosted onboarding (redirect to Stripe) or embedded onboarding (stay in your app).

|  | Stripe-hosted onboarding | Embedded onboarding |
| --- | --- | --- |
| **Integration effort** | Low—redirect to Stripe, no UI to build | Medium—render the `account-onboarding` component in your app |
| **Onboarding flow** | Redirect to a Stripe-hosted page | Stays within your platform; supports theming |
| **Mobile app support** | Doesn’t work in embedded web views | Supported through iOS and Android SDKs |
| **Recommendation** | Use when you want minimal integration effort | Use when you want branded, in-app onboarding |

The Connect onboarding flow doesn’t ask your connected account for any information that you [prefilled](https://docs.stripe.com/connect/marketplace/tasks/create.md#prefill-account-information). However, it does ask the connected account to confirm the prefilled information before they accept the [Connect service agreement](https://docs.stripe.com/connect/service-agreement-types.md).

#### Stripe-hosted onboarding

Create an [Account Link](https://docs.stripe.com/api/v2/core/account-links.md) and redirect the account user to it so they can complete the onboarding process. An Account Link is a single-use URL that a connected account uses to access the Connect onboarding flow.

> Stripe-hosted onboarding is only supported in web browsers. You can’t use it in embedded web views inside mobile or desktop applications.

## Determine whether to collect all information up front

As the platform, you must decide if you want to collect the required information from your connected accounts *up front* (A type of onboarding where you collect all required verification information from your connected accounts at signup) or *incrementally* (Incremental onboarding is a type of onboarding where you gradually collect required verification information from your users. You collect a minimum amount of information at sign-up, and you collect more information as the connected account earns more revenue). Up-front onboarding collects the `eventually_due` requirements for the account, while incremental onboarding only collects the `currently_due` requirements. You can control this behavior using the [collection_options.fields](https://docs.stripe.com/api/account_links/create.md#create_account_link-collection_options-fields) parameter.

| Onboarding type | Advantages |
| --- | --- |
| **Up-front** | - Normally requires only one request for all information - Avoids the possibility of payout and processing issues due to missed deadlines - Exposes potential risk early when accounts refuse to provide information |
| **Incremental** | - Accounts can onboard quickly because they don’t have to provide as much information |

To determine whether to use up-front or incremental onboarding, review the [requirements](https://docs.stripe.com/connect/required-verification-information.md) for your connected accounts’ locations and capabilities. While Stripe tries to minimize any impact to connected accounts, requirements might change over time.

For connected accounts where you’re responsible for requirement collection, you can customize the behavior of [future requirements](https://docs.stripe.com/connect/handle-verification-updates.md) using the `collection_options` parameter. To collect the account’s future requirements, set [collection_options.future_requirements](https://docs.stripe.com/api/v2/core/account-links/create.md#create_account_links-collection_options-future_requirements) to `include`.

### Collect additional public details

Stripe collects the required public details for each connected account. You can choose additional fields to collect during onboarding according to your business needs. Any fields you choose that Stripe doesn’t require appear as optional, and connected accounts can choose whether to provide them.

1. In the [Public details](https://dashboard.stripe.com/settings/connect/onboarding-options/public-details) settings in the Dashboard, enable the **Collect public details** toggle.
2. Select the fields to show to connected accounts during onboarding.
3. Click **Save**.

#### Available fields

You can collect the following public details:

| Field | Description |
| --- | --- |
| [Statement descriptor](https://docs.stripe.com/connect/statement-descriptors.md) | The text that appears on a customer’s credit card or bank statement for payments made to the connected account. |
| Customer support phone number | A phone number customers can call for support related to the connected account. |
| Customer support address | A mailing address customers can use to contact the connected account. |
| Customer support email | An email address customers can use to contact the connected account. |

> #### Requirements vary
> 
> Stripe’s requirements vary by connected account based on their business type, country, and requested capabilities. Enable fields to make sure they always appear during onboarding, whether or not they’re required.

## Create an Account Link

Create an [Account Link](https://docs.stripe.com/api/v2/core/account-links/create.md) using the connected account ID and include a [use_case.account_onboarding.refresh_url](https://docs.stripe.com/connect/marketplace/tasks/onboard.md#refresh-url) and a [use_case.account_onboarding.return_url](https://docs.stripe.com/connect/marketplace/tasks/onboard.md#return-url).

Stripe redirects the connected account to the refresh URL if the Account Link URL has already been visited, has expired, or is otherwise invalid. Stripe redirects them to the return URL when they have completed or exited the onboarding flow.

Additionally, based on whether you want to collect all information up front or collect it incrementally, pass either `eventually_due` or `currently_due` in `use_case.account_onboarding.collection_options.fields`. This example passes `eventually_due` to use up-front onboarding for both `currently_due` and `eventually_due` requirements. For incremental onboarding, pass `currently_due` to collect only `currently_due` requirements up front.

```curl
curl -X POST https://api.stripe.com/v2/core/account_links \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "use_case": {
        "type": "account_onboarding",
        "account_onboarding": {
            "collection_options": {
                "fields": "eventually_due"
            },
            "refresh_url": "https://example.com/reauth",
            "return_url": "https://example.com/return"
        }
    }
  }'
```

| Parameter | Value | Description |
| --- | --- | --- |
| [account](https://docs.stripe.com/api/v2/core/account-links/create.md#v2_create_account_links-account) | The ID of the connected account | Set this to the ID of the connected account you’re creating an Account Link for. |
| [use_case.type](https://docs.stripe.com/api/v2/core/account-links/create.md#v2_create_account_links-use_case-type) | `account_onboarding` | Provides a form to collect any required information. |
| [use_case.account_onboarding.return_url](https://docs.stripe.com/api/v2/core/account-links/create.md#v2_create_account_links-use_case-account_onboarding-return_url) | A valid URL | The URL to redirect the user to after they leave or complete the onboarding flow. |
| [use_case.account_onboarding.refresh_url](https://docs.stripe.com/api/v2/core/account-links/create.md#v2_create_account_links-use_case-account_onboarding-refresh_url) | A valid URL | The URL to redirect the user to if the Account Link expired, was previously visited, or is otherwise invalid. Use this URL to generate a new Account Link with the same parameters you used to create the original Account Link. |

### Send your connected account to the onboarding flow 

Provide the Account Link URL to send your connected account to the onboarding flow. Each Account Link URL can only be used once, because it grants access to the account holder’s personal information.

> Don’t email, text, or otherwise send account link URLs outside of your platform application. Instead, provide them to the authenticated account holder within your application.

## Identify and address requirement updates [Server-side]

Set up your integration to [listen for changes](https://docs.stripe.com/connect/handling-api-verification.md?accounts-namespace=v2#monitor-and-handle-requirement-updates) to account requirements.

You can test handling new requirements (and how they might disable charges and payouts) with the [test trigger cards](https://docs.stripe.com/connect/testing.md#trigger-cards).

Send a connected account back through onboarding when it has any `currently_due` or `eventually_due` requirements. You don’t need to identify the specific requirements, because the onboarding interface knows what information it needs to collect. For example, if a typo is preventing verification of the account owner’s identity, onboarding prompts them to upload an identity document.

Stripe notifies you about any [upcoming requirements updates](https://support.stripe.com/user/questions/onboarding-requirements-updates) that affect your connected accounts. You can proactively collect this information by reviewing your accounts’ [future_requirements](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-future_requirements) property, which you request with `include=future_requirements` when you retrieve the `Account`.

For connected accounts where Stripe is responsible for collecting requirements, stop receiving updates for identity information after creating an [Account Link](https://docs.stripe.com/api/v2/core/account-links.md) or [Account Session](https://docs.stripe.com/api/account_sessions.md).

Accounts store identity information in the `identity` hash.

> #### Migrate a marketplace from Accounts v1 to Accounts v2
> 
> For new accounts, create an event destination to [listen for v2.core.account[requirements].updated events](https://docs.stripe.com/connect/marketplace/tasks/onboard.md#handle-account-updates). Your existing connected accounts fire both v1 and v2 events, so your integration can manage them by listening for `v1.account.updated` v2 events instead of `account.updated` v1 events.

### Handle verification errors 

Listen to the [v2.core.account[requirements].updated](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=preview) event. If the account contains any requirements with a [minimum_deadline.status](https://docs.stripe.com/api/v2/core/accounts/retrieve.md#v2_retrieve_accounts-response-requirements-entries-minimum_deadline-status) of `currently_due` when the deadline arrives, the corresponding functionality is disabled and those statuses become `past_due`.

Let your accounts remediate their verification requirements by directing them to the Stripe-hosted onboarding form.

(See full diagram at https://docs.stripe.com/connect/marketplace/tasks/onboard)

```text
[If any requirements have a minimum_deadline.status of past_due] -- Yes --> [Account possibly disabled; direct it to onboarding]
[If any requirements have a minimum_deadline.status of currently_due] -- Yes --> [Direct account to onboarding in time to finish before deadline]
[If any requirements have a minimum_deadline.status of past_due] -- No --> [If any requirements have a minimum_deadline.status of currently_due]
[If any requirements have a minimum_deadline.status of currently_due] -- No --> [No action required]
[account[requirements].updated event] --> [If any requirements have a minimum_deadline.status of past_due]
[Direct account to onboarding in time to finish before deadline] --> [Redirect to the Stripe-hosted onboarding form]
[Account possibly disabled; direct it to onboarding] --> [Redirect to the Stripe-hosted onboarding form]
```

## Handle the user returning to your platform

Connect onboarding requires you to pass both a `return_url` and `refresh_url` to handle all cases where the user is redirected to your platform. You need to implement these correctly so that the redirects work correctly.

> You can use HTTP for your `return_url` and `refresh_url` in [sandboxes](https://docs.stripe.com/sandboxes.md) (for example, to test with localhost), but live mode only accepts HTTPS. You must update any testing URLs to HTTPS URLs before you go live.

### Return URL 

Stripe redirects the connected account back to the [return_url](https://docs.stripe.com/api/v2/core/account-links/create.md#v2_create_account_links-use_case-account_onboarding-return_url) when they complete the onboarding flow or click **Save for later** at any point in the flow. It doesn’t mean that all information has been collected, or that there are no outstanding requirements on the account. It only means the flow was entered and exited properly.

This URL passes no state. After redirecting a connected account to the `return_url`, determine whether the account completed onboarding by either:

- [Retrieving the account](https://docs.stripe.com/api/v2/core/accounts/retrieve.md) and checking the [requirements](https://docs.stripe.com/api/v2/core/accounts/retrieve.md#v2_retrieve_accounts-response-requirements) hash for outstanding requirements.
- Caching the account’s status in your application and keeping it updated by listening to the `v2.core.account[requirements].updated` event.

If onboarding is incomplete, provide prompts in your application to allow the account to continue onboarding later.

### Refresh URL 

Stripe redirects the account user to the [refresh_url](https://docs.stripe.com/api/v2/core/account-links/create.md#v2_create_account_links-use_case-account_onboarding-refresh_url) in the following cases:

- The link expired (a few minutes elapsed after the link was created).
- The user already visited the URL (the user refreshed the page or clicked back or forward in the browser).
- Your platform is no longer able to access the account.
- The link was shared in a third-party application such as a messaging client that attempts to access the URL to preview it. Many clients automatically visit links, which causes an Account Link to expire.
- The account has been rejected.

Configure the `refresh_url` to call a method on your server to create a new Account Link with the same parameters, then redirect the connected account to the new Account Link URL.

## Handle users who haven't completed onboarding

An account user who gets redirected to your `return_url` might not have completed the onboarding process. Use the `/v2/core/accounts` endpoint to retrieve the `Account`and check whether [configuration.recipient.capabilities.stripe_balance.stripe_transfers.status](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-recipient-capabilities-stripe_balance-stripe_transfers-status) is `active`. If the status isn’t `active` and [configuration.recipient.capabilities.stripe_balance.stripe_transfers.status_details.code](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-recipient-capabilities-stripe_balance-stripe_transfers-status_details-code) is `requirements_past_due`, provide UI prompts to allow the account user to continue onboarding through a new Account Link. Handle other codes as needed.

## Handle connected account updates [Server-side]

Stripe-hosted onboarding also supports connected account-initiated updates to the information they’ve already provided. Listen to the `v2.core.account[requirements].updated` event sent to your webhook endpoint to be notified when the account completes requirements.

When you create an Account Link, set the `type` to `account_onboarding`. Account Links of this type provide a form for inputting any outstanding requirements. Use it when you’re onboarding a new connected account, or when an existing account has new requirements (such as when you request a new capability that needs additional information).

#### Embedded onboarding

Accounts v2 supports [networked onboarding](https://docs.stripe.com/connect/networked-onboarding.md). Owners of multiple Stripe accounts can automatically share business information between them.

Embedded onboarding uses the [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts.md) to read the requirements and generate an onboarding form with data validation, localized for all Stripe-supported countries. In addition, embedded onboarding handles all:

- Business types
- Configurations of company representatives
- Verification document uploading
- Identity verification and statuses
- International bank accounts
- Error states

This demo lets you explore the embedded onboarding component’s interface:

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

## Create an account and configure information collection [Server-side]

Use the connected account that you [created for your marketplace](https://docs.stripe.com/connect/marketplace/tasks/create.md) with the `recipient` configuration. If you haven’t created it yet, complete that step before integrating the onboarding component.

### Collect a custom set of requirements

You can configure the embedded component to collect a specific set of requirements by using the `exclude` and `only` collection options. That allows you to build a custom flow for collecting certain requirements and use the embedded component for all other requirements. For example:

- Use `exclude` to prevent connected accounts from accessing the specified requirements through the component.
- Use `only` to restrict connected accounts to accessing only the specified requirements through the component.

For details about using these collection options, see the documentation for the [account onboarding component](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md#requirement-restrictions) or [account management component](https://docs.stripe.com/connect/supported-embedded-components/account-management.md#requirement-restrictions).

## Determine whether to collect all information up front

As the platform, you must decide if you want to collect the required information from your connected accounts *up front* (A type of onboarding where you collect all required verification information from your connected accounts at signup) or *incrementally* (Incremental onboarding is a type of onboarding where you gradually collect required verification information from your users. You collect a minimum amount of information at sign-up, and you collect more information as the connected account earns more revenue). Up-front onboarding collects the `eventually_due` requirements for the account, while incremental onboarding only collects the `currently_due` requirements. You can control this behavior using the [collection_options.fields](https://docs.stripe.com/api/account_links/create.md#create_account_link-collection_options-fields) parameter.

| Onboarding type | Advantages |
| --- | --- |
| **Up-front** | - Normally requires only one request for all information - Avoids the possibility of payout and processing issues due to missed deadlines - Exposes potential risk early when accounts refuse to provide information |
| **Incremental** | - Accounts can onboard quickly because they don’t have to provide as much information |

To determine whether to use up-front or incremental onboarding, review the [requirements](https://docs.stripe.com/connect/required-verification-information.md) for your connected accounts’ locations and capabilities. While Stripe tries to minimize any impact to connected accounts, requirements might change over time.

For connected accounts where you’re responsible for requirement collection, you can customize the behavior of [future requirements](https://docs.stripe.com/connect/handle-verification-updates.md) using the `collection_options` parameter. To collect the account’s future requirements, set [collection_options.future_requirements](https://docs.stripe.com/api/v2/core/account-links/create.md#create_account_links-collection_options-future_requirements) to `include`.

### Collect additional public details

Stripe collects the required public details for each connected account. You can choose additional fields to collect during onboarding according to your business needs. Any fields you choose that Stripe doesn’t require appear as optional, and connected accounts can choose whether to provide them.

1. In the [Public details](https://dashboard.stripe.com/settings/connect/onboarding-options/public-details) settings in the Dashboard, enable the **Collect public details** toggle.
2. Select the fields to show to connected accounts during onboarding.
3. Click **Save**.

#### Available fields

You can collect the following public details:

| Field | Description |
| --- | --- |
| [Statement descriptor](https://docs.stripe.com/connect/statement-descriptors.md) | The text that appears on a customer’s credit card or bank statement for payments made to the connected account. |
| Customer support phone number | A phone number customers can call for support related to the connected account. |
| Customer support address | A mailing address customers can use to contact the connected account. |
| Customer support email | An email address customers can use to contact the connected account. |

> #### Requirements vary
> 
> Stripe’s requirements vary by connected account based on their business type, country, and requested capabilities. Enable fields to make sure they always appear during onboarding, whether or not they’re required.

## Customize the policies shown to your users

Connected accounts see Stripe’s service agreement and [Privacy Policy](https://stripe.com/privacy) during embedded onboarding. Connected account users who haven’t [accepted Stripe’s services agreement](https://docs.stripe.com/connect/service-agreement-types.md#accepting-the-correct-agreement) must accept it on the final onboarding screen. Embedded onboarding also has a footer with links to Stripe’s service agreement and [Privacy Policy](https://stripe.com/privacy).

For connected accounts where the platform is responsible for requirement collection, you have additional options to customize the onboarding flow, as outlined below.

### Handle service agreement acceptance on your own

If you’re a platform onboarding connected accounts where you’re responsible for requirement collection, you can [collect Terms of Service acceptance](https://docs.stripe.com/connect/updating-service-agreements.md#tos-acceptance) using your own process instead of using the embedded account onboarding component. If using your own process, the final onboarding screen only asks your connected accounts to confirm the information they entered, and you must secure their acceptance of Stripe’s service agreement.

Embedded onboarding still has links to the terms of service (for example, in the footer) that you can replace by [linking to your own agreements and privacy policy](https://docs.stripe.com/connect/marketplace/tasks/onboard.md#link-to-your-own-agreements-and-privacy-policy).

### Link to your agreements and privacy policy 

Connected accounts see the Stripe service agreement and [Privacy Policy](https://stripe.com/privacy) throughout embedded onboarding. For the connected accounts where you’re responsible for requirement collection, you can replace the links with your own agreements and policy. Follow the instructions to [incorporate the Stripe services agreement](https://docs.stripe.com/connect/updating-service-agreements.md#adding-stripes-service-agreement-to-your-terms-of-service) and [link to the Stripe Privacy Policy](https://docs.stripe.com/connect/updating-service-agreements.md#disclosing-how-stripe-processes-user-data).

## Integrate the account onboarding component [Server-side] [Client-side]

Create an [Account Session](https://docs.stripe.com/api/account_sessions.md) by specifying the ID of the connected account and `account_onboarding` as the component to enable.

### Create an Account Session

#### Account Sessions v1

When [creating an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable account onboarding by specifying `account_onboarding` in the `components` parameter.

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[account_onboarding][enabled]=true"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When [creating an Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable account onboarding by specifying `account_onboarding` in the `components` parameter.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "account_onboarding": {
            "enabled": true
        }
    }
  }'
```

### Render the Account onboarding component

After creating the Account Session and [initializing ConnectJS](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), you can render the Account onboarding component in the front end:

#### JavaScript

```js
// Include this element in your HTML
const accountOnboarding = stripeConnectInstance.create('account-onboarding');
accountOnboarding.setOnExit(() => {
  console.log('User exited the onboarding flow');
});
container.appendChild(accountOnboarding);

// Optional: make sure to follow our policy instructions above
// accountOnboarding.setFullTermsOfServiceUrl('{{URL}}')
// accountOnboarding.setRecipientTermsOfServiceUrl('{{URL}}')
// accountOnboarding.setPrivacyPolicyUrl('{{URL}}')
// accountOnboarding.setCollectionOptions({
//   fields: 'eventually_due',
//   futureRequirements: 'include',
//   requirements: {
//     exclude: ['business_profile.product_description']
//   }
// })
// accountOnboarding.setOnStepChange((stepChange) => {
//   console.log(`User entered: ${stepChange.step}`);
// });
```

See [Account onboarding](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md) for onboarding features such as:

- Attaching handlers such as `setOnStepChange` for analytics.
- Embedding onboarding in your mobile app with our iOS and Android SDKs.
- Customizing terms and privacy URLs.
- Specifying collection options.

## Track connected account onboarding status

For information about tracking the status of connected accounts during the onboarding process, see [Track connected account onboarding status](https://docs.stripe.com/connect/track-account-onboarding.md).

## Identify and address requirement updates [Server-side]

Set up your integration to [listen for changes](https://docs.stripe.com/connect/handling-api-verification.md?accounts-namespace=v2#monitor-and-handle-requirement-updates) to account requirements.

You can test handling new requirements (and how they might disable charges and payouts) with the [test trigger cards](https://docs.stripe.com/connect/testing.md#trigger-cards).

Send a connected account back through onboarding when it has any `currently_due` or `eventually_due` requirements. You don’t need to identify the specific requirements, because the onboarding interface knows what information it needs to collect. For example, if a typo is preventing verification of the account owner’s identity, onboarding prompts them to upload an identity document.

Stripe notifies you about any [upcoming requirements updates](https://support.stripe.com/user/questions/onboarding-requirements-updates) that affect your connected accounts. You can proactively collect this information by reviewing your accounts’ [future_requirements](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-future_requirements) property, which you request with `include=future_requirements` when you retrieve the `Account`.

For connected accounts where Stripe is responsible for collecting requirements, stop receiving updates for identity information after creating an [Account Link](https://docs.stripe.com/api/v2/core/account-links.md) or [Account Session](https://docs.stripe.com/api/account_sessions.md).

Accounts store identity information in the `identity` hash.

### Handle verification errors 

Listen to the [v2.core.account[requirements].updated](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=preview) event. If the account contains any requirements with a [minimum_deadline.status](https://docs.stripe.com/api/v2/core/accounts/retrieve.md#v2_retrieve_accounts-response-requirements-entries-minimum_deadline-status) of `currently_due` when the deadline arrives, the corresponding functionality is disabled and those statuses become `past_due`.

Let your accounts remediate their verification requirements by directing them to the [Account onboarding component](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md).

(See full diagram at https://docs.stripe.com/connect/marketplace/tasks/onboard)

```text
[If any requirements have a minimum_deadline.status of past_due] -- Yes --> [Account possibly disabled; direct it to onboarding]
[If any requirements have a minimum_deadline.status of currently_due] -- Yes --> [Direct account to onboarding in time to finish before deadline]
[If any requirements have a minimum_deadline.status of past_due] -- No --> [If any requirements have a minimum_deadline.status of currently_due]
[If any requirements have a minimum_deadline.status of currently_due] -- No --> [No action required]
[v2.core.account[requirements].updated event] --> [If any requirements have a minimum_deadline.status of past_due]
[Direct account to onboarding in time to finish before deadline] --> [Render the Account onboarding component]
[Account possibly disabled; direct it to onboarding] --> [Render the Account onboarding component]
```

### Disable Stripe user authentication 

When using embedded onboarding, [Stripe user authentication](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#user-authentication-in-connect-embedded-components) is enabled by default. You can use [disable_stripe_user_authentication](https://docs.stripe.com/api/account_sessions/create.md#create_account_session-components-account_onboarding-features-disable_stripe_user_authentication) to remove this behavior.

We recommend implementing two-factor authentication or equivalent security measures as a [best practice](https://docs.stripe.com/connect/risk-management/best-practices.md#prevent-account-take-overs). For account configurations that support this feature, such as Custom, you assume liability for connected accounts if they can’t pay back [negative balances](https://docs.stripe.com/connect/risk-management/best-practices.md#decide-your-approach-to-negative-balance-liability).

## Next steps

When your connected account is active, [enable the payment methods](https://docs.stripe.com/connect/marketplace/tasks/enable-payment-methods.md) that you want to support.
