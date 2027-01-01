<!-- Source URL: https://docs.stripe.com/security/logs-and-alerts/get-started -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Get started

Configure an Amazon S3 or Google Cloud Storage log destination and confirm activity log delivery.

### Request private preview access

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/security/logs-and-alerts/get-started" \
  -d '{"email": "EMAIL", "preview": "security_logs_and_alerts"}'
```

Set up bucket permissions, configure a destination in the Dashboard, and inspect a delivered activity log file.

## Before you begin

You need:

- A Stripe account enabled for the private preview.
- Access to configure log destinations in the Stripe Dashboard.
- For Amazon S3, an AWS account where you can create or use a bucket and update its bucket policy, and the bucket owner’s 12-digit AWS account ID.
- For Google Cloud Storage (GCS), GCS preview access and a Google Cloud project where you can create or use a bucket and manage its access permissions. Record the project number that owns the bucket, not the project ID.
- Permission to read the delivered objects using your own cloud identity or ingestion system.

Choose the provider enabled for your account. If **Google Cloud Storage** isn’t available in the destination form, contact [security-product@stripe.com](mailto:security-product@stripe.com) to request access.

#### Amazon S3

Stripe uses a Stripe-owned AWS role, called the Stripe log-delivery role, with short-lived credentials to deliver logs. You don’t need to create an IAM role or provide AWS access keys to Stripe.

Before setting up your bucket, check your AWS account’s policies:

- For AWS accounts created after September 2026 outside an existing AWS Organization, use **Sign up for AWS (advanced)** instead of **Sign up for AWS (new)**. The new flow uses AWS-managed resource control policies (RCPs) that block Stripe from writing objects to your bucket. See [AWS sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html).
- If your AWS account belongs to an AWS Organization, check that its RCPs allow the Stripe AWS accounts to write to your bucket. If you need an exception, use the Stripe AWS account ID shown in the Dashboard destination creation form.

## Create or choose an S3 bucket

In the Amazon S3 console, create a dedicated **General purpose** bucket or choose an existing general purpose bucket for your activity logs. Don’t use a **Directory** bucket.

When creating a bucket:

- We recommend selecting **Account Regional namespace**.
- Keep **Block Public Access** enabled.
- Set **Object Ownership** to **Bucket owner enforced** so that your AWS account owns the delivered objects.

After configuring the bucket settings, click **Create bucket** in the Amazon S3 console. After creation, you can optionally configure retention and read access according to your organization’s policies.

Record the bucket name and the 12-digit AWS account ID of the account that owns it.

## Enter your destination details

After Stripe enables your account, select that account in the Dashboard and open **Settings**. Under **Product settings**, click **Security logs and alerts**. You can configure one destination per log type.

1. Click **Add destination**.
2. Confirm that **Log type** is **Activity logs** and **Destination type** is **Amazon S3**.
3. Optionally, choose a prefix, such as `stripe-logs/`, to separate Stripe activity logs from other objects in your bucket. Include it in the **S3 bucket URL**.
4. Enter the following information:

| Field | Value |
| --- | --- |
| **Destination name** | A descriptive name, such as `Production security logs`. |
| **S3 bucket URL** | Enter `s3://<bucket-name>`, replacing `<bucket-name>` with the bucket name you recorded. To use a prefix, enter `s3://<bucket-name>/<prefix>/` instead. |
| **AWS account ID** | The 12-digit ID of the AWS account that owns the bucket. |

For example, a bucket named `example-security-logs` with the prefix `stripe-logs/` has this S3 bucket URL:

```text
s3://example-security-logs/stripe-logs/
```

Keep the form open while you configure the bucket policy.

## Grant Stripe write access

Copy the policy from **Bucket policy** in the Stripe Dashboard destination form. The Dashboard fills in your bucket name and optional prefix from the destination details you entered.

In the Amazon S3 console, open your bucket’s **Permissions** and edit the bucket policy. Paste the copied policy. If a policy already exists, add the copied statements to its `Statement` array without replacing existing statements. Save the bucket policy.

Configure permissions separately for the people and systems that need to read your activity logs.

For customer-managed AWS Key Management Service (AWS KMS) encryption, the key policy must authorize the Stripe log-delivery role to use the key for delivery. The S3 bucket policy alone doesn’t grant KMS permissions. Have your AWS administrator confirm the key permissions before continuing.

#### Google Cloud Storage

Stripe delivers logs using a Stripe-owned service account with short-lived credentials. You don’t need to provide service account keys or configure workload identity federation in your Google Cloud project.

## Create or choose a GCS bucket

In the Google Cloud console, create a dedicated bucket or choose an existing bucket for your activity logs. Keep public access prevention enabled and use uniform bucket-level access. Configure retention and access for your own readers according to your organization’s policies.

Record the bucket name and the project number of the Google Cloud project that owns it. A project ID, such as `example-project`, isn’t a project number.

## Enter your GCS destination details

Select the enabled Stripe account in the Dashboard and open **Settings**. Under **Product settings**, click **Security logs and alerts**. You can configure one destination per log type.

1. Click **Add destination**.
2. Confirm that **Log type** is **Activity logs** and select **Google Cloud Storage** as the destination type.
3. Enter a descriptive **Destination name**, such as `Production security logs`.
4. Enter the **GCS bucket URL** as `gs://<bucket-name>` or `gs://<bucket-name>/<prefix>/`. For example, use `gs://example-security-logs/stripe-logs/`. Stripe preserves the prefix literally. Don’t percent-encode characters to represent a different object path.
5. Enter the bucket owner’s project number in **Expected GCP project number**, not the project ID.

Keep the form open while you configure bucket permissions.

## Grant Stripe bucket access

Use the exact Stripe delivery service account shown in the Dashboard destination form for the environment you’re configuring. Don’t substitute your own service account or select a different Stripe identity for a live environment or sandbox.

Grant that identity these two roles on the destination bucket, not across your project:

- **Storage Object Creator** (`roles/storage.objectCreator`) to create log objects.
- **Storage Bucket Viewer (Beta)** (`roles/storage.bucketViewer`) to read the bucket’s project number for ownership checks.

Stripe doesn’t need permission to read, list, or delete objects, or to administer the bucket. Configure read access separately for your people and ingestion systems.

If your organization’s domain-restricted sharing policy blocks the Stripe service account, ask your Google Cloud administrator for an exception limited to the required identity and destination bucket. Don’t disable the restriction across your organization or allow all external identities.

During delivery, Stripe compares the bucket’s project number with **Expected GCP project number**. Stripe caches successful checks. The metadata check and object creation aren’t atomic, so this check doesn’t guarantee that ownership can’t change between them.

## Create your destination

Return to the Dashboard and click **Create destination**. After Stripe saves the destination, the Dashboard returns to the log destination settings. Saving only stores configuration. It doesn’t verify bucket access, GCS ownership, or successful log delivery.

If you can’t save the destination, see [Resolve setup problems](https://docs.stripe.com/security/logs-and-alerts/get-started.md#resolve-setup-problems).

## Confirm delivery

After a supported activity occurs on your Stripe account, check the configured bucket and prefix for delivered files. See [Tracked action types](https://docs.stripe.com/activity-logs.md#tracked-action-types) to identify supported activity.

Activity log files use the same object path structure for both providers. Values in angle brackets are placeholders:

```text
s3://<bucket-name>/<prefix>/<account>/by-date/<date>/<timestamp>-<id>.jsonl.gz
gs://<bucket-name>/<prefix>/<account>/by-date/<date>/<timestamp>-<id>.jsonl.gz
```

Replace `<bucket-name>` and `<prefix>` with your bucket name and optional prefix. If you don’t use a prefix, omit `<prefix>/`. `<account>` is the source account identifier. `<date>` and `<timestamp>` reflect when Stripe published the activity log for delivery, in UTC. For example, `<date>` is `2026-01-15` and `<timestamp>` is `2026-01-15-14-30-05`. `<id>` identifies the file, not the activity log.

Download a file and decompress it with a gzip-compatible tool. Each JSONL record contains:

| Property | Description |
| --- | --- |
| `delivered` | The timestamp of the delivery attempt. |
| `data` | The activity log data. Properties with default values can be omitted. For example, `livemode` can be absent when its value is `false`. |
| `data.id` | The activity log ID. Use it to deduplicate records. |

For supported action types and links to the activity log schema, see [Activity logs](https://docs.stripe.com/activity-logs.md).

If you use a security information and event management (SIEM) system, also confirm that its ingestion process reads and parses the delivered files.

## Resolve setup problems 

If setup or delivery fails, use these checks to identify the problem:

| Problem | What to check |
| --- | --- |
| You can’t find the log destination settings. | Confirm that Stripe enabled the correct account and that you have access to configure destinations. Contact [security-product@stripe.com](mailto:security-product@stripe.com) if the settings remain unavailable. |
| You can’t save the destination. | Review the form errors. For S3, check the **S3 bucket URL** and 12-digit **AWS account ID**. For GCS, check the **GCS bucket URL** and **Expected GCP project number**. If you already have an activity log destination, edit it instead of creating another. |
| No activity log files appear. | Confirm that supported activity occurred after setup. Check the bucket name, prefix, and expected owner against your destination settings. |
| Files still don’t appear in S3 after checking the destination details. | Confirm that the bucket policy includes the statements from the Dashboard and allows writes to the configured prefix. Check applicable explicit `Deny` policies, including organizational resource control policies. |
| Files still don’t appear in GCS after checking the destination details. | Confirm that the exact Stripe service account shown in the form has **Storage Object Creator** and **Storage Bucket Viewer (Beta)** on the bucket. Check that the expected project number matches the bucket’s owning project and that organization policies permit the required access. |
| Files don’t appear in an S3 bucket with encryption requirements. | Check the bucket policy and any customer-managed KMS key policy. Stripe doesn’t send the `x-amz-server-side-encryption` header. A bucket policy that denies writes without that header prevents delivery. |

For help, email [security-product@stripe.com](mailto:security-product@stripe.com) with your Stripe account ID, destination name, and the error or delivery problem you see. Don’t include cloud credentials, service account keys, or log contents.
