<!-- Source URL: https://docs.stripe.com/disputes/evidence-library -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Manage your evidence library

Add your policy documents to the evidence library for dispute responses.

Evidence libraries let you upload your policy documents to a central location, where you can manage them and reuse the same files in multiple dispute responses. When you set up your library, Stripe uses AI to analyze the documents based on reason code, network requirements, and customer claims. [Smart Disputes](https://docs.stripe.com/disputes/smart-disputes.md) can automatically use these policy documents when relevant to help increase the strength of your dispute response.

## Document types 

You can add the following policy documents:

| Document type | Description |
| --- | --- |
| Checkout page (Recommended) | A screenshot that shows where the customer accepted your terms. Banks use this to verify your customer’s explicit consent. |
| Refund or return policy | Your refund terms, including refund eligibility and timeframes. |
| Cancellation policy | Your cancellation terms, including deadlines and refund eligibility. |
| Other policies | Any other policy that you want to include in dispute responses, such as a warranty or service agreement. |

## Upload policy documents 

Uploading a document adds it to your evidence library. If you replace a document, the evidence library updates with the new version. You can also remove documents that you no longer need.

### Add or edit documents 

To add or edit recommended documents and other policies, go to **Disputes** > [Evidence library](https://dashboard.stripe.com/disputes/evidence-library) in the Stripe Dashboard.

#### To add or edit a recommended document:

1. Under **Evidence**, select **Recommended**.
2. Click **Add** for the document type. To edit an existing document, open its overflow menu ⋯ and select **Edit**.
3. Provide the document:
   - For a refund or cancellation policy, select **Text only** and paste the policy into **Policy details**, or select **File upload** and upload a PDF, JPEG, or PNG.
   - For **Terms acceptance policy**, upload a screenshot showing where customers accept your terms during checkout.
4. Click **Add evidence** to add the document, or **Save changes** to save your edits.

#### To add or edit other policies:

1. Under **Evidence**, select **Other**.
2. Click **Add evidence**.
3. Upload PDF, JPEG, or PNG files, and enter a unique name for each. You can store up to 10 other policies.
4. Click **Add evidence** to save the files.

To edit an existing policy under **Other**, open its overflow menu ⋯ and select **Edit**. Update the **Evidence name** or replace the file, then click **Save changes**.

Each uploaded file must be no larger than 5 MB.

### Best practices 

When uploading your policy documents, consider the following best practices.

**Do**:

- Paste relevant excerpts from your terms into a single doc.
- Outline or underline text specific to the dispute type.

**Don’t**:

- Upload your entire terms of service.
- Provide links to your terms of service or other relevant content on separate drives or websites.

Learn more about [limiting the evidence file length](https://docs.stripe.com/disputes/best-practices.md#limit-file-length).
