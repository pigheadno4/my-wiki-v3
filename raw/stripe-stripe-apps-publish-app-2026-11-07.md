<!-- Source URL: https://docs.stripe.com/stripe-apps/publish-app -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How to publish an app to the Stripe App Marketplace

Learn how to get your app approved for the Stripe App Marketplace.

Use this guide if you’ve authored an app and want to make it publicly available. If your app only needs to be available to your own *team members* (A team member is a user with controlled access to some features of your Stripe account, like an administrator, developer, or support specialist), learn how to [upload and install your app](https://docs.stripe.com/stripe-apps/upload-install-app.md) instead. This guide describes how to the [Stripe App Marketplace](https://marketplace.stripe.com), and how to complete the app review process to verify that your app meets Stripe app standards. If you’re only looking to install your app in a small number of accounts, see [external testing](https://docs.stripe.com/stripe-apps/test-app.md).

## Requirements and restrictions

- You must [activate](https://docs.stripe.com/get-started/account/set-up.md) your account.
- You can only publish one app per account.
- Stripe can only support English language listings.
- Contact Stripe if you need to remove your app from the Stripe App Marketplace.
- Your business purpose can’t be on the Stripe [Prohibited and Restricted Businesses](https://stripe.com/legal/restricted-businesses) list.

## Steps to publish your app

1. [Update your app manifest](https://docs.stripe.com/stripe-apps/publish-app.md#update-your-manifest)
2. [Prepare your app](https://docs.stripe.com/stripe-apps/publish-app.md#prepare-your-app)
3. [Write your listing](https://docs.stripe.com/stripe-apps/publish-app.md#write-your-listing)
4. [Submit your app for review](https://docs.stripe.com/stripe-apps/publish-app.md#submit-app-for-review) (then wait 4 business days)
5. [Publish your app](https://docs.stripe.com/stripe-apps/publish-app.md#app-review-decision-and-publication)

We might send you an email requesting changes to your listing before you can publish it. You also need to resubmit and pass review again if you make changes to your app or listing.

## Update your app manifest

### Set the distribution type

```bash
stripe apps set distribution public
```

This updates your manifest:

```json
{
  "id": "com.example.app",
  "version": "1.2.3",
  "name": "Example Tool",
  "icon": "./example_icon_32.png",
  "distribution_type": "public"
}
```

### Add required permissions

Add permissions using:

```bash
stripe apps grant permission "PERMISSION_NAME" "EXPLANATION"
```

### Select your app version

Select your app version on the [Apps page](https://dashboard.stripe.com/apps) in the Dashboard.

### Include ui_extension only for apps with a Dashboard UI

- If your app has a UI in the Stripe Dashboard (capability type = `ui_extension`), implement the UI screens and add the matching `ui_extension` views to the app manifest. Your app can include one or more of the following views:

  - **Drawer views**: Appear in the app drawer on [specific Dashboard pages](https://docs.stripe.com/stripe-apps/reference/viewports.md) or across all pages.
  - **Settings page**: Lets users configure your app. Learn how to [add a settings page](https://docs.stripe.com/stripe-apps/app-settings.md).
  - **Full-page view**: Gives your app a dedicated Dashboard page using the `stripe.dashboard.fullpage` viewport. Learn more about [full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md).

- If your app is only a data integration (capability type = `data_integration`) and doesn’t need UI, don’t include any views. Instead, leave the `ui_extension` views empty in the `stripe-app.json` file.

```json
"ui_extension": []
```

To learn more about the app manifest, an index of all fields, types, and descriptions, see [App manifest reference](https://docs.stripe.com/stripe-apps/reference/app-manifest.md) .

### Common mistakes when creating the app-manifest

1. The app manifest field `allowed_redirect_uris` must not contain localhost or dummy URLs. These entries pose a significant security risk and can enable unauthorized redirects. If you added localhost or dummy URLs for testing, remove them before uploading your app.
2. The App name must be same for the App listing and App manifest file.
3. Make sure you include the app logo image path in the app manifest. The logo specified in the manifest must match the logo you upload in the app listing.
4. Update the `sandbox_install_compatible` value to `true` to enable installing the app into a Stripe sandbox account. This will help to test any features related to app subscriptions or checkout using the Stripe sandbox account.

### Upload your app

```bash
stripe apps upload
```

View the app details on **Stripe Dashboard** > **Developers** > **Apps** section.

## Prepare your app

Next, create an installation process for installers on other accounts.

- Select the appropriate [API authentication method](https://docs.stripe.com/stripe-apps/api-authentication.md) based on your app and its use-case requirements.
- If using third-party OAuth, make sure that your app is fully verified and approved by any third-party provider (for example, Google, Facebook, LinkedIn) you offer. If your app isn’t verified, you’ll typically see a message such as “Google hasn’t verified this app”. Don’t request permissions beyond what you need from these providers.
- If your app has a subscription plan checkout button, then direct users from your Stripe App to your platform before navigating to Stripe Checkout.
  - For example: A button or link in your app’s settings page, drawer, or full-page view that says “Upgrade to a paid subscription” first links to your own website where the user can learn about the cost and plan details, and then begin the payment process.
- If your app has a UI component, make sure to use the Stripe [design UI](https://docs.stripe.com/stripe-apps/design.md)
- If your app has a full-page view, follow the [full-page app design patterns](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md) and meet the full-page requirements in [App review requirements](https://docs.stripe.com/stripe-apps/review-requirements.md).
- If you’re using [OAuth 2.0](https://docs.stripe.com/stripe-apps/api-authentication/oauth.md) to authenticate connection request with Stripe:
  - When submitting an OAuth app for review, you need to use the [public install link](https://docs.stripe.com/stripe-apps/api-authentication/oauth.md#publish-app) to redirect. You can find this in the **Settings** tab (not the channel install link), and the path looks like **https://marketplace.stripe.com/oauth/v2/authorize?client\_id=$(clientId)&redirect\_uri=$(redirect\_uri)&state=$(state)**. Stripe deprecated the Connect Stripe authentication method, so use this OAuth method instead.
  - **External Test URL**: This URL is solely intended for local testing and implementation purposes. It isn’t valid for published applications. Upon completing your implementation and testing, you must replace this with the Public Install URL (detailed below).
  - **Public Install URL**: When submitting your application for review, you must use Live mode Public Install URL. This URL is inaccessible to the public and app developer until your application is published to Stripe App Marketplace, However, Stripe app-review team can access this URL and install your app for review.

## Write your listing

The type of app determines how you present your app listing. The two main types of apps are those with a UI in the Stripe Dashboard, and those without one. A Dashboard UI can include drawer views, a settings page, a full-page view, or a combination of these.

### Example app types

An example of an app with a UI in the Stripe Dashboard is [Mailchimp](https://marketplace.stripe.com/apps/mailchimp). An example of an app without a UI in the Stripe Dashboard is [Hubspot](https://marketplace.stripe.com/apps/hubspot-data-sync).

### How to write a compelling listing

The app listing submission page has three main sections:

- The first section clearly states your app’s main value proposition and the primary problem it solves for Stripe users.
- The second and third sections provide more detail about your app’s main use cases and explain how your app addresses each one.

### Required fields

| Content | Specifications | Guidelines | Example |
| --- | --- | --- | --- |
| Name | 35 characters maximum. Must not contain any of the following words or names: “Stripe,” “app,” “free,” or “paid.” | Appears alongside your app logo throughout the Marketplace and on your app listing page. Must be the same name uploaded in `stripe-app.json`. It can’t contain the words “Stripe”, “app,” “RAK,” “Generator,” “API Key,” “Authenticator,” “free,” or “paid.” | EmailWorld |
| Icon logo | Image must be high-resolution, at least 300x300 pixels, 1:1 aspect ratio (square), .PNG or .JPG format, and under 10MB. Must be the same logo used in the app manifest. | - Appears alongside your app name throughout the App Marketplace and on your app listing page.
- Add app logo image in app listing should be the same as uploaded in app manifest file `stripe-app.json`.
- Don’t use other company’s or brand’s logo without their explicit legal permission, or in any way that implies they endorse your app.
- Logo image must be square with 1:1 aspect ratio. |  |
| Built by | 80 characters max. | Name of the individual or organization that built and maintains the app. | EmailWorld, Inc |
| Category | Select the category that best describes your app. | If another category is more appropriate, Stripe adjusts it and notifies you during app review. | - Support
- Sales |
| Subtitle | 80 characters max. | Appears alongside your app name throughout the Marketplace and on your app listing page. This is a concise phrase summarizing the value of your app. Avoid keyword stuffing, marketing jargon, and hyperbole. | See and edit a customer’s support history from the Stripe Dashboard. |
| About | 1000 characters max. | Briefly describe what your company does, who your products are for, and the value they deliver for people. An ideal description is one to two sentences that overviews your main product or overall company, followed by a brief description of your Stripe app. Avoid hyperbole, marketing jargon, keyword stuffing or unprovable claims (for example, “The world’s best support product”). | EmailWorld is an email delivery service for growing e-commerce businesses. The EmailWorld app brings our advanced messaging capabilities into Stripe so you can reach your audience in just a few clicks. |
| Works with | Automatically populated but can be modified here. | Your app manifest automatically populates this, but you can edit it using the provided select menu. This lets users know what [parts of the Stripe Dashboard](https://docs.stripe.com/stripe-apps/reference/viewports.md) your app works with. Full-page views and views that aren’t tied to a specific Dashboard page, such as onboarding, populate this field with **All Stripe Dashboard pages**. If your app only has these views, replace this default with the products your app works with. | - Payments
- Customers |
| Key-Features | Add up to three key features that highlight your app’s specific use cases in the context of Stripe Dashboard. | - Each feature explains how the app interacts with and enhances Stripe. Use clear, value-focused titles and high-quality screenshots that don’t show real customer data.
- The first section in Key-feature must explain the high-level value proposition of your app and the most important problem the app and your business solves for Stripe users. The second and third sections must go into more detail about primary app use cases and how the app solves each problem.
- You must align the key-feature title, description, and image. The content in the title and description must match and accurately represent the uploaded key-feature image.
- Make sure images are high quality (Max 5 MB) and properly cropped, and don’t describe your company overall. |  |
| Title | 80 characters max. | Appears alongside your key feature visual and description. This is a concise phrase summarizing the use case for your app, in plain language. | Get email insights on Stripe customers. |
| Description | 300 characters max. | A description of how the feature works, and how it benefits someone using it. Describe any limitations. Optionally include a brief company description. | View email activity, such as opens and clicks, as it relates to your Stripe customers. This allows you to assess how well your campaigns lead to sales without having to toggle between tabs. |
| Image | High-resolution with a minimum of 1600 pixels wide (no height minimum), and 10MB or less, in PNG or JPG format. | Show your app in the context of the Stripe Dashboard, such as the app drawer or your app’s full-page view. Don’t use screenshots showing real customer data or screenshots of your app while you’re testing. |  |
| Pricing |  | Communicate whether your app is free or requires a paid subscription. Pricing must be listed without hidden fees, and consistent with off-market prices. Don’t advertise your service as free and then require users to pay after they’ve installed the app. | - Free
- Free trial available
- Paid subscription required |
| Pricing page | Required if your app requires a paid subscription. | Provide a link to a pricing page that explains your pricing model to a prospective user. |  |
| Support channel | 1-2 channels where users can contact to you. | Also provide an estimate for response time. | - `help@helptable.com`
- `helptable.com/support` |
| Based in |  | Select each location where your company has headquarters. | United States |
| Supported languages |  | English is pre-selected and required. Stripe only supports English. | English |
| Privacy policy |  | Provide a link to your privacy policy. This is a URL where users can read the privacy policy for both your company and your app. | `emailworld.com/privacy-policy` |
| Terms of service | *Optional* | Provide a link to your Terms of Service. This needs to be a URL where users can read the terms of service for both your company and your and app. |  |
| Company website | *Optional* | Provide a link to your company’s website. Your website must clearly represent your business purpose and identity. |  |
| FAQ page | *Optional* | Provide a link to your app’s FAQ page. |  |
| Technical documentation | *Optional* | Provide a link to your app’s technical documentation page. The documentation needs to explain everything from installing your Stripe app to how to get the most out of its features. |  |
| Permissions | *Automatically populated* | Your app manifest automatically populates this. It lets users know which permissions the app requires. |  |
| Feature Highlights |  | Spotlight 1-3 key features to help users quickly understand what your app does. State the feature’s value using simple language in the feature title. For example, “Resolve tickets from Stripe.” Use high quality visuals that don’t show real customer data. |  |
| Testing guidance |  | Must cover all key features for the production environment. Remember to include the onboarding flow. To expedite app review, attach screen recordings of the more complex flows, annotating video links in the video as needed. | [Example testing scenario](https://docs.stripe.com/stripe-apps/publish-app.md#example-testing-scenario) |
| Test credentials of test accounts |  | Include one or more sets of testing credentials that Stripe can use to install and use your app. Include credentials for the highest role-based access within your app. For example: “admin.” Make sure that the test links you provide for app review connect to Stripe through the app installation, not through Connect onboarding. Provide detailed steps about how to connect your app with Stripe. Disable multi-factor authentication or provide instructions for reviewers to pass it. If your test accounts require specific data to use your app (for example, a CSV file), you must include it with the account. If your app is region specific or has geographical restrictions, provide details about which regions are supported, and test credentials for a Stripe account with the latest version of your app installed. Stripe *doesn’t* permit you to use real (non-test) accounts for the app review process. | [Example test credentials](https://docs.stripe.com/stripe-apps/publish-app.md#example-testing-credentials) |

### Example testing credentials 

| Test account name | Username | Password |
| --- | --- | --- |
| Google Sheets | `teststripeapps@stripe.com` | `teststripeapps` |
| Stripe | `teststripeapps@stripe.com` | `teststripeapps` |

### Example user scenario for Stripe with Google Sheets example app 

| User scenario | Step by step instructions |
| --- | --- |
| Sign in as a user | 1. Install the app from the Stripe App Marketplace.
2. Open the app.
3. Click the **Sign in** button.
4. Enter the Google test credentials (provided for you below).
5. Give the app access to your Google account.
6. Return to the Stripe Dashboard signed into the app. After completing the steps, you can use a service of Google Sheets in your app in the Dashboard. |
| Export data from Stripe to Google Sheets | 1. Navigate to either the Payments or Customers Dashboard page.
2. Open the app in the Dashboard.
3. Click the button in the app drawer to export data.
4. Select a folder (optional).
5. Save the data. The data is now available as a CSV in your Google Drive account. |

## Submit App for review

View the [App Review Requirements](https://docs.stripe.com/stripe-apps/review-requirements.md) page for submission quality requirements.

For reference, the most common issues we see in review are the following:

- If this is a resubmission with an app update, make sure that your testing guidelines cover anything new users might see.
- Verify that your permissions in the manifest have thorough descriptions, and detailed justifications for *issuing* permissions.
- Verify that links, such as the `allowed_redirect_uris` in `stripe-app.json` aren’t broken or localhost URLs.
- Verify image quality and branding compliance.
- Verify all authentication flows and provide clear post-installation instructions:
- Verify test credentials are correct and don’t require 2FA.
- Remove hard-coded API keys from the app.
- Test features in both a sandbox and in live mode, with different user roles.
- For OAuth apps: Verify that you provide the public link in the **Settings** tab, and not the authentication link in the **External Test** tab.
- For apps with a UI: Verify that the key features images show the app interface in the Stripe Dashboard.
- For full-page apps: Verify that your app meets the full-page requirements in [App review requirements](https://docs.stripe.com/stripe-apps/review-requirements.md), and that your testing guidance explains how to open the full-page view from the Apps section of the Dashboard navigation.
- For apps using Checkout: Verify that the payment links first route users through your external payment page, and not directly to Stripe Checkout.

After you click **Submit** on the listing form, you’ll receive an email in 4 business days with an approval or feedback.

## App review decision and publication

If we reject your app, you receive detailed feedback that helps you pass review in the next submission.

After you receive the approval email, go to the [Apps](https://dashboard.stripe.com/apps) page in the Stripe Dashboard. From there, you can preview your listing by clicking **Review and publish**. If you want to make more changes without publishing, click **Cancel and edit** to change and resubmit your app for another review.

To publish your app on the Stripe App Marketplace, click **Publish**. Publishing your app means:

- Any user can discover your app on the Stripe App Marketplace.
- Any Stripe account user can install and use your app.
- You can view [App Analytics](https://docs.stripe.com/stripe-apps/analytics.md) as soon as 24 hours after publication.

## See also

- [App review qualitative requirements](https://docs.stripe.com/stripe-apps/review-requirements.md)
- [Full-page apps](https://docs.stripe.com/stripe-apps/patterns/full-page-apps.md)
