<!-- Source URL: https://docs.stripe.com/get-started/account/profile -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe profiles

Create and manage a public identity for your business on Stripe.

With a Stripe profile, businesses can find, verify, and connect with each other on Stripe.

A Stripe profile lets you:

- Become discoverable to other businesses and agents.
- Publish selected charts and metrics.
- [Make your checkout agent-ready](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail.md).

> Stripe profiles aren’t available in India.

## Create your profile 

1. In the Dashboard, go to **[Stripe profile](https://dashboard.stripe.com/profiles)**, then click **Get started**.
2. Add your business display name.
3. Add a profile handle, such as `@stripe`. Handles start with `@` and uniquely identify your business across Stripe. Choose a short handle.
4. (Optional) Add additional information about your business, such as a description, logo, website, and contact information.
5. Click **Create profile**.

## Edit your profile 

1. In the Dashboard, go to **[Stripe profile settings](https://dashboard.stripe.com/settings/profile)** and make your changes.
2. Click **Save details**.

## Where your public profile appears 

If your profile is public, it appears in these places:
![Public Stripe profile for Stripe showing its handle, business description, country, and website.](https://b.stripecdn.com/docs-statics-srv/assets/stripe-profile-public-profile.2da353c5bd93cf0fd0e81ce2a87b107b.png)

- Your Stripe profile page (example: **profile.stripe.com/@stripe)**
- [Dashboard search](https://docs.stripe.com/dashboard/search.md)
- Stripe-generated [invoices](https://docs.stripe.com/invoicing.md)
- [Stripe Directory](https://docs.stripe.com/directory.md), accessed through the Stripe CLI (no login required)

## Manage your profile visibility 

When your profile is public, people can find it in [Dashboard search](https://docs.stripe.com/dashboard/search.md) or open it directly using your profile URL. The username on [invoices](https://docs.stripe.com/invoicing.md) you send also links to your profile.

People can also find your profile in [Stripe Directory](https://docs.stripe.com/directory.md) using the Stripe CLI.

You can [hide individual contact details](https://docs.stripe.com/get-started/account/profile.md#hide-individual-contact-details) or [make your profile private](https://docs.stripe.com/get-started/account/profile.md#private) in [Stripe profile privacy settings](https://dashboard.stripe.com/settings/profile/privacy).

### Hide individual contact details

You can hide your profile email, phone number, or business address without making your profile private. When you hide one or more of these details but don’t have a private profile, the following behaviors apply when another business uses your profile to add you as a customer:

- **Email**: Stripe doesn’t autofill your email address. Other businesses can’t use that email address to find your profile in Dashboard search, but they can still find it using other details.
- **Phone number**: Stripe doesn’t autofill your billing phone number.
- **Business address**: Stripe doesn’t autofill your billing address except for your country. Your country remains visible while your profile is public, even if you hide your business address.

These settings control only what Stripe shares from your profile. Other businesses can still send you invoices or subscription emails using an email address they already have or enter separately.

**Stripe Directory**: Hiding your contact details doesn’t remove your profile from Stripe Directory. People can still find it by searching for your display name, handle, or words from your business description.

### Make your profile private 

In the Dashboard, go to [Stripe profile privacy settings](https://dashboard.stripe.com/settings/profile/privacy) and turn on **Private Stripe profile**.

Anyone with your profile URL can still open the page without signing in, but they can see only your display name, handle, and branding. Making your profile private doesn’t change invoices that other businesses have already sent you, even if they used your profile to fill in some of your customer details.

If your profile is private:

- Other businesses can’t find your profile in Dashboard search or use profile search to add you as a customer. They can still add you manually.
- Stripe doesn’t show your profile username on new invoices you send. Stripe removes the username link from the hosted invoice page for invoices you’ve already sent, but invoice PDFs generated and emails sent before you made your profile private still include your handle.

**Stripe Directory**: Your profile also stops appearing in Stripe Directory search when it’s set to private.

| Profile field | Public profile | Private profile |
| --- | --- | --- |
| Display name | Visible | Visible to anyone with the profile URL |
| Handle | Visible | Visible to anyone with the profile URL |
| Branding | Visible | Visible to anyone with the profile URL |
| Email address | Can be hidden | Hidden |
| Phone number | Can be hidden | Hidden |
| Business address (excluding country) | Can be hidden | Hidden |
| Country | Visible (excluding business address) | Hidden |
| Business description | Visible | Hidden |

## Add a payment link 

Other businesses on Stripe can pay you through your profile when you add an eligible [payment link](https://docs.stripe.com/payment-links/create.md#get-started). The payment link must be active and must use the **Customers choose what to pay** model.

To add a payment link to your profile, follow these steps:

1. In the Dashboard, go to [Stripe profile settings](https://dashboard.stripe.com/settings/profile#paymentLink).
2. Select an eligible payment link or create a new one.
3. Click **Save details**.

## Profile indicators

Profile indicators display information about your business.

### Nonprofit indicator

**Nonprofit** indicates that Stripe has verified your nonprofit. It automatically appears on your profile [if you qualify](https://support.stripe.com/questions/fee-discount-for-nonprofit-organizations), and it can’t be hidden.

### Strong subscriber retention indicator 

**Strong subscriber retention** indicates that your business’s subscriber churn rate compares favorably with those of similar businesses on Stripe. Qualifying businesses can choose to display it on their public Stripe profile.

To be evaluated, your business must meet these requirements:

- Use Stripe Billing for fixed-price subscriptions.
- Have at least 100 active subscribers.
- Have at least 6 completed months of subscriber churn data.
- Belong to a qualifying [Billing Analytics peer group](https://docs.stripe.com/billing/subscriptions/analytics/benchmarking.md).
- Have a churn rate at or below the 10th percentile of your peer group, with enough data for a reliable comparison.
- Have a standalone Stripe account or Standard connected account.

Stripe evaluates your trailing subscriber churn rate monthly. You earn the indicator after three consecutive qualifying evaluations. Stripe removes it after two consecutive non-qualifying evaluations.

#### Manage visibility of the Strong subscriber retention indicator 

Sharing is off by default. To make it visible on your profile:

1. In the Stripe Dashboard, go to [Stripe profile overview settings](https://dashboard.stripe.com/settings/profile) and enable **Show indicators**.
2. Click **Save details**.

Stripe evaluates only activity measurable through Stripe Billing, and your Billing Analytics configuration can affect results.
