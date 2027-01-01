<!-- Source URL: https://docs.stripe.com/use-stripe-apps/netsuite/migration/get-started -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate from SuiteSync to the Stripe Connector for NetSuite

Configure the Stripe Connector for NetSuite app with your SuiteSync settings.

Migrate from SuiteSync to [the Stripe Connector for NetSuite app](https://marketplace.stripe.com/apps/netsuite-connector) before April 13, 2027. You need to complete your migration by this date to continue syncing data between Stripe and NetSuite or using payment links in NetSuite.

The migration is a re-implementation of your existing SuiteSync configuration in the similarly structured connector environment. Follow this guide to migrate a copy of your current configuration for this account. You’ll configure the Stripe Connector for NetSuite App settings in the Stripe Dashboard and related bundles in NetSuite. The migration process is self-serve for most users with available guidance from our team. Your internal team or third-party consultancy can perform the migration.

You can continue using SuiteSync until the live cutover, without impacting functionality. Our team will meet with you during the live cutover to verify the configuration and manage the timing of the cutover.

If you require additional assistance, contact us using the **Get migration support** button in the App. The Stripe Connector for NetSuite team can provide limited guidance and technical support for free. Alternatively, we can introduce you to the Stripe-approved implementation partner for the Connector to do the full migration for a fee.

### SuiteSync dashboard

The [SuiteSync dashboard](https://dashboard.suitesync.io/login) gives limited visibility into your current integration configuration. We provide a unique configuration guide for each Stripe account that uses SuiteSync, so you know how to configure the Connector App and related NetSuite bundles.

## Confirm and prepare your environments

Before you begin the connector installation, consider the following:

- These instructions show the live mode SuiteSync configuration for a specific Stripe account and assume that you’ll continue using this account with the connector in live mode. They don’t cover the SuiteSync configuration of the legacy test mode sandbox.
- If you have more than one Stripe account that uses SuiteSync, you must log into each account separately to access specific instructions to address a potentially unique configuration. Make sure you follow the account-specific instructions when performing the migration.

### Choose the test environment

Install the connector in a [Stripe sandbox](https://docs.stripe.com/sandboxes.md) copied from your live account. If your integration depends on the legacy test mode sandbox, you can use it instead. The following table compares the environments.

| Stripe environment | Stripe account ID format | Notes | NetSuite mode | NetSuite account ID format |
| --- | --- | --- | --- | --- |
| live mode | `acct_id` | The instructions show the SuiteSync configuration for this account. The legacy test mode sandbox uses the same account ID. | production | `123456` |
| General sandbox | `acct_id` | A unique ID. For migration testing, create the sandbox by copying your live mode account. You can create multiple general sandboxes for each live mode account. | Any sandbox | `123456_SB`, `123456_SB_1`, `123456_SB_2` |
| Legacy test mode sandbox, if available | `acct_id` | The same ID as the corresponding live mode account. If your account still has access to the legacy test mode sandbox, you can use it for migration testing. | Any sandbox | `123456_SB`, `123456_SB_1`, `123456_SB_2` |

> If you don’t have a NetSuite sandbox, contact us for help with connecting a Stripe sandbox to your NetSuite production environment for testing.

### Disable any pre-existing legacy test mode sandbox integration

If you use a Stripe sandbox, skip this section. SuiteSync doesn’t support general sandboxes, so it can’t conflict with the connector in that environment.

If you still use the legacy test mode sandbox, it might remain connected to a NetSuite sandbox from your original SuiteSync implementation or a later testing session.

Don’t run SuiteSync and the NetSuite Connector simultaneously in the same mode for the same Stripe account ID. This restriction applies to both legacy test mode sandboxes and live mode.

Before you enable the connector in a legacy test mode sandbox, sign in to the SuiteSync dashboard and confirm that no test integration is active for the Stripe account.

1. Go to the [SuiteSync dashboard](https://dashboard.suitesync.io/login).

2. Select the *test mode sandbox* (Every Stripe account includes the test mode sandbox. It shares some settings with live mode, has characteristics that differ from other sandboxes you create, but you can't delete it) > *(your name)* > **Connection Settings**.

   - If you see, “Invalid NetSuite Credentials” or “Real-time Integration Disabled,” this means the test integration is disconnected.
   - If you see, “The NetSuite connection is active. Stripe data is being pushed to NetSuite.” click **Disable Real-time Integration**.

3. After you disable SuiteSync in a legacy test mode sandbox, you can follow the instructions below to enable the Stripe Connector for NetSuite in that environment.

   If you need to keep the SuiteSync test integration active, create a Stripe sandbox by copying your live mode account. Connect it to the same or a different NetSuite sandbox.

### Configured components

Both SuiteSync and the Connector App have general settings and workflow-specific settings. They use native, prebuilt Connector App settings or bundle functionality. Your configuration guide provides instructions for these settings.

Stripe doesn’t have full visibility into four types of components for any integration. Our team can review these with you:

- Some native SuiteSync subfeatures that require in-depth analysis to detect usage per account.
- Native legacy bundles that you installed in NetSuite.
- Script templates from SuiteSync that you installed in NetSuite.
- Custom scripts or features built on top of SuiteSync functionality. This includes components built by a Stripe implementation partner, another third-party company, or your team.

These might apply to your specific integration. You can inspect the NetSuite production environment and the Stripe live mode environment in all cases to be certain. You’re responsible for maintaining script templates and custom scripts or features, or engaging a partner to maintain them.

The Connector’s endpoint metadata keys and functionalities are mostly unchanged, but we encourage you to test any components you have before the live cutover to make sure they still function as expected. The new connector bundles include changes to many field IDs for equivalent custom fields.

> You might use custom features to capture functionality that the Stripe Connector for NetSuite supports natively, but wasn’t supported by SuiteSync. This includes support for additional payment methods and advanced functionality for NetSuite auto pay and e-commerce integrations.

### SuiteSync and NetSuite connector bundles

The Connector App uses both new bundles and some bundles that SuiteSync also uses. We updated bundle names and descriptions from “SuiteSync” to “SCN” or “Stripe” before we released the Stripe Connector for NetSuite. This might cause some confusion. Make sure to distinguish the bundle IDs in the instructions our team provides from SuiteSync bundles that have similar names and functionalities. They’re different and SuiteSync-specific bundles won’t work with the Connector App’s updated features.

## Install the Connector App in a test environment

Use a [Stripe sandbox](https://docs.stripe.com/sandboxes.md) copied from the live account you plan to migrate. If you need the legacy test mode sandbox, open it instead.

1. Go to the Stripe Dashboard for your account.
2. From your live account in the Stripe Dashboard, click the account picker > **Switch to sandbox**.
3. Select **Create sandbox** > **Copy your account** to create the sandbox with your live account’s settings and capabilities. If you’re using the legacy test mode sandbox, select **Test mode** instead.

### Install the Connector App

Next, install the Connector App in the test environment you selected.

1. Go to the **Stripe App Marketplace** > [Stripe Connector for NetSuite page](https://marketplace.stripe.com/apps/netsuite-connector).

2. Click **Install app**, then select the sandbox to install in.

3. Confirm the permissions.

4. The app installs automatically on your selected account. Click the letter “S” (**S**) icon to open the side drawer view of the app.

5. Click **View App Settings** to continue setup.

6. On the setup page, start the in-app wizard to connect Stripe and NetSuite with token-based authentication.

7. Follow the wizard to complete the setup.

   > If you have multiple sandboxes, you must select the NetSuite sandbox account to connect to the Stripe test environment.

   When you create the access token, check the integration name in NetSuite.

   > If you previously configured SuiteSync in NetSuite, you might already have the Stripe Token Based Authentication bundle (ID 178262, previously called SuiteSync Token Based Authentication) installed. SuiteSync and the Stripe Connector for NetSuite both use this bundle. Even if you update the bundle to the latest version, the integration record keeps its original name. When you create the access token, select **SuiteSync** if it appears in the **Application name** field. Otherwise, select **Stripe Connector for NetSuite**. The Stripe Connector for NetSuite works correctly with the SuiteSync integration record, and in production environments your current SuiteSync tokens rely on it for continuity through the live cutover.

8. After successfully connecting the Stripe and NetSuite environments, you’ll see the App Settings page to configure the tabs.

## Follow your unique Configuration guide

Follow the unique configuration guide for each of your Stripe accounts that use SuiteSync.

1. Sign into your Stripe account that uses SuiteSync.
2. Open the [Configuration guide](https://docs.stripe.com/use-stripe-apps/netsuite/migration/configure-app.md) for account settings and instructions unique to your account.

## Optional: Schedule a call to receive a personalized migration guide

Our team can give you an overview of the migration process. We’ll cover:

- Your unique SuiteSync configuration for each Stripe account
- The migration process for the workflows you use
- Information about updated workflows and new functionality
- How to get started with the migration
- Any questions you have

### Get started with your migration

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/use-stripe-apps/netsuite/migration/get-started" \
  -d '{"email": "EMAIL", "preview": "scn_migration_preview"}'
```

## Test your Connector App settings

Follow the steps in the [Configuration guide](https://docs.stripe.com/use-stripe-apps/netsuite/migration/configure-app.md) to test the connector settings that you configured in your test environment, including Stripe record creation and syncing to NetSuite.

### Test custom features or scripts

You’re responsible for maintaining script templates and custom scripts or features, or engaging a partner to maintain them. This includes knowing the necessary workflows and testing procedures. Stripe has no visibility into any customizations because they’re typically built upstream or downstream of the connector in the integration flow.

## Cut over from SuiteSync to the connector in live mode

When you’re ready for the live cutover, contact us using the **Get migration support** button in the Connector App. Make sure you allow enough time before any cutover deadlines.

The Stripe Connector for NetSuite team will schedule a call with you to review the accuracy of your configuration and manage the timing of the live cutover.

## Optional: Request an extension

If you need more time to complete your migration, enter your email address. Our team will contact you.

### Request an extension

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/use-stripe-apps/netsuite/migration/get-started" \
  -d '{"email": "EMAIL", "preview": "suitesync_deprecation_preview"}'
```

## See also

- [SuiteSync migration FAQ](https://support.stripe.com/topics/stripe-connector-for-netsuite)
