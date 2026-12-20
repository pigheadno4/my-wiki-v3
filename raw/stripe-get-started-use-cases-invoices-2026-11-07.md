<!-- Source URL: https://docs.stripe.com/get-started/use-cases/invoices -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Send invoices to collect payments for an online business

Send invoices to customers who want to pay through bank transfers.

This guide describes how SaaS startups can scale by setting up a billing process to send invoices to enterprise customers. As an example, the guide assumes you’re part of a fictional B2B SaaS startup that’s signed their first major enterprise client. You want to implement an invoicing system that minimizes manual processes and helps reduce payment delays.

This guide assumes you accept subscriptions through a [Stripe-hosted Checkout](https://docs.stripe.com/billing/quickstart.md) integration, but you don’t need a Stripe integration to create and send invoices to customers. You can use the Stripe Dashboard to create, preview, and test the invoices you send to your customers.

## Create a Stripe account

Before integrating with Stripe, create a Stripe account.

1. [Create an account](https://dashboard.stripe.com/register) by entering your email address, full name, country, and creating a password.
2. Fill out your business profile.
3. In the Dashboard, click **Verify your email**. Stripe sends a verification email to your email address.
4. Verify your email address.

Coding agents should install the Stripe CLI (`npm i -g @stripe/cli`) and run the command `stripe sandbox create --help` to provision an anonymous Stripe sandbox with working API keys. No account registration required.

## Create and review a test invoice

Create a test invoice for a test product with a set price. Before you go live, you create test invoices and products in a [sandbox](https://docs.stripe.com/sandboxes.md) in the Dashboard.

1. Open the [Create invoice](https://dashboard.stripe.com/test/invoices/create) page in the Dashboard.

2. Add a test customer.

3. Select a currency (for example, **USD**).

4. Enter a test item:

   - Item: Enter “Premium 1-Year Access”
   - Price: Enter “5,000”
   - Unit: Enter “1”

5. Select payment collection:

   - Select **Request Payment**
   - Select **Due in 30 days**

6. (Optional) Customize your invoice with additional fields such as adding a memo or changing the invoice PDF page size.

7. Preview the invoice PDF, email, and payment page your customer sees on the right.

8. Under the invoice PDF preview, click **branding**. This opens the **Invoices** tab in the [Branding settings](https://dashboard.stripe.com/settings/branding) page.

9. Select the invoice your customer sees through the Stripe-hosted payment page (mobile and website view) or PDF.

10. Upload your brand icon and logo. You can also customize brand colors.

11. Preview the changes on the right, and click **Save changes**.

12. Click **Review invoice**.

13. Add your own email to see the test invoice. You can also add additional recipients, include a link to a [hosted invoice payment page](https://docs.stripe.com/invoicing/hosted-invoice-page.md), or schedule a send date.

14. Click **Finalize and send**.

15. Review the test invoice in your email for completion and accuracy.

## Set up a customer portal

Activate a link that you add to your website or share with your customers, allowing them to self-manage their payment details, invoices, and subscriptions. You can set up the customer portal in a few minutes, without writing code.

1. **Activate a customer portal link** 

   On the [customer portal configuration](https://dashboard.stripe.com/settings/billing/portal) page, click **Activate link** in the **Ways to get started** section.

2. **Configure the portal** 

   Go to the [customer portal configuration](https://dashboard.stripe.com/settings/billing/portal) page and select your configuration options. Learn more about [configuration options](https://docs.stripe.com/customer-management/configure-portal.md).

3. **Share the portal login link** 

   Add the link you activated to your site, or send it directly to your customers. They can log in to the portal with their email address. Stripe emails them a login link that opens their customer portal session.

   Set an email address for your customer using [contact_email](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-contact_email) with the Accounts v2 API, or [email](https://docs.stripe.com/api/customers/object.md#customer_object-email) with the Customers v1 API. If multiple customers have the same email address, Stripe selects the most recently created customer that has both that email and an active subscription.

   For security purposes:

   - Customers can’t update their email address through this link.
   - If a customer doesn’t receive a login link email after entering their email address, make sure their email address matches the email address of an existing customer. To check, enter the email address in the search bar of the [Dashboard](https://dashboard.stripe.com/).

To learn how to customize the portal, see [Activate the no-code customer portal](https://docs.stripe.com/customer-management/activate-no-code-customer-portal.md).

## Update a sent invoice

Modify the sent test invoice to replicate responding to a customer request. For example, your customer sends you an email requesting you to add a purchase order (PO) number to the invoice.

1. Open the [Invoices](https://dashboard.stripe.com/invoices) page in the Dashboard.

2. Click the applicable invoice.

3. On the invoice details page, click **Edit invoice**.

4. Under **Additional options**, select **Custom fields**.

   - Field name: enter “PO number”.
   - Field value: Enter a test number “12345”.

5. Preview the changes, and click **Review invoice**.

6. Select **Notify customer that this invoice was updated**.

7. Click **Finalize and send**.

## Configure payment collection settings

Learn how to add payment methods, send reminders, and enable bank debit payment retries.

### Add payment methods

In the Dashboard, on the [Payment methods](https://dashboard.stripe.com/settings/payment_methods) page, enable the payment methods you want to accept from your customers. By default, Stripe Checkout and Payment Element use [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md).

This means Stripe handles the logic for dynamically displaying the most relevant eligible payment methods to each customer to maximize conversion. Stripe only shows customers the payment methods they’re eligible to use, based on factors such as [product support](https://docs.stripe.com/invoicing/payment-methods.md) and the customer’s [location](https://docs.stripe.com/payments/payment-methods/payment-method-support.md#country-currency-support).

### Send reminders

Send reminders to a customer if a one-off invoice hasn’t been paid.

1. Go to [Invoicing settings](https://dashboard.stripe.com/settings/billing/invoices/general), and under **Advanced invoicing features**, select **Send reminders**.
2. Select when to send the reminder (for example, 7 days after it was due)
3. Click **Save**.

### Enable Direct Debit retries

You can enable Direct Debit retries to have Stripe automatically retry failed Direct Debit payments caused by insufficient funds. For supported payment methods and configuration, see [Automate payment retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#direct-debit-retries).

To enable ACH Direct Debit retries:

1. Go to [Invoicing settings](https://dashboard.stripe.com/settings/billing/invoices/general), and under **Advanced invoicing features**, select **Enable ACH Direct Debit retries**.
2. Click **Save**.

### Enable customers to schedule payments (US only)

Customers can schedule payments for a future date through the [hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md). If your customer schedules their payment, the invoice appears on the [Invoices](https://dashboard.stripe.com/test/invoices) page under **Scheduled**. A badge also appears next to the invoice that indicates the invoice’s scheduled status. Hovering over the badge tells you the invoice’s scheduled and estimated delivery dates.

To enable scheduled payments for all invoices in the Dashboard, including those that are outstanding:

1. Go to [Invoicing settings](https://dashboard.stripe.com/settings/billing/invoices/general), and next to **Default payment terms**, select **Allow customer to schedule a payment**.
2. Click **Save**.

## Monitor your invoices

Monitor your invoices on the [Invoices](https://dashboard.stripe.com/invoices) page in the Dashboard to:

- Track invoice status (open, paid, past due, and so on)
- Filter invoices
- Export invoices as CSV files
- View detailed information by clicking on a specific invoice
- Perform actions such as downloading PDFs, duplicating invoices, or viewing customer details

For more comprehensive monitoring, use the [Accounts receivable aging report](https://docs.stripe.com/revenue-recognition/reports/accounts-receivable-aging.md) to track outstanding invoices grouped by age ranges.

## Go live

1. In the Dashboard, open your [Account settings](https://dashboard.stripe.com/account/onboarding).
2. Enter your business type, tax details, business details, personal verification information, and customer-facing information (for example, a statement descriptor).
3. Add bank details to confirm where to pay out your money.
4. Set up two-step authentication to secure your account.
5. You can optionally add automatic tax collection or revenue-based climate donations.
6. Review the information you entered, and click **Agree and submit**.
7. After you activate your profile, Stripe updates you from sandbox mode to live mode.

Learn more about [setting up your Stripe account](https://docs.stripe.com/get-started/account/set-up.md).

## Next steps

After setting up your integration, we recommend you implement the following features:

- [Accept partial payments for invoices](https://docs.stripe.com/invoicing/partial-payments.md). For larger invoices, you can accept multiple, smaller payments.
- [Enable automatic collection](https://docs.stripe.com/invoicing/automatic-collection.md). Use Stripe’s revenue recovery features for one-off invoices to help collect payments that might’ve failed.
- [Enable automatic charging](https://docs.stripe.com/invoicing/automatic-charging.md). Stripe can automatically attempt to pay an invoice if the customer has a saved payment method.
