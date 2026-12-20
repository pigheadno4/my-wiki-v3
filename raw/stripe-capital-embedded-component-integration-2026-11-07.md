<!-- Source URL: https://docs.stripe.com/capital/embedded-component-integration -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up an embedded components integration

Launch a Capital program in the Dashboard and customize your integration with embedded components.

Use this guide to launch a Capital program from the Stripe Dashboard and by adding prebuilt components into your platform UI. At any point after launch, you can continue to implement any of Capital’s [embedded components](https://docs.stripe.com/capital/embedded-component-integration.md#select-components).
![Capital financing embedded component](https://b.stripecdn.com/docs-statics-srv/assets/embedded-component-ui-example.bde9ace29803254898f43a96da6ae9d2.png)

The Capital financing component (seen by eligible connected accounts) in an example platform’s website.

Use these prebuilt components to:

- Customize the style to provide a white-labeled integration that fits your platform website UI
- Promote, inform, and display financing offer details or general eligibility criteria
- Enable your connected accounts to discover, apply, and manage financing

## Before you begin

- Embedded components are available to display to connected accounts in the United States (US), United Kingdom (GB), France (FR), Germany (DE), Australia (AU), and Canada (CA).

- Before you activate Capital, you must [submit your integration to Stripe for review](https://docs.stripe.com/capital/embedded-component-integration.md#submit-for-review) and [enable automatic offers](https://docs.stripe.com/capital/embedded-component-integration.md#enable-automatic-offers).

- Review the [Capital demo](https://dashboard.stripe.com/capital/demo). This demo demonstrates how to launch a basic Capital program and enable sending financing offers to your connected accounts.

  You can embed links to your platform UI in the no-code emails that Stripe sends. The Stripe Hosted Pages in the no-code emails and embedded links look and function the same.

- To create financing offers in a sandbox, and to preview test embedded components in your UI, see [Testing](https://docs.stripe.com/capital/testing.md).

| Choose embedded components when | Choose the API when |
| --- | --- |
| You want connected accounts to discover, apply for, and manage financing in a prebuilt, customizable experience in your platform UI. | You need the most control over your Capital program and are prepared to build and maintain more of the integration yourself. |

For a complete comparison of availability, implementation effort, offer emails, application flows, and program capabilities, see [Compare integrations](https://docs.stripe.com/capital/getting-started.md#compare-integrations).

## Onboard to Capital

1. On the [Capital](https://dashboard.stripe.com/connect/capital/discovery) page in the Dashboard, go to **Get Started** > **Continue** > **Custom**.

2. Choose who manages emails for your connected accounts. Select either:

   - **Stripe** (Recommended): If you choose **Stripe**, you opt for Stripe to send co-branded [emails](https://docs.stripe.com/capital/how-capital-for-platforms-works.md#email-notifications) to your connected accounts. You can adjust your branding in these emails in your [Connect settings](https://dashboard.stripe.com/settings/connect/onboarding-interface). To receive Capital offers, eligible connected accounts must have an email saved with Stripe. Confirm and upload any missing email addresses through the [Stripe Comms Center](https://dashboard.stripe.com/connect/comms_center/collect?integration=capital_for_platforms). You must have the necessary consent to share email addresses with Stripe. Only available to platforms in the US.
   - **Custom**: If you choose **Custom**, you can listen to webhook events to send emails to your connected accounts. Any custom emails must pass compliance review, which takes 5-7 business days. To learn how to manage your own emails, see [Set up an API integration](https://docs.stripe.com/capital/api-integration.md#send-offer-email).

3. Choose how connected accounts accept and manage Capital financing after you launch. Select:

   - **Embedded components** (Recommended): If you choose this option, you opt to use embedded components to enable eligible connected accounts to accept and manage their financing directly in your platform’s UI. Stripe can send co-branded emails to connected accounts with a link to platform UI through the [no-code integration](https://docs.stripe.com/capital/no-code-integration.md)

   - **Stripe-hosted**: If you choose this option, this means your connected accounts can accept and  manage financing in a Stripe-hosted page, opened from a link in a co-branded email sent by Stripe. If you want a Stripe-hosted page, see [Set up a no-code integration](https://docs.stripe.com/capital/no-code-integration.md) instead. This option is only available to platforms in the US.

4. Choose how to market your Capital program to your connected accounts. Marketing might help increase the discoverability and adoption of your Capital program. Select either:

   - **No additional marketing planned** (Recommended): This option means you opt for Stripe to send marketing emails to your connected accounts. You can always [add custom marketing](https://docs.stripe.com/capital/embedded-component-integration.md#custom-marketing), after you launch. This option is only available to platforms in the US.
   - **Additional marketing planned**: This option means you opt to create and send custom marketing (such as blog and social media posts) to your connected accounts. Additional marketing requires you to complete outstanding tasks in Asana. Any custom assets you upload must pass compliance review (up to 5-7 business days for approval). All custom marketing must adhere to our [marketing guidelines](https://docs.stripe.com/capital/marketing.md).

5. Click **Continue** to acknowledge that onboarding to Capital might impact any reports you already provide to your connected accounts.

   If you already provide existing financial reports to your connected accounts in your platform’s UI, onboarding to Capital might affect the amount reflected in those transactions. Confirm with your team developer the types of reports and the level of detail you provide to your connected accounts.

   Depending on the complexity (usually if your reports have filtering or grouping functionality), you might need to synchronize the data for these reports with Capital’s transactions. Alternatively, you can provide separate Capital reports (using embedded components or Stripe APIs) in the designated Capital page in your platform’s UI to your connected accounts. To learn more, see [Reconcile and provide reports](https://docs.stripe.com/capital/reporting-and-reconciliation.md).

6. Agree to the contract and e-sign policy.

7. To sign, enter your first and last name, and click **Continue**.

8. If required, complete compliance review.

   - Click **Begin compliance review**
   - Click **Provide materials** to open the Asana Dashboard, and complete outstanding tasks.

After you pass compliance review, Stripe notifies you when you’re ready to send offers.

## Install Capital embedded components

Capital components are currently in private preview and require the use of SDKs.

Install a beta version of the Stripe SDKs to create account sessions for private preview components:

- [Ruby](https://github.com/stripe/stripe-ruby/#public-preview-sdks) `>=15.5.0-beta.1`
- [Python](https://github.com/stripe/stripe-python/#public-preview-sdks) `>=12.5.0b1`
- [PHP](https://github.com/stripe/stripe-php/#public-preview-sdks) `>=17.6.0-beta.1`
- [Node](https://github.com/stripe/stripe-node/#public-preview-sdks) `>=18.5.0-beta.1`
- [.NET](https://github.com/stripe/stripe-dotnet#public-preview-sdks) `>=48.5.0-beta.1`
- [Java](https://github.com/stripe/stripe-java#public-preview-sdks) `>=29.5.0-beta.1`
- [Go](https://github.com/stripe/stripe-go#public-preview-sdks) `>=82.5.0-beta.1`

Use the beta version of the Stripe’s client-side libraries to render private preview components:

#### npm

Install the library:

```bash
npm install --save @stripe/connect-js@preview
```

If you’re using React in your application:

```bash
npm install --save @stripe/react-connect-js@preview
```

#### GitHub

Download the [@stripe/connect-js](https://github.com/stripe/connect-js) and [@stripe/react-connect-js](https://github.com/stripe/react-connect-js) libraries source code directly from GitHub.

## Select embedded components

Choose which embedded components you want to embed in your platform’s UI. We recommend you use the Capital promo tile and Capital financing components. Use the other components as needed.

| Embedded component | Purpose | Apply to |
| --- | --- | --- |
| [Capital promo tile](https://docs.stripe.com/capital/promotional-tile.md) (Recommended) | Allow connected accounts to apply for financing offers directly in your platform’s UI. This is the smallest version of all the components that provides white-labeled promotion content to your connected accounts. This component excludes educational content. | High-traffic pages, such as at the top of your website’s home page or the sidebar. |
| [Capital financing](https://docs.stripe.com/connect/supported-embedded-components/capital-financing.md) (Recommended) | Allow connected accounts to manage their financing balance directly in your platform’s UI. | High traffic areas after the user is logged in, such as their payments and payouts or reporting page |
| [Capital financing manual payment](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-manual-payment.md) | Add the Stripe manual payment flow to a platform that provides its own Capital financing and reporting UI. | Behind a platform-owned **Make a payment** action on a financing or reporting page. |
| [Capital promotion](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-promotion.md) | Allow connected accounts to apply for financing offers directly in your platform’s UI. This component includes educational and promotional content about your program. This component is similar to the promo tile, but larger. | On pages with more space or a dedicated Capital of Financing page within your platform website, such as the connected account’s Capital page in the platform’s dashboard |
| [Capital application](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-application.md) | Allow connected accounts to apply for financing offers directly in your platform’s UI. This component excludes educational and promotional content about your program | Conditionally in the connected account’s Capital page in the platform’s dashboard, so they can complete pending capital loan applications. |

## Create an Account Session

Create an [Account Session](https://docs.stripe.com/api/account_sessions/create.md) to give your connected accounts access to an embedded component.

To create an account session for each component, see:

- [Capital promo tile](https://docs.stripe.com/capital/promotional-tile.md#account-session)
- [Capital financing](https://docs.stripe.com/connect/supported-embedded-components/capital-financing.md#create-an-account-session)
- [Capital financing manual payment](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-manual-payment.md#create-an-account-session)
- [Capital promotion](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-promotion.md#create-an-account-session)
- [Capital application](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-application.md#create-an-account-session)

## Initialize Connect.js

After creating the Account Session, initialize a `StripeConnectInstance` using the returned client secret. Learn how to [initialize and configure Connect.js](https://docs.stripe.com/connect/get-started-connect-embedded-components.md?platform=web#load-and-initialize-connectjs).

## Render the Capital embedded component

After you initialize `StripeConnectInstance`, render the Capital components on the front end. Each component features custom events and callback functions, allowing you to tailor them to fit your UI’s specific needs. The components also offer the option to provide custom URLs for a fully white-labeled integration for your customers.

To render each component, see:

- [Capital promo tile](https://docs.stripe.com/capital/promotional-tile.md#render-the-component)
- [Capital financing](https://docs.stripe.com/connect/supported-embedded-components/capital-financing.md#render-the-component)
- [Capital financing manual payment](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-manual-payment.md#render-the-component)
- [Capital promotion](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-promotion.md#render-the-component)
- [Capital application](https://docs.stripe.com/connect/supported-embedded-components/capital-financing-application.md#render-the-component)

## Style and customize the components

[Customize embedded components](https://docs.stripe.com/connect/customize-connect-embedded-components.md) to align the component’s fonts, colors, and UI style with your platform’s branding.

## Handle load errors

After rendering the component, review how to [handle load errors](https://docs.stripe.com/connect/get-started-connect-embedded-components.md?platform=web#reacting-to-load-errors) to make sure your integration can gracefully manage cases when components fail to load.

## Submit components for review

To use any of the Capital components in live mode, Stripe and our financial partners must review and approve all customer-facing content that references Stripe Capital:

1. [Create a test offer in a sandbox](https://docs.stripe.com/capital/testing.md#create-offer), and set the offer status to `delivered`. Use this test offer to preview the application component in your platform’s website or dashboard.
2. Capture a preview of the sandbox offer and how the embedded component displays in your platform’s UI (such as screenshots or a recorded video).
3. [Submit the preview to Stripe](https://form.asana.com/?k=8K51UWmWhttehNFD5qBLdg&d=974470123217835). After approval, Stripe enables you to use the component in live mode.

## Enable automatic offers

1. Go to the [Capital onboarding](https://dashboard.stripe.com/connect/capital/discovery) page in the Dashboard.
2. (Optional) Click **Manually send first offer** to send a single offer to an eligible connected account. View the offer status in **Financing Offers** tab in the Dashboard.
3. Click **Activate automatic offers** > **Send offers**.

All eligible connected accounts with an email address receive an offer email the following business day. Connected accounts receive additional offer emails every 30 days, as long as they remain eligible.

Connected account selection is randomized to comply with the [Equal Credit Opportunity Act](https://www.fdic.gov/resources/supervision-and-examinations/consumer-compliance-examination-manual/documents/5/v-7-1.pdf) (ECOA), which protects borrowers by prohibiting unfair and discriminatory practices.

## Track your offers

You can track all the offers you send to eligible connected accounts. These offers display in the **Financing Offers** tab, where you can see all the delivered offers. You can also track accepted offers. To learn more, see [Metrics](https://docs.stripe.com/capital/reporting.md)

### Download data

1. To export all your offers in a CSV file, click **Export**.
2. Select the time zone, date range, and columns you want to export. If you’ve applied any filters, they also apply to the data export.

### Monitor capital metrics

To view insights about your Capital program, click the **Overview** tab in the Dashboard. You can see pending and active offers, in-progress financing offers, and fully repaid offers. To learn more, see [Metrics](https://docs.stripe.com/capital/reporting.md).

## Optional: Publish custom marketing

After you launch a program, you can create and publish custom marketing to promote your Capital program to eligible connected accounts. All assets must adhere to our [marketing guidelines](https://docs.stripe.com/capital/marketing.md), and Stripe must review all custom marketing (approval can take up to 5-7 business days).

If you decide to offer broader marketing (such as a landing page), verify it doesn’t promise eligibility because not all connected accounts are [eligible](https://docs.stripe.com/capital/how-capital-for-platforms-works.md).

## See also

- [Reconcile and provide reports](https://docs.stripe.com/capital/reporting-and-reconciliation.md)
- [Import non-Stripe data into Capital](https://docs.stripe.com/capital/import-non-stripe-data.md)
