<!-- Source URL: https://docs.stripe.com/data/import-external-data/connectors/s3 -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Import data from Amazon S3

Automate recurring file imports from your Amazon S3 bucket to Stripe.

This guide explains how to import files from Amazon S3 into the Stripe Data Management Platform. By following these steps, you set up an automated job for importing data to keep your Stripe products up to date.

## Prerequisites 

Before starting the integration, make sure you have the following:

1. An active AWS account and S3 bucket with access to the relevant files.
2. Admin account access to the Stripe Dashboard.

## Log in to your AWS account

You need access to your AWS Management Console during the configuration process.

1. Sign in to the [AWS Management Console](https://console.aws.amazon.com/)

## Prepare your Files in Amazon S3

To validate your connection configuration, use well-formatted data in your S3 bucket. The configuration process shows you available files, and runs an initial sync when the connection is configured.

1. Visit your [Amazon S3 console](https://s3.console.aws.amazon.com/)
2. Make sure that your files are stored in a designated S3 bucket and organized according to your import preferences.
   - If you don’t currently have an S3 bucket, you can follow the [AWS guidelines for creating your first bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/creating-bucket.html).
   - Stripe has the following file requirements for successful retrieval:
     - Object keys must adhere to [S3 object key naming conventions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html), including S3’s limit of 1,024 UTF-8 bytes for the complete key.
     - Objects must be non-empty files no larger than 1 GB. Stripe skips zero-byte objects and folder markers.
     - Files must match the configured source data format. Poll-size and file-count limits can defer eligible files to a later sync.
3. Remember the bucket name and region because you need them for future steps.
4. Keep your AWS Console open to configure an IAM role in future steps.

### Supported file formats

- CSV
- TSV
- JSON
- JSONLINE

To request additional formats, [contact Stripe Support](https://support.stripe.com/).

## Set up the Amazon S3 connector

1. Sign in to the [Stripe Data Management Connector Dashboard](https://dashboard.stripe.com/data-management/connectors)
2. Click **+ Add connector** > **Amazon S3**.
3. Provide a unique connector name for this Connection. Consider using details about the data source, objects in the file, and product destination to create a strong unique name.
4. Provide your [AWS Account ID](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-identifiers.html#FindAccountId), and the bucket name and region that you recorded.
   - If you use folders to organize your files in your Amazon S3 bucket, you can also specify a folder within that bucket. Stripe only fetches data from that folder, not the entire bucket.
5. **Permission policy**: In your AWS IAM dashboard, navigate to [Policies > Create policy](https://console.aws.amazon.com/iam#/policies/create). Select **JSON**. Copy the permission policy code block provided in the Stripe Dashboard and replace the existing code, then select **Next**. Add a name, and then create the policy in AWS IAM.
6. **Trust policy**: In your AWS IAM dashboard, go to [Roles > Create role](https://console.aws.amazon.com/iam#/roles/create) and select **Custom trust policy**. Copy the trust policy code block provided in the Stripe Dashboard, then select **Next**.
7. **Role name**: On the **Add permissions** step, select the previously created permission policy, then select **Next** to proceed. Copy the role name provided in the Stripe Dashboard into the **Role name** field and create the role.
8. After successfully setting up a new connector, Stripe fetches all data from the Amazon S3 bucket that was modified in the last 90 days.
   - By default, Stripe fetches your data daily. More frequent intervals are available for some templates.
   - Only objects with a LastModified date later than the last sync are imported for recurring imports.
9. The next step in the setup wizard previews the files available in the connected Amazon S3 bucket and allows you to associate them with a data template.
   - The file preview validates that your credentials connect Stripe with the expected Amazon S3 bucket and folder.
   - The data template associates this connection with an expected file format for initial and recurring imports.
10. Click **Done** to create an Active Data Connection and initiate the initial Data Import.

## Maintaining your Amazon S3 connection

After your connection is established, Stripe fetches your data daily by default. More frequent intervals are available for some templates. To monitor the health of your connection, you can perform the following actions:

- Visit the [Stripe Data Management Connector dashboard](https://dashboard.stripe.com/data-management/connectors) for the status and last sync details of your established connections.
- Manage a single Connection by selecting a connector.
  - You can edit the connector name or data template, re-authenticate a broken connection, and delete a connection.
- Set up an automated job to regularly deliver new files to your S3 bucket.
- Limit the number of files in your bucket to below 50000 by setting the expiration time for your objects accordingly. The Amazon List Object API doesn’t allow filtering objects by LastModified, so Stripe must list all the contents of your bucket for each import.
- Only allow the associated IAM role access to data that you intend to import to Stripe.
