<!-- Source URL: https://docs.stripe.com/connect/platform-express-dashboard-taxes-implementation -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Prepare your platform for 1099 e-delivery

Set up your platform, prepare your connected accounts and support team, and follow up after Stripe starts outreach.

Stripe begins emailing your connected accounts the week of November 3 to confirm their tax information and collect e-delivery consent. Use this page to get your platform ready before that outreach starts, and to follow up with your connected accounts after it begins. For email timing and after-filing follow-up, see the [1099 email timeline and templates](https://docs.stripe.com/connect/platform-express-dashboard-taxes-communication.md).

## Before Stripe starts outreach

Start these tasks now, and finish them before outreach from Stripe begins. You can do them in any order.

### Configure your Stripe settings

These settings control what Stripe sends to your connected accounts.

- **Configure your platform tax settings for the tax year**: Include the delivery settings that enable e-delivery and early collection of identity information for connected accounts. Turning these on triggers emails from Stripe to connected accounts starting in November. See [Configure your platform tax settings](https://docs.stripe.com/connect/get-started-tax-reporting.md). Learn more about [e-delivery on Stripe Express](https://docs.stripe.com/connect/platform-express-dashboard-taxes-walkthrough.md) and [e-delivery with Connect embedded components](https://docs.stripe.com/connect/platform-embedded-taxes-walkthrough.md).
- **Update your Connect branding settings**: Stripe uses your icon, colors, and business name in emails to connected accounts. Go to the [Connect settings page](https://dashboard.stripe.com/account/applications/settings), and in the **Branding** section customize the name, color, and icon. Use a 128x128 pixel icon.
- **Confirm your support email address**: Stripe uses it in the e-delivery consent dialog. Go to your [Account details](https://dashboard.stripe.com/settings/account?support_details=true) page in the Dashboard, and confirm the **Support email** in the **Public business information** section.
- **Preview and test the outreach email from Stripe**: Go to the [Emails page](https://dashboard.stripe.com/settings/connect/emails) and preview the email. You can send a test email.

### Prepare your connected accounts and support team

- **Add missing email addresses**: Stripe requires an email address for each connected account to confirm tax information and e-deliver tax forms. On the [1099 Dashboard page](https://dashboard.stripe.com/connect/taxes/forms), use the `Missing email address` filter to find accounts that need one, then [add the email address](https://docs.stripe.com/connect/express-dashboard-taxes.md#update-the-email-addresses).
- **Contact accounts that need updated tax information**: Having accurate tax data at filing time prevents errors on finalized forms. See [Remediate missing tax information](https://docs.stripe.com/connect/identify-forms-missing-information.md).
- **Review accounts that aren’t eligible for e-delivery**: Stripe can only deliver paper forms to these accounts. Work with your team to review the [edge cases](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md#edge-cases-for-pre-filing-confirmation-and-edelivery-via-stripe-express).
- **Prepare your support team for tax season**: Grant the Tax Analyst role to anyone on your team who needs permissions to work with tax forms. See [Teams and user roles](https://docs.stripe.com/get-started/account/teams.md). Also create or update [FAQs](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md) for your internal support teams.
- **Tell your connected accounts to expect an email from Stripe**: Do this before e-delivery begins.
- **Create a support article for your connected accounts**: Explain the tax timeline and your partnership with Stripe for taxes. See the [DoorDash support article](https://help.doordash.com/dashers/s/article/Common-Dasher-Tax-Questions?language=en_US) for an example, and the [connected account FAQ templates](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md) for sample answers.

## After Stripe starts outreach

- **Check who Stripe has already emailed**: On the [1099 Dashboard page](https://dashboard.stripe.com/connect/taxes/forms), filter for accounts with a **Pre-filing confirmation** status of **Sent**.
- **Send reminder emails to those accounts**: After outreach begins, we recommend a weekly cadence for reminder emails. You can send another reminder before you file and e-deliver 1099 tax forms in late January.

For email templates, timing, and follow-up after you file, see the [1099 email timeline and templates](https://docs.stripe.com/connect/platform-express-dashboard-taxes-communication.md).
