<!-- Source URL: https://docs.stripe.com/tax/third-party-apps -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use Avalara or Anrok to calculate tax

Calculate tax using third-party applications from the Stripe Apps Marketplace.

[Stripe Tax](https://docs.stripe.com/tax.md) offers an end-to-end tax compliance solution that lets you register, calculate, collect, report, and file tax on transactions from around the world. Businesses that want to use an alternative tax provider can integrate with them using a third-party tax app from the [Stripe Apps Marketplace](https://marketplace.stripe.com/).

## Install and use an app

You can install a third-party tax app from the Stripe Apps Marketplace listing. Alternatively, you can turn on the **Use automatic tax** toggle and select the app you want to use:

You can use only one tax provider per Stripe account. For example, you can’t use a third-party app such as Avalara for some transactions, countries, or supported Stripe products while using Stripe Tax for others. After you select a third-party app, it calculates tax for all automatic-tax transactions across supported Stripe products.

1. Go to the [integrations tab](https://dashboard.stripe.com/settings/tax/integrations) in your Tax settings and enable automatic tax.
2. After you enable automatic tax, go to the [advanced options tab](https://dashboard.stripe.com/settings/tax/advanced-options). The **Tax calculation** section shows which tax solution you’re currently using. Click **Manage** to see other options.
3. After you click **Manage**, you see which apps are installed and which apps are available to install. If your app is listed in the **Available for use** section, it’s already installed and you can skip this step. Otherwise, click **Install** and follow the installation instructions.
4. After the app is installed, it appears in the **Available for use** section. Click **Select** and follow the instructions for your app to appear in the **Tax calculation** section. After doing this, all new [subscriptions](https://docs.stripe.com/tax/subscriptions.md), [invoices](https://docs.stripe.com/tax/invoicing.md), and [payment links](https://docs.stripe.com/tax/payment-links.md) collect taxes automatically.
5. *(Optional)* To collect tax on existing subscriptions, invoices, or payment links, you need to update each to use automatic tax. You can review and update recurring subscriptions on the [migration page](https://dashboard.stripe.com/tax/migrations). Learn more about [updating existing subscriptions](https://docs.stripe.com/tax/subscriptions/update.md).

## Onboard with a third-party

> Stripe calls your third-party tax provider as needed to calculate tax. Your tax provider determines pricing and bills you directly. Stripe won’t charge you for tax while using a third-party tax provider. If you have any questions about billing, contact your provider.

If you’ve never used a third-party tax app, it might require additional onboarding, such as creating an account, choosing a subscription, or mapping tax codes to Stripe products. These steps vary depending on the app you use.

If you’re having any issues or have any questions related to tax calculation, contact your tax provider of choice as the first line of communication. You can also contact us using the form at [Stripe support](https://support.stripe.com).

## Uninstall an app

If you want to uninstall a third-party tax app, you can do so on the Dashboard.

1. Go to the [integrations tab](https://dashboard.stripe.com/settings/tax/integrations) in Tax settings and enable automatic tax.
2. After you enable automatic tax, go to the [advanced options tab](https://dashboard.stripe.com/settings/tax/advanced-options). In the **Tax calculation** section, click **Manage**.
3. Click the overflow menu (⋯) next to the app and then click **Uninstall app**. Follow the instructions.
4. You’ll see the new tax app in the **Available for use** section. Click **Select** and follow the instructions.

## Supported apps

| App | [Release phase](https://docs.stripe.com/release-phases.md) | Website | Resources |
| --- | --- | --- | --- |
| Anrok | GA | [www.anrok.com](https://www.anrok.com) | [Documentation](https://help-center.anrok.com/hc/en-us/articles/17604840278675-Integrate-Anrok-Stripe) |
| Avalara | GA | [www.avalara.com](https://www.avalara.com) | [Documentation](https://knowledge.avalara.com/bundle/ymp1659710033243_ymp1659710033243/page/ouw1691603393069.html) |

## Considerations

### Ensure the accuracy of your taxes

When you install a third-party tax app, the provider is responsible for making accurate tax calculations.

### Fees and billing

Your tax provider determines pricing and bills you for tax calculations. You can contact them with billing questions. If you’re migrating from a legacy third-party tax integration to the one in this guide, confirm with your tax provider what changes to pricing (if any) might apply as a result of you calculating tax on more supported Stripe products.

### Product tax codes and third-party apps

In Stripe Tax, product tax codes determine a product’s tax rate. If you use a third-party tax app to calculate taxes, you need to specify how your products in Stripe map to tax codes with the third-party. You typically do this in the third-party app and the process is specific to the third-party.

### Third-party tax app availability

If you’re calculating tax with a third-party, but it’s unavailable for some reason, Stripe won’t apply any tax to the transaction. Subscriptions, invoices, and checkout can still progress forward with zero tax. We’ll retry subscription cycling until the tax calculation succeeds.

### Supported products

> Third-party tax apps aren’t supported in Connect scenarios. To calculate tax with Connect, use [Stripe Tax for Connect](https://docs.stripe.com/tax/connect.md).

- [Subscriptions](https://docs.stripe.com/subscriptions.md)
- [Invoicing](https://docs.stripe.com/invoicing.md) including [credit notes](https://docs.stripe.com/invoicing/integration/programmatic-credit-notes.md), [previews](https://docs.stripe.com/invoicing/preview.md), and [refunds](https://docs.stripe.com/refunds.md)
- [Checkout](https://docs.stripe.com/payments/checkout.md) and [payment links](https://docs.stripe.com/payment-links.md)
- [Usage-based billing](https://docs.stripe.com/billing/subscriptions/usage-based.md)
- [Quotes](https://docs.stripe.com/quotes.md)

For a detailed comparison of supported integrations and features across all tax providers, see [Supported integrations and features](https://docs.stripe.com/tax/third-party-apps/supported-integrations.md).

### Automatic tax and third-party apps on past subscriptions

When you turn on automatic tax and select a third-party app to use, it applies on a go-forward basis. This means any previously created subscriptions, invoices, or payment links might not have automatic tax enabled. If tax isn’t enabled, you can update a given subscription, invoice, or payment link to calculate tax with the third-party app. To see which subscriptions have automatic tax turned off, use your Dashboard [migrations page](https://dashboard.stripe.com/tax/migrations).

### Rotate third-party license keys

If a third-party tax app allows you to rotate your license keys or credentials (for example, in case of a security incident), you must verify they support zero-downtime credential rotation. If they don’t, calculations running from Stripe to the third party tax app might fail until you deploy the new credentials. To avoid downtime, contact your tax provider for guidance.
