<!-- Source URL: https://docs.stripe.com/use-stripe-apps/shopify -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Tax for Shopify

Automatically import Shopify transactions into Stripe Tax for unified threshold monitoring, reporting, and filing.

Install the [Stripe Tax app](https://apps.shopify.com/stripe-tax) and connect your Shopify store to Stripe Tax to sync your Shopify transactions on a daily basis and get automatic updates.

Stripe Tax automatically handles:

- Assigning product tax codes based on Shopify categorization
- Calculating tax obligations
- Including Shopify sales in your consolidated reports and filings

You can use Stripe Tax to:

- [Monitor thresholds](https://docs.stripe.com/tax/monitoring.md) across Stripe and Shopify sales to know when to register in new jurisdictions
- Consolidate [reporting](https://docs.stripe.com/tax/reports.md) with Shopify transactions included in your Stripe Tax exports
- [File automatically](https://docs.stripe.com/tax/filing.md) using Stripe Tax with Shopify sales included in your returns

Stripe Tax supports full, line item, and manual refunds (with or without discounts), and preserves exemptions for Shopify customers. Refunds processed in Shopify sync automatically to Stripe Tax and appear in your reports. Any changes to an order (such as a change in customer address) sync automatically.

## Before you begin

Before you start using the Stripe Tax app, confirm that you have:

- A [Developer or Administrator role](https://docs.stripe.com/get-started/account/teams/roles.md) on your Stripe account.
- A complete and valid [business address](https://help.shopify.com/en/manual/intro-to-shopify/initial-setup/setup-business-settings#set-your-business-address) in Shopify representing the location your products are sold or shipped from. This determines which tax rules apply to your transactions.
  - In [Shopify admin](https://admin.shopify.com/settings/general), go to **Settings** > **General** > **Business details** to add or verify your business address.
- Stripe Tax [configured](https://docs.stripe.com/tax/set-up.md) with your primary office address and tax registrations. You must enroll with tax authorities in locations where you’re required to collect tax and you must add those registrations to Stripe and Shopify. Use the same locations and registration number in both platforms to avoid calculation errors.
  - In the [Stripe Dashboard](https://dashboard.stripe.com/settings/tax), go to **Settings** > **Tax** to add your primary office address.
  - In [Shopify admin](https://admin.shopify.com/settings/taxes), go to **Settings** > **Taxes and duties** > **Tax regions** to manage your tax locations and registrations.
  - In the [Stripe Dashboard](https://dashboard.stripe.com/tax/registrations), go to **Tax** > **Registrations** to verify that the same locations are active.

When you register in a new location, add the registration in Shopify and Stripe Tax. Registrations don’t sync automatically.

## Connect your Shopify store

You can connect multiple Shopify stores to a single Stripe account. Each store’s transactions sync independently and appear in your consolidated Stripe Tax reports.

To connect your Shopify store to Stripe Tax:

1. Go to the [Stripe Tax app](https://apps.shopify.com/stripe-tax) listing.
2. Install the app. You’re redirected to the Stripe Dashboard.
3. Confirm the connection or select **Switch account** to connect a different Stripe account.

Your transactions import within a few minutes. The date range of the initial import depends on when you connect your store:

- **January–March (Q1):** Transactions are imported from the start of the previous calendar year (for example, if you connect in February 2025, imports start from January 1, 2024).
- **April–December (Q2–Q4):** Transactions are imported from the start of the current calendar year (for example, if you connect in June 2025, imports start from January 1, 2025).

## Test before going live

Before connecting your live Stripe account, test the app in a general sandbox to verify that transactions import correctly. A general sandbox has its own account ID, and changes to its settings don’t affect your live account.

### Test in a sandbox 

1. In the Dashboard, select the **account picker** in the top left.
2. Select **Switch to sandbox**.
3. Select **Create sandbox**, enter a name (for example, “Tax Shopify Test”), and select **Copy your account** to start with your existing settings.
4. Select **Create sandbox**.
5. Configure Stripe Tax with your origin address and tax registrations. These settings aren’t copied automatically. Learn more about [sandbox settings](https://docs.stripe.com/sandboxes/dashboard/sandbox-settings.md).
6. Go to **Tax overview**, select **Shopify** in the **Import transactions** card, and connect your Shopify store using the [setup steps above](https://docs.stripe.com/use-stripe-apps/shopify.md#connect-your-shopify-store).
7. Allow transactions to import. Imports usually complete within a few minutes, but can take up to a few hours if your store has a large transaction volume (tens of thousands of orders).
8. Go to **Tax** > **Transactions** and verify your Shopify transactions appear correctly.
9. Go to **Tax** > **Locations**, select a location, then select **Export transactions** and verify your Shopify transactions are included in the [itemized export](https://docs.stripe.com/tax/reports.md#accessing-itemized-export-by-location).
10. Confirm refunds sync as expected.
11. Confirm orders from exempt customers are shown as exempt.
12. Switch out of the sandbox and connect your Shopify store to your live Stripe account.

Your account can have up to five sandboxes.

## View and manage your imported transactions

After connecting your Shopify store, you can view all imported transactions in the Dashboard:

1. Go to **Tax overview**.
2. In the **Import transactions** card, select **Shopify**.
3. Each store appears as a separate entry. Select a store to view its imported transactions.

## Override product tax codes

Stripe Tax assigns product tax codes based on Shopify’s product categorization. To override the default assignment for a product:

1. When you connect your Shopify store, a [metafield](https://help.shopify.com/en/manual/custom-data/metafields) called `stripe.product_tax_code` is created for all your products.
2. For the product you want to override, enter the full Stripe [tax code](https://docs.stripe.com/tax/tax-codes.md#all-tax-codes) as the value of that field.

When your transactions are imported, sales of that product use the tax code you assigned.

## Set customer tax exemptions

When a customer is marked as tax exempt in Shopify, their orders import as exempt in Stripe Tax. Stripe Tax handles the exemption automatically, so you don’t need to mark the customer as exempt separately.

To support filing compliance, provide additional tax ID details for exempt customers using [metafields](https://help.shopify.com/en/manual/custom-data/metafields). Connecting your Shopify store creates the following customer metafields:

- `stripe.tax_id`: The customer’s tax ID number (for example, `DE123456789`).
- `stripe.tax_id_type`: The [type of tax ID](https://docs.stripe.com/billing/customer/tax-ids.md) (for example, `eu_vat`).

Both fields are required. If you set one field, you must also set the other.

When Stripe imports your transactions, exempt customer orders include the tax ID details you assigned.

## Limitations

This integration has the following limitations:

- Reporting summaries for US states aren’t available for imported transactions. You must use the [itemized export](https://docs.stripe.com/tax/reports.md#itemized-exports) for reporting and filing.
- Orders with more than 100 line items aren’t supported.
- Add registrations in both Shopify and Stripe Tax. Registrations don’t sync automatically between the two platforms.
- Exempt customer lists from Shopify aren’t automatically synced into Stripe Tax, but any sales to those customers are marked as exempt. You don’t need to mark the customer as exempt in Stripe Tax separately.
- Orders created before March 1, 2025 can’t be imported into Stripe.
- If you edit an order in Shopify by decreasing the quantity on a line item or removing a line item entirely, the adjustment is added as a separate transaction in Stripe Tax at the time of your next sync. If you edit an order by adding or removing discounts, increasing quantities, or adding new line items, the original transaction is invalidated and a new one is created reflecting these changes.
