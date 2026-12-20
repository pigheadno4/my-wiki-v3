<!-- Source URL: https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/google-cloud-storage -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Export data to Google Cloud Storage

Automate recurring data exports from Stripe to your Google Cloud Storage.

## Google Cloud Storage destination

Data pipeline can deliver all your Stripe data as Parquet files into your Google Cloud Storage (GCS) bucket. It includes a directory of files for each table, which is delivered and updated every 3 hours.
[Watch on YouTube](https://www.youtube.com/watch?v=bVDvH0KY_ag)
## Prerequisites

Before starting the integration, make sure you have access and permission to:

1. Create a Google Cloud Storage bucket.
2. Create a service account enabling Stripe to create objects in the provisioned bucket.
3. Access the Stripe Dashboard as an admin.

## Select Your Google Cloud Project

1. Go to the&nbsp;[Google Cloud Console](https://console.cloud.google.com/).
2. Select the project that you want to send your Stripe data to.

## Create a new Service Account and generate a JSON key

1. On the&nbsp;[Service Accounts](https://console.cloud.google.com/iam-admin/serviceaccounts)&nbsp;page, make sure you’re in the correct Google Cloud Project.
2. Click **+ CREATE SERVICE ACCOUNT**.
3. Enter a name for the service account, for example,&nbsp;“<name>-stripe-data-pipeline.”
4. Add a description—for example, “This role gives Stripe access to upload data files to our bucket.”
5. Click&nbsp;**CREATE AND CONTINUE**.
6. In the **Select a Role** dropdown, add three roles:&nbsp;`Storage Object User`,&nbsp;`Storage Object Creator`, and&nbsp;`Storage Insights Collector Service`.
7. Click&nbsp;**DONE**.
8. For your new&nbsp;[Service Account](https://console.cloud.google.com/iam-admin/serviceaccounts), click&nbsp;**Manage keys**&nbsp;in the&nbsp;**Actions**&nbsp;menu.
9. Click&nbsp;**ADD KEY ▾**&nbsp;and select&nbsp;**Create new key**.
10. Choose&nbsp;**Key type JSON**&nbsp;and click&nbsp;**CREATE**. The JSON file downloads to your device.

## Create a New Bucket

1. Make sure you’re in the correct Google Cloud project by navigating to **Cloud Storage** > **Buckets** in the [Google Cloud console](https://console.cloud.google.com/storage/browser).
2. Click **+ CREATE**.
3. In the&nbsp;**Name**&nbsp;field, include “stripe,” such as&nbsp;“<name>-stripe-data.”
4. For the&nbsp;**Location type**, select&nbsp;**Multi-Regional US**.
5. For the&nbsp;**Storage class**, select&nbsp;**Set a default class - Standard**.
6. For the&nbsp;**Access Control**, choose&nbsp;**Prevent public access**&nbsp;with&nbsp;**Uniform**&nbsp;access control.
7. Click **CREATE**&nbsp;button to create the bucket.
8. Select the&nbsp;**PERMISSIONS**&nbsp;tab for your newly created bucket.
9. Under&nbsp;**Permissions**&nbsp;in the&nbsp;**VIEW BY PRINCIPAL**&nbsp;tab, select the box next to the Service Account you created in the previous step.

> Setting a retention policy on your bucket might cause the data exports to fail, because it restricts the ability to delete or override files in the bucket.

## Optional: Generate encryption keys

Stripe offers the ability to encrypt data transfers from Stripe to your storage bucket using PGP encryption with a customer-owned key. This provides an additional layer of protection, ensuring your data remains secure in transit and at rest.

While you can disable PGP encryption, doing so increases the risk of data exposure if you misconfigure something or if unauthorized parties access your bucket. Keeping encryption enabled ensures your data has the highest level of protection.

1. Open the command line interface (terminal).
2. Execute the command&nbsp;`gpg --full-generate-key`&nbsp;to create a key pair.
3. When prompted, select your preferred type, size, and expiration of the key. We suggest:
   - **Kind**: (1) RSA and RSA (default)
   - **Bit Length**: 4096
   - **Key is valid for**: 0 (doesn’t expire)
4. Confirm this is correct by typing&nbsp;**y**&nbsp;and pressing **Enter**.
5. Find your account ID (`acct_1234`) at Settings > Business > Account Details and enter it as the real name. Leave the email and comments blank.
6. Type “O” and click **Enter** to confirm.
7. At the passphrase prompt, *don’t enter one*. Instead, press **Enter** and select “Yes, protection isn’t needed.” Repeat this step to confirm your choice.
8. In the output in your command line interface (terminal), locate the key you just generated and note the key ID (the long hexadecimal string at the end of the `pub` line).
9. To export the public key, enter the command `gpg --output acct_1234.key --armor --export your-key-id`, replacing `your-key-id` with the hexadecimal key ID you found in the previous step.
10. The public key file (acct_1234.key) is now saved in the current directory.

> Stripe encrypts your data with a key you provide, and you decrypt in Google Cloud Storage.

## Establishing your Google Cloud Storage connection

1. Visit the&nbsp;[Data Pipeline Dashboard](https://dashboard.stripe.com/settings/stripe-data-pipeline).
2. Click **Get started**.
3. Select the Google Cloud Storage logo and click&nbsp;**Continue ->**. This step generates a bucket name.
4. Enter the bucket name generated in the previous step.
5. Upload your Service Account `.json` file generated earlier.
6. Select your data encryption option. If you chose to use a customer managed key, upload your public key.
7. Click the&nbsp;**Next**&nbsp;button. Clicking this button sends test data to the bucket you provided, but not production data.
8. When you confirm test data delivery, go to your [Cloud Storage bucket](https://console.cloud.google.com/storage/browser).
9. Open the bucket, go to the&nbsp;**penny\_test**&nbsp;directory, and open the&nbsp;**acct\_** or **org\_**&nbsp;prefixed sub-directory to locate the delivered&nbsp;`account_validation.csv`&nbsp;test file.
10. Click the&nbsp;**account\_validation.csv**&nbsp;file.
11. Click&nbsp;**DOWNLOAD**.
12. Click the&nbsp;**Upload the test value file**&nbsp;and upload the downloaded&nbsp;`account_validation.csv`.
13. Click&nbsp;**Confirm value**.
14. When you confirm the test value, click&nbsp;**Subscribe**. This subscribes you to the product and schedules the initial full load of data for delivery to your Google Cloud Storage bucket, a process that can take 6-12 hours.

\*Google Cloud Storage is a trademark of Google LLC.
