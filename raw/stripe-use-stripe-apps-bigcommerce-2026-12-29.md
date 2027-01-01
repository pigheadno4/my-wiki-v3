<!-- Source URL: https://docs.stripe.com/use-stripe-apps/bigcommerce -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Tax for BigCommerce

Learn about the Stripe Tax app for BigCommerce.

Use the Stripe Tax app for BigCommerce to automatically [calculate and collect](https://docs.stripe.com/tax/calculating.md) sales tax, VAT, and GST in your [BigCommerce](https://www.bigcommerce.com/) store. You can keep your existing payment processor and payment settings when you configure Stripe Tax as a tax provider in BigCommerce.

## Pricing

The app uses the Stripe Tax plan you select in the Stripe Dashboard. See [Stripe Tax pricing](https://stripe.com/tax/pricing) to compare plans, and [Stripe Tax pricing details](https://support.stripe.com/questions/understanding-stripe-tax-pricing) for how Stripe measures Tax API usage, including calculations and recorded transactions.

An order with zero tax can still appear in your recorded transactions. The [location where a sale is taxable](https://docs.stripe.com/tax/calculating.md#tax-sourcing) can differ from the shipping destination. If you have no active registration in the applicable jurisdiction, Stripe Tax can [return zero tax](https://docs.stripe.com/tax/zero-tax.md).

## Install the Stripe Tax app

1. Verify that you or someone on your team is an [admin](https://docs.stripe.com/get-started/account/teams/roles.md) user. Only admin users can install the Stripe Tax app for BigCommerce.
2. Open the [Stripe Tax app](https://apps.bigcommerce.com/details/54205) in the BigCommerce marketplace, and click **Install** > **Confirm** to install the app.
3. Make sure you [set up your Stripe account](https://docs.stripe.com/get-started/account/set-up.md) to use Stripe Apps.
4. Within 10 minutes after installing the app, click **Connect Stripe**.
5. After you connect your Stripe account, you can configure your tax settings.

## Configure your Stripe Tax settings

Complete steps 1 to 4 in the [Stripe Tax setup guide](https://docs.stripe.com/tax/set-up.md). You can skip step 5 because you don’t need to enable tax in your Stripe integration or use the Stripe Tax API.

In the [Stripe Dashboard](https://dashboard.stripe.com):

1. Set your head office address.
2. Select your preset tax code.
3. Select whether or not prices include tax by default.
4. Add registrations.

To change the tax treatment of a product in a US city, county, or district, create a [tax customization](https://docs.stripe.com/tax/tax-customizations.md). Choose the jurisdiction, product tax code, and tax type. Customizations don’t create or change [tax registrations](https://docs.stripe.com/tax/registering.md).

## Configure your BigCommerce store to use the Stripe Tax app

Next, configure BigCommerce to set up Stripe Tax as a tax service:

1. In your BigCommerce dashboard, go to **Settings** > **Tax**.
2. Under **Configured tax services**, click **Edit** next to Stripe.
3. Click **Test Connection** to verify that your app is correctly installed.

## Set up the head office address

In your BigCommerce dashboard, go to **Settings** > **Shipping** > **Edit**. Set your shipping origin address, if you haven’t already.

You must update the head office address in the [Stripe Dashboard](https://dashboard.stripe.com/settings/tax) and the origin address in BigCommerce. These settings don’t sync automatically. Tax calculations through the Stripe Tax app for BigCommerce always use the BigCommerce origin address, while [tax monitoring](https://docs.stripe.com/tax/monitoring.md) and [tax registration](https://docs.stripe.com/tax/registering.md) availability use the Stripe head office address.

## Configure the countries to use Stripe Tax

In your BigCommerce dashboard, update **Provider targeting** to use Stripe Tax only in [supported countries](https://docs.stripe.com/tax/supported-countries.md) where you want to collect tax and are registered to do so.

Stripe Tax doesn’t calculate or report tax for unsupported jurisdictions. Configure tax handling for unsupported jurisdictions outside Stripe Tax [according to BigCommerce guidance](https://support.bigcommerce.com/s/article/Manual-Tax-Setup). Don’t use BigCommerce fallback tax as a substitute. See [Disable fallback tax in BigCommerce](https://docs.stripe.com/use-stripe-apps/bigcommerce.md#disable-fallback-tax) for the calculation and reporting risks.

## Set the provider options

BigCommerce only submits completed orders to Stripe Tax for reporting when you enable order data submission. With this setting off, Stripe Tax can still calculate tax, but BigCommerce doesn’t submit orders for recording as tax transactions.

If an enterprise resource planning (ERP) system already reports the same orders to Stripe Tax, leave this setting off to avoid reporting orders twice.

1. In BigCommerce, go to **Settings** > **Tax**. Under **Configured tax services**, click **Edit** next to Stripe.
2. Under **Provider Options**, select **Please submit my order data so that I can use solution tax reporting and returns features**.
3. Click **Save**.

If you rely on BigCommerce to submit orders you create with the [BigCommerce Orders V2 API](https://docs.bigcommerce.com/developer/api-reference/rest/admin/management/orders), you must also enable this setting. The setting doesn’t assign Stripe as the tax provider for those orders. If an order has no tax provider, BigCommerce doesn’t submit it to Stripe Tax.

Recorded orders appear on the [Transactions](https://dashboard.stripe.com/tax/transactions) page under **Tax** in the Stripe Dashboard. BigCommerce doesn’t automatically submit earlier orders when you enable the setting.

Stripe Tax can record an order even when the calculated tax is zero, including when you don’t have an active registration in the applicable jurisdiction.

By default, [tax obligation monitoring](https://docs.stripe.com/tax/monitoring.md) includes live orders that Stripe Tax records, regardless of the payment processor or tax amount. Keep **API transactions** enabled in your [Stripe Tax settings](https://dashboard.stripe.com/settings/tax/thresholds) to include these orders. Orders outside your [provider targeting](https://docs.stripe.com/use-stripe-apps/bigcommerce.md#configure-country-list) don’t reach Stripe Tax through the app. Each jurisdiction’s rules determine which sales count toward its threshold. Learn how to [configure tax threshold notifications](https://docs.stripe.com/tax/monitoring.md#configure-threshold-notifications).

## Optional: Set up tax codes

### Handling, gift, and fee codes

In your BigCommerce dashboard, under **Provider Options**, set the following [product tax codes](https://docs.stripe.com/tax/tax-codes.md):

- Handling code
- Gift wrapping code
- Fees code

You can’t use the shipping product tax code `txcd_92010001`.

### Shipping code

In your BigCommerce dashboard, under **Provider Options**, you can set the **Default shipping code**. We recommend leaving this value empty.

The only supported shipping product tax code is `txcd_92010001`, which is the default value.

### Default taxable code 

Stripe Tax uses the value that you configured in the Stripe Dashboard. We recommend leaving this field empty to prevent any syncing issues. If you provide a value for this field, the app doesn’t automatically sync the value with the corresponding setting in the Stripe Dashboard.

## Configure the tax treatment for your store

In your BigCommerce dashboard, go to **Settings** > **Tax** > **Store tax settings**. Click **Edit** and then set the **Prices entered with tax** to one of the following:

- **Yes, I will enter prices inclusive of tax**
- **No, I will enter prices exclusive of tax**

The value that you configure in the BigCommerce dashboard takes precedence over the value configured in the Stripe Dashboard. These values don’t sync automatically between Stripe and BigCommerce.

## Optional: Configure the tax code for each of your products

To assign a [product tax code](https://docs.stripe.com/tax/tax-codes.md) for each of your products, go to **Pricing** > **Show Advanced Pricing** > **Tax Provider Tax Code**. The product tax codes that you assign override the [default tax code](https://docs.stripe.com/use-stripe-apps/bigcommerce.md#bigcommerce-default-taxable-code).

## Optional: Configure the tax exemption status for your customers

To set a tax exemption for your customers, go to **Customers**. For each tax-exempt customer, click **Edit** and set the **Tax exempt code** to `customer_exempt`.

You don’t need to make any corresponding updates in the Stripe Dashboard.

## Optional: Handle tax for refunds, voids, and credits

The Stripe Tax app for BigCommerce supports various tax operations including refunds, voids, and credits through the BigCommerce tax interface.

### Full refunds

Initiate full refunds by following the guide for [processing refunds in BigCommerce](https://support.bigcommerce.com/s/article/Processing-Refunds). When you process a full refund through BigCommerce, the app automatically reduces your tax liability and updates tools such as the [tax obligations monitoring tool](https://docs.stripe.com/tax/monitoring.md#refunds-and-threshold-calculations). Refunds don’t refund the Stripe Tax fees, they only adjust the tax liability.

### Partial refunds

BigCommerce’s standard refund process allows you to specify a refund amount that is less than the original transaction amount. This process automatically adjusts the tax quote to update the tax liability according to the amount refunded.

### Voids and credits

The app also supports tax voids and credits through BigCommerce’s tax interface:

- **Voids** invalidate the entire tax quote and are typically used for order cancellations or unsettled refunds.
- **Credits** (adjust tax quote) replace the tax quote with updated calculations, used for partial refunds or order modifications.

You conduct all tax operations through the BigCommerce Dashboard, and these operations automatically reflect in Stripe Tax calculations.

## Optional: Disable fallback tax in BigCommerce

We recommend using Stripe Tax as your only tax provider. Using Stripe Tax with BigCommerce fallback tax rates can lead to the following challenges:

- **Inconsistent tax calculations**: When multiple tax providers are active, different orders might use different tax calculation methods, resulting in inconsistent tax amounts for similar transactions.
- **Tax reporting discrepancies**: If BigCommerce fallback tax calculates taxes when Stripe Tax is unavailable, those transactions don’t appear in your Stripe Tax reports, complicating tax compliance and filing.
- **Manual remediation required**: Orders that used fallback tax rates often have incorrect tax amounts, requiring manual adjustments or refunds.
- **Debugging**: When tax calculation issues occur, having multiple tax providers active makes it harder to diagnose which system calculated the tax and why the amount might be incorrect.

To ensure consistent tax calculations and accurate reporting, [disable fallback tax](https://support.bigcommerce.com/s/article/Automatic-Tax-Setup?language=en_US#fallback) completely. This prevents orders from completing in case of technical issues, instead of processing orders with incorrect tax amounts.

BigCommerce fallback tax applies when Stripe Tax is unavailable. Stripe Tax can still use a postal code to calculate tax when it can’t match a US street address, even when you disable BigCommerce fallback tax.

## How Stripe Tax uses shipping addresses

Collect complete shipping addresses to help Stripe Tax determine your customers’ locations. The address details Stripe Tax uses vary by country. For supported address formats and regional rules, see [Collect customer addresses](https://docs.stripe.com/tax/customer-locations.md).

In the US, a complete street address helps Stripe Tax distinguish cities, counties, and districts that share a postal code. If Stripe Tax can’t match a US street address, it can use the five-digit postal code to estimate the customer’s location.

## Test with Sandbox Mode  

Each BigCommerce store has one Stripe connection. Switching modes changes that store’s connection. A separate [BigCommerce sandbox](https://docs.bigcommerce.com/developer/docs/overview/sandboxes) or trial store has its own tax settings and Stripe connection.

### Use Sandbox Mode

1. In your BigCommerce dashboard, go to **Apps** > **My Apps** > **Stripe Tax**.
2. Toggle the **Sandbox Mode** switch to “On” and connect to your Stripe account.
3. Finish the app installation, connecting to your Stripe sandbox account.
4. Run test transactions to verify your setup.

> Sandbox Mode doesn’t process real transactions or apply tax calculations to actual orders. When you’re ready to calculate tax on real orders, click **Switch to live**.
> 
> [Tax obligation monitoring and threshold notifications](https://docs.stripe.com/tax/monitoring.md) are available only in live mode.

## Limitations

- The Stripe Tax app for BigCommerce is incompatible with third-party tax providers. You can’t use it on the same store alongside another tax provider. If your Stripe account is configured to use a third-party tax provider, the app returns an error. To use the Stripe Tax app for BigCommerce, remove any third-party tax provider from your Stripe account.
- You can’t update your Stripe connection directly. You must reinstall the app to link your BigCommerce Store to a new Stripe account.
- You can’t specify multiple shipping addresses for a single order. Create separate orders for each unique shipping address.
- We provide limited support for currencies with three or more decimals. We recommend converting prices to a [supported currency](https://docs.stripe.com/currencies.md).
- We classify Puerto Rico and the United States Minor Outlying Islands as US territories, not as standalone countries. To prevent missing tax calculations, disable them as shipping destinations in the [BigCommerce shipping settings](https://login.bigcommerce.com/deep-links/settings/shipping). Customers can select **United States** as the country and the corresponding territory as the state or province.

## Troubleshooting

To troubleshoot the Stripe Tax app for BigCommerce, add a product to the shopping cart, then start the checkout process.

If you don’t see a tax amount displayed, do the following:

- Verify that you installed and connected the Stripe Tax app correctly. Follow the installation steps again.

- Verify that the customer you added is in a market configured in the [Provider targeting tax setting](https://docs.stripe.com/use-stripe-apps/bigcommerce.md#configure-country-list).

- Verify that the customer’s address is correct. Check the [Dashboard logs](https://dashboard.stripe.com/workbench/logs?direction%5B0%5D=self&direction%5B1%5D=connect_in&method%5B0%5D=post&method%5B1%5D=delete&path=%2Fv1%2Ftax%2Fcalculations&source%5Bapi%5D=true&source%5Bdashboard%5D=true&success=false&filtered=true) for failed tax calculation requests.

- Verify that the customer’s address is located in one of the registered locations. Many businesses miss or skip this step.

- Verify your [tax registrations](https://dashboard.stripe.com/tax/registrations) in the Stripe Dashboard.

- Verify that the customer isn’t [tax-exempt](https://docs.stripe.com/use-stripe-apps/bigcommerce.md#configure-customer-tax-exemptions).

- Verify where you’re calculating tax. Some product tax codes might use the seller’s address instead of the shipping address for tax calculations. Check the [Dashboard logs](https://dashboard.stripe.com/logs?path=/v1/tax/calculations) to determine the exact location where your taxes are applied. We recommend that you select a product tax code with a description that closely matches your product. Incorrect tax calculations often occur when selecting a general product tax code instead of a specific one. For example, selecting **General - Services** when a more specific category applies can result in taxes calculated based on the seller’s location. Selecting the most accurate tax code ensures taxes are calculated correctly.

For more information about why Stripe Tax applies zero tax to some calculations, see [Zero tax amounts](https://docs.stripe.com/tax/zero-tax.md). If you’re still experiencing issues after following these troubleshooting steps, [contact us](mailto:stripe-tax-bigc-support@stripe.com).
