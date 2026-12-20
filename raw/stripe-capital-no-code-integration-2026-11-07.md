<!-- Source URL: https://docs.stripe.com/capital/no-code-integration -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up a no-code integration

Launch a no-code Capital program and customize your integration with embedded components.

Launch a Capital program without writing code using the Stripe Dashboard. Launching a program means you’ve enabled sending automatic financing offers to eligible connected accounts. After you launch, you can further customize your program using either embedded components or Stripe APIs using this guide.

## Before you begin

- No-code integrations are only available in the US, Canada, and Australia. For platforms with connected accounts in the United Kingdom, France, and Germany, see [Set up embedded components program](https://docs.stripe.com/capital/embedded-component-integration.md), or see [Build a custom integration](https://docs.stripe.com/capital/api-integration.md).
- Review the [Capital demo](https://dashboard.stripe.com/capital/demo). This demo shows how to launch a basic Capital program and enable sending financing offers to your connected accounts. It also displays the Stripe-hosted Capital page your connected account interacts with to accept and manage their financing.

## Get started with a video demo 

This short video shows you how to launch a Capital program in the Dashboard, without needing to write any code.
[Watch on YouTube](https://www.youtube.com/watch?v=Qs1IrBtfS94)
## Choose a no-code integration

On the [Capital](https://dashboard.stripe.com/connect/capital/discovery) page in the Dashboard, select **Get Started** > **Continue** > **No code**.

## Preview emails for your connected accounts

Click **Continue** to preview the co-branded emails Stripe sends to your connected accounts. For no-code integrations, Stripe provides co-branded financing offers and servicing emails to your connected accounts. You can adjust your branding in these emails in your [Connect settings](https://dashboard.stripe.com/settings/connect/onboarding-interface) in the Dashboard.

### Upload emails for connected accounts

To receive Capital offers, connected accounts must have an email saved with Stripe. You can confirm email addresses, and upload missing email addresses for all eligible connected accounts through the [Stripe Comms Center](https://dashboard.stripe.com/connect/comms_center/collect). You must have the necessary consent to share email addresses with Stripe.

By default, we try to email the connected account’s business representative with their Capital offer. If there isn’t an email, we use the connected account’s email, which is usually a general support email alias for a business. If a connected account clicks the button in the email to view their offer, they must confirm their identity to accept a financing offer on behalf of their business.

## Select marketing

Announce and promote the Capital program to your connected accounts. Marketing might help increase the discoverability and adoption of your Capital program. You can market your Capital program to your connected accounts in several ways:

### Stripe marketing only (Recommended)

To send Stripe co-branded emails with financial offers to your connected accounts, select **Stripe marketing only**. We recommend this option because these marketing emails are pre-approved by Stripe and our financial partners. You can always add custom marketing (such as announcement emails and social media posts) in compliance with our [guidelines](https://docs.stripe.com/capital/marketing.md#promoting-capital), after you launch.

### Stripe and custom marketing

Send Stripe co-branded emails with financial offers to your connected accounts. To publish custom marketing assets (such as in-app notifications, blog posts, and social media):

1. Select **Continue with compliance review**.
2. Complete the outstanding tasks in Asana. Any custom assets you upload must pass compliance review, which can take at least 5–7 business days.

To learn about the guidelines for custom marketing, see [How to market Capital](https://docs.stripe.com/capital/marketing.md).

## Capital transactions and reports

If you already provide existing financial reports to your connected accounts in your platform’s UI, onboarding to Capital might affect the amount reflected in those transactions. Confirm with your team developer the types of reports and the level of detail you provide to your connected accounts.

Depending on the complexity (usually if your reports have filtering or grouping functionality), you might need to synchronize the data for these reports with Capital’s transactions. Alternatively, you can provide separate Capital reports (using embedded components or Stripe APIs) in the designated Capital page in your platform’s UI to your connected accounts. To learn more, see [Reconcile and provide reports](https://docs.stripe.com/capital/reporting-and-reconciliation.md).

## Sign partnership contract

1. Agree to the contract and e-sign policy.
2. To sign, enter your first and last name, and click **Continue**.
3. Click **Launch**.

## Enable automatic offers

1. (Optional) Click **Manually send first offer** to send a single offer to an eligible connected account. View the offer status in **Financing Offers** tab in the Dashboard. Return to the [Capital onboarding](https://dashboard.stripe.com/connect/capital/discovery) page.
2. Click **Activate automatic offers**.

All eligible connected accounts with an email address receive an offer email the following business day. Connected accounts receive additional offer emails every 30 days, as long as they remain eligible.

Connected account selection is randomized to comply with the [Equal Credit Opportunity Act](https://www.fdic.gov/resources/supervision-and-examinations/consumer-compliance-examination-manual/documents/5/v-7-1.pdf) (ECOA), which protects borrowers by prohibiting unfair and discriminatory practices.

## Track your offers

You can track all the offers you send to eligible connected accounts. These offers display in the **Financing Offers** tab, where you can see all the delivered offers. You can also track accepted offers. To learn more about the Capital page in the Dashboard, see [Metrics](https://docs.stripe.com/capital/reporting.md).

### Download data

1. To export all your offers in a CSV file, click **Export**.
2. Select the time zone, date range, and columns you want to export. If you’ve applied any filters, they also apply to the data export.

## Optional: Monitor Capital metrics

To view insights about your Capital program, click the **Overview** tab in the Dashboard. You can see pending and active offers, in-progress financing offers, and fully repaid offers. To learn more, see [Metrics](https://docs.stripe.com/capital/reporting.md).

## Optional: Increase program discoverability

After you launch a no-code integration, use the [Capital promo tile](https://docs.stripe.com/capital/promotional-tile.md) embedded component to increase your program’s discoverability. This lets eligible connected accounts view their offer and apply for financing directly in your platform’s UI. The promo tile can help increase financing application rates more than an email-only program.

## Optional: Manage payments in your platform's UI

After you launch a no-code integration, use the [Capital financing](https://docs.stripe.com/connect/supported-embedded-components/capital-financing.md) embedded component to let connected accounts manage their payment progress, review transaction history, and complete payments toward their balance directly in your platform’s UI.

To use embedded components in live mode, you must [enable automatic offers](https://docs.stripe.com/capital/no-code-integration.md#enable-automatic-offers).

## Optional: Publish custom marketing assets

After you launch a no-code integration, you can create and publish custom marketing assets to promote your Capital program to eligible connected accounts. For compliance reasons, Stripe must review all custom marketing to ensure they’re in compliance with our [guidelines](https://docs.stripe.com/capital/marketing.md).

This also includes any copy used alongside any of the embedded components, including headers, footers, landing page title, and URLs. It can take at least 5–7 business days to review and approve these assets. To learn more, see:

- [Marketing for Capital](https://docs.stripe.com/capital/marketing.md)
- [Pre-approved FAQ and support page](https://docs.stripe.com/capital/servicing.md)

## See also

- [Reconcile and provide reports](https://docs.stripe.com/capital/reporting-and-reconciliation.md)
- [Import non-Stripe data to Capital](https://docs.stripe.com/capital/import-non-stripe-data.md)
