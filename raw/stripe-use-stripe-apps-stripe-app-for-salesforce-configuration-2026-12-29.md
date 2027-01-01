<!-- Source URL: https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/configuration -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe app for Salesforce Platform Configuration

Learn about configuring Stripe app for Salesforce Platform

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect and Global Payouts, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

The Stripe app for Salesforce Platform can be configured in multiple ways depending on your integration requirements. You can build your own custom integration using Flows and Apex with Stripe actions and events, or implement a billing integration with existing out-of-the-box capabilities. These capabilities include the Salesforce data model with Stripe custom objects and dedicated synchronization to map Stripe billing data to Salesforce on create and update operations. Additionally, you can reuse or extend the subscription management template flows to build your automation workflows.

## Manage your account

The **Account Management** tab is where you connect and manage your Stripe accounts in Salesforce. After adding an account, you have two paths:

- Either subscribe to Stripe events from `All Webhook Events` to build flows or custom logic with Apex for *real-time* integrations with Stripe.
- Or proceed with setting up `Stripe Billing sync` by clicking into your account and navigating to the **More** tab. From there, you’ll also find the option to control how Stripe billing data flows into Salesforce.
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_billing_sync_setting_new.d7904464f94d18c60009b96a4ae5a43b.png)

## API Extension

Starting with version `2.4.0` and above, the library supports API Version (2025-04-30), upgrading from the previous version (2022-11-30).

If you’re installing the app for the first time in your instance, (2025-04-30) is automatically selected. If you’re upgrading from a previous version, you can review the latest versions of the extensions under the **Extensions** section of the app wizard, and install the newest API extension.

### Impact

Because these are two separate API extensions, you need to manually update the action and apex nodes where the older API versions are referenced in your integration.

This is how the API version extension impacts the setup:

> The 2025-04-30 version adds `performDMLSaveAfterCallouts` to address limitations with multiple API callouts. This flag controls whether the flow commits database saves (for example, creating `Sync_Log__c` records, upserting Stripe Billing objects) after all callouts are complete, preventing data loss or inconsistency when making multiple API calls in a single Salesforce flow.

| Salesforce Platform App Version | API Extension Version | Expected Impact |
| --- | --- | --- |
| Up to version `1.2.6` | 2022-11-30 | No impact |
| Version `2.4.0` onwards | 2022-11-30 | Limited to single API callout-based Salesforce flows |
| Version `2.4.0` onwards | 2025-04-30 | No impact |

## Billing Data Model

The Stripe Billing Data feature introduces a comprehensive Salesforce data model for Stripe’s billing objects. It lets merchants store and manage key subscription, invoice, payment, and product data directly within Salesforce. This includes custom object representations of the following Stripe objects:

|  |
| Charges | Coupons | Customers |
| Discounts | Invoices and Invoice Line Items | Payment Methods |
| Prices | Products | Subscriptions and Subscription Items |
| Subscription Phase | Subscription Phase Items | Subscription Schedules |

Beyond the data model, these custom objects are currently mapped to the following Salesforce objects by default. You can extend or modify these mappings based on your specific use case:

The following Salesforces objects map to Stripe objects:

- `PricebookEntry` to `Price`
- `Account` to `Customer`
- `Contract` to `Subscription Schedule`
- `Contract` to `Subscription`
- `Order` to `Subscription Schedule`
- `Order` to `Subscription`

## Stripe Billing Sync

If you don’t want to build a custom integration using flows and Apex, use Stripe Billing Sync to automatically sync data from Stripe to Salesforce. It transfers the data and maps it to custom objects using the default Salesforce object mappings. There are two ways to sync, and at the account level you can enable only one at a time.

Real-time sync uses Stripe webhooks to update Salesforce with Stripe billing data immediately when objects are created, updated, or modified. To enable it:

1. Navigate to **Account Management**.
2. Select your Stripe account.
3. Go to **Stripe Billing Sync**.
4. Choose **Real Time** from the **Sync Type** dropdown.
5. Toggle the feature on.
6. Select whether to sync all objects by default or choose specific objects to monitor.
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_billing_enable_real_time_sync.249a6ca4f4404770b4f366b2ce83f798.png)

To make additional changes, click the **Update Sync** option to either unsubscribe from existing events or subscribe to new ones.
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_billing_update_real_time_sync.a7e7f5b224a309b9a6f66e323d69f37a.png)

Use Scheduled Recurring Sync to keep data up to date in Salesforce without exceeding API limits—unlike real-time, webhook-based syncing. It’s a global configuration that applies to all Stripe accounts linked to your Salesforce org.

To enable it:

1. In the app wizard, open the **Stripe Billing** app.
2. Configure **Sync Frequency** and **Sync Start Time**.
3. Save the global configuration.
4. Open the desired Stripe account and enable **Scheduled Recurring**.
5. After you enable it, you see **Next Run Time** under **Sync Type**.

> Always manage scheduled recurring sync in the app wizard under **Stripe Billing**. Don’t configure or change values in **Setup > Environments > Jobs > Scheduled Jobs**. The global configuration doesn’t let you choose specific objects—it syncs all objects or none.

In addition to the global Scheduled Recurring Sync configuration, configure **Metadata Mappings** and **Custom Field Mappings** to map Stripe metadata and custom field values to Salesforce objects. You must manually add the custom fields in your Salesforce org to see them under the **Stripe Object** you’re using.

1. In the **Metadata Mappings** section, click **Add Object**.
2. Choose the required **Stripe Object**, then map the **Salesforce Field** to the **Stripe Metadata key**.
3. For **Custom Field Mappings**, this option is currently available for **Stripe Invoice** only.

## Stripe Billing Data

The Stripe Billing Data in Salesforce provides a centralized place to view and manage your Stripe billing data. This primarily includes synced objects and Salesforce page layouts for Stripe objects based on the predefined object model. To get to this app use the app launcher and navigate to **Stripe Billing Data**.
![](https://b.stripecdn.com/docs-statics-srv/assets/sf_billing_data_app.50688b8b10ba38e049aa12f15bf090ef.png)

## Transaction Tracking

This feature prevents duplicate processing by flagging Salesforce-initiated Stripe transactions, ensuring that any resulting Stripe events are ignored during synchronization. You can view these transactions by navigating to **Stripe API Transactions** from the app launcher. There, you’ll see the idempotency key associated with the Stripe Account generating the events.

> When creating new flows or activating existing packaged flows, be sure to include the idempotency key so that duplicate transactions are prevented

## Work with Sandboxes and environment clones

When creating a Salesforce sandbox or copying production data, make sure the Stripe for Salesforce Platform omits select data from the clone. Don’t copy connections and configurations from production or other environments. Use sandbox templates that don’t include any `stripeGC` objects.

Configure the Stripe for Salesforce Platform independently on each Salesforce Org and run the setup process on each Salesforce Org.
![](https://b.stripecdn.com/docs-statics-srv/assets/SFU_Sandbox_Template.08e0c4b1d657a14b28d5874a67508b58.png)

## Remove data copied to a clone

When you copy data from the StripeGC objects to a new Salesforce Org, remove the data by running an `Anonymous Apex` script to delete it:

#### Java

```java
delete [SELECT Id FROM stripeGC__Setup_Data__c];
delete [SELECT Id FROM stripeGC__Stripe_Account__c];
delete [SELECT Id FROM stripeGC__Stripe_Event__c];
delete [SELECT Id FROM stripeGC__Stripe_Webhook_Endpoint__c];
delete [SELECT Id FROM stripeGC__Sync_Log__c];
```

## Recursion detection

Stripe’s Salesforce Platform has checks to prevent actions from getting stuck in a loop. A logical loop might happen when a set of resources constantly detects and responds to updates from another set. For example, suppose you have one flow that listens to Stripe’s `customer.updated` events and updates a Salesforce `Account`. Meanwhile, you have another flow that detects updates to the Salesforce `Account` and updates a Stripe customer. This setup leads to a recurring loop, which would continue indefinitely.

### Recursion detection configuration

You can include and exclude specific events from recursion detection. If you’re an admin, you can modify these events in your settings by configuring recursion detection.

The **Recursion Detection Configuration** can be accessed by following these steps:

1. Navigate to **Setup** > **Custom Code** > **Custom Metadata Types**.
2. Under **Recursion Detection Configuration**, click **Manage Records**.
3. Next to **Default**, click **Edit**.

Within this configuration, an admin can add either **Included Events** or **Excluded Events**.

## Configure record retention

To configure record and log cleanup, open **Record Retention** in the Salesforce app wizard. Use this section to configure settings that automatically remove `Stripe Event` and `Sync Log` records from your Salesforce org.
![](https://b.stripecdn.com/docs-statics-srv/assets/sfPlatform_record_retention.d24d5238868093ce3e17aeb5b9074c80.png)

## See also

- [Training](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/training.md)
- [Installation guide](https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/installation-guide.md)
