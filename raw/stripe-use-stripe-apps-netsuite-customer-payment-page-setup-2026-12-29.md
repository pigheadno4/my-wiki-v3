<!-- Source URL: https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page-setup -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up the NetSuite Customer Payment Page

Learn how to configure the Customer Payment Page in the Stripe Connector for NetSuite (SCN).





> If you’re migrating from SuiteSync to the Stripe Connector for NetSuite, use the [migration instructions](https://docs.stripe.com/use-stripe-apps/netsuite/migration/customer-payment-page.md).

The NetSuite [Customer Payment Page](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md) supports global payment methods and ACH functionality, including [Stripe Financial Connections](https://docs.stripe.com/financial-connections.md).





## Obtain your Stripe account ID

Locate and note the Stripe account ID for each account you want to connect. If you’re setting up multiple subsidiaries, repeat the following steps for all accounts.

1. In the Stripe Dashboard, go to the [Business settings](https://dashboard.stripe.com/settings/account) page.
2. On the **Account details** tab, copy the `Account ID`. This value is case sensitive.

## Install and configure the Stripe Customer Payment Page bundle

1. In your NetSuite account, go to **Customization** > **SuiteBundler** > **Search & Install Bundles**.
2. Search for `497039` to find and install the `Stripe Customer Payment Page` bundle.
3. (Optional) To use the payment page with multiple NetSuite subsidiaries and Stripe accounts, you must also search for `218349` to find and install the `Stripe Subsidiary Account ID` bundle. After installation, this bundle applies a custom entity field named `Stripe Account ID` to each subsidiary, where you can hardcode the appropriate Stripe account ID.  
   > The SCN app also uses this bundle for the Invoice Payment Page and Sales Order Payment Page.

 

1. For customer records created before you installed the **Stripe Customer Payment Page** bundle, [run the GUID backfill](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page-setup.md#backfill-payment-page-guids) if their **Stripe Customer Payment Page GUID** field is blank. Verify the field before you update the payment page formula. New customer records receive GUIDs automatically.

2. After installing the `Stripe Customer Payment Page` bundle, go to **Customization** > **Lists, Records, & Fields** > **Entity Fields**.

3. Edit the `Stripe Customer Payment Page` field with the `custentity_customer_payment_page_link` ID.

4. On the `Validation & Defaulting` tab, update the `Default Value` field as follows:

   - For a single Stripe account using the Customer Payment Page, replace the `acct_REPLACE_ME` placeholder with the appropriate Stripe account ID, as shown below. Verify that the `test` or `live` values match the environment where you use this formula.

   ```sql
   'https://netsuite-connector.stripe.com/payment/
   acct_1M6zZFLzNi11nE9A // Your single Stripe account ID
   /test/customer/'||{id}||'/'||{custentity_customer_payment_page_guid} // Hardcode either 'test' or 'live' depending on the environment being used.
   ```

   - (Optional) For multiple Stripe accounts using the Customer Payment Page, replace the `acct_REPLACE_ME` placeholder with the dynamic Stripe account value `'||{subsidiary.custrecord_stripe_account_id}||'`, as shown below. Verify that the `test` or `live` values match the environment where you use this formula.

   ```sql
   'https://netsuite-connector.stripe.com/payment/
   '||{subsidiary.custrecord_stripe_account_id}||' // Use the dynamic Stripe account value, which pulls the appropriate Stripe account ID from the related subsidiary record.
   /test/customer/'||{id}||'/'||{custentity_customer_payment_page_guid} // Hardcode either 'test' or 'live' depending on the environment being used.
   ```

   The URL uses a globally unique identifier (GUID) from the **Stripe Customer Payment Page GUID** field (`custentity_customer_payment_page_guid`). For customer records created after you install the bundle, this field is populated automatically.

5. In the `Stripe Customer Payment Page` field settings, make sure to uncheck the **Store Value** checkbox (`false`) and configure the `Type` field to `Hyperlink`. After verifying the configuration, click **Save**.

6. On the customer forms that you want to use to collect payment, add the `Stripe Customer Payment Page` and the `Stripe Customer Payment Page GUID` entity fields.

7. (Optional) If you previously installed the `Stripe Subsidiary Account ID` bundle with ID `218349`, edit each subsidiary record that uses the Customer Payment Page, and add the Stripe account ID that corresponds to the subsidiary in the `Stripe Account ID` field.  

   > The SCN App also uses this bundle for the Invoice Payment Page and Sales Order Payment Page.





## Backfill payment page GUIDs

The **Stripe Customer Payment Page** bundle (`497039`) automatically fills the **Stripe Customer Payment Page GUID** field (`custentity_customer_payment_page_guid`) for new customer records. Use the separate **Stripe Payment Page GUID Backfill** bundle (`581482`) as a one-time setup step to populate blank GUIDs on customer records that existed before installation.

The script scans eligible records across your account. The backfill fills blank GUID fields on existing customers and eligible transactions, including invoices and sales orders. It doesn’t change existing GUIDs.

### Install the backfill bundle for the first time

If you haven’t installed the backfill bundle, install it in your NetSuite account.

1. In NetSuite, go to **Customization** > **SuiteBundler** > **Search & Install Bundles**.
2. Search for bundle ID `581482` and install **Stripe Payment Page GUID Backfill**.
3. At its scheduled start time, NetSuite queues the backfill. [Check the backfill results](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page-setup.md#check-the-backfill-results) to confirm it finished and verify your customer records.

### Update an older backfill bundle 

If you still need to populate GUIDs on older records and have an installed version of **Stripe Payment Page GUID Backfill** (`581482`) earlier than `2026.12.14`, update the existing bundle in place. The update automatically deploys the backfill script. If your installed version is that version or later, you don’t need to update for this change.

1. Go to **Customization** > **SuiteBundler** > **Search & Install Bundles** > **List**. From the action menu for **Stripe Payment Page GUID Backfill** (`581482`), select **Update** if an update is available. Review the preview, select **Update Bundle**, and wait for the update to finish.
2. [Find the script deployment](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page-setup.md#find-the-script-deployment), then [check the backfill results](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page-setup.md#check-the-backfill-results) to confirm it finished and verify your customer records.

### Find the script deployment

Open the deployment from the script record to view its settings and execution status.

1. Go to **Customization** > **Scripting** > **Scripts**. If needed, filter **Type** to **Scheduled**.
2. Select **View** for **Stripe Payment Page GUID Backfill SCH** to open the script record.
3. On the script record, select the **Deployments** tab and open the existing deployment. Use the tab on the script record, because the **Deployments** shortcut on the **Scripts** list opens a different list that might hide deployments with a status of **Not Scheduled**.

### Check the backfill results

Open the deployment’s **Status Page** to see its executions. The backfill might take multiple executions. A row marked **Complete** means that execution finished. Leave the deployment enabled for any remaining batches.

The script owner receives a summary email when the full backfill finishes, and the script clears **Deployed** so it stops scheduling new executions. Review the summary for records the script couldn’t update. Check that the customer records you want to use have a value in **Stripe Customer Payment Page GUID** before you configure or validate the payment page link.

## Turn on Customer Payment Page creation

1. Go to the SCN **App Settings** > **Payments** tab.
2. Under the **NetSuite Initiated Payments** section, turn on the **NetSuite customer payment pages** setting.
3. Click **Save** for that section.

## Validate the payment link

1. Create a NetSuite customer or use an existing one. Make sure the payment link appears in the `Stripe Customer Payment Page` field. The `Stripe Customer Payment Page GUID` field is hidden by default, and you can keep it hidden.
2. Validate the payment link’s structure by copying the URL and checking the following:
   - The correct Stripe account ID is present.

   - The correct mode is present: test or live.

   - The URL matches this structure: **/payment/acct\_id/test/customer/InternalId/RandomString**.

     For example: **https://netsuite-connector.stripe.com/payment/acct\_1NO668BmS92eSDlM/test/customer/732755/35A95C3035F7ECDFE063D61A000A917D**
3. Click the URL and verify the Checkout Session opens with the correct customer balance information.

## Configure optional settings

Follow these instructions to configure optional settings:

- Configure the [payment methods](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md#support-multiple-currencies-and-payment-methods) you want to support.
- Save payment methods for [future use](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md#save-payment-methods-for-future-use).
- Customize your [branding settings](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md#customize-the-payment-page).
- Add a [Pay Now button](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md#add-the-payment-page-to-your-communications) to your customer statement PDF files.
- Send [email receipts](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md#send-email-receipts-for-payments) for payments.





## See also

- [Customer Payment Page](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md)
- [Troubleshooting](https://docs.stripe.com/use-stripe-apps/netsuite/error-resolution.md)


