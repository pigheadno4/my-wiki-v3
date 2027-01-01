<!-- Source URL: https://docs.metronome.com/guides/reporting-insights/data-export/destinations/staging-gcs.md -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.metronome.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.metronome.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Staging GCS

Some sources or destinations without built-in staging resources require a staging bucket to efficiently transfer data.

### Create a service account

1. In the GCP console, navigate to the **IAM & Admin** menu.
2. Click into the **Service Accounts** tab.
3. Click **Create service account** at the top of the menu.
4. In the first step, name the service account that will be used to transfer data into Cloud Storage and click **Create and Continue**. You may continue through the following steps without assigning any roles, and in the final step, click **Done**.

### Create staging bucket

1. Navigate to the **Cloud Storage** page.
2. Click **Create**.
3. Enter a **bucket name**, choose a **region**.
4. After choosing your preferences for the remaining steps, click **Create**. *(If presented with a warning, you may enforce public access prevention)*
5. On the **Bucket details** page for the bucket you created, select the **Permissions** tab, and click **Grant access**.
6. Grant access to the principal (Service Account) you created in **Step 1**, and assign the Roles: **Storage Object Creator** and **Storage Object Viewer**. Click **Save**.

![](https://storage.googleapis.com/prequel_docs/images/gcp-grant-staging-bucket-access.png)

### Generate HMAC key

An HMAC key is a type of credential and can be associated with a service account or a user account to access Google Cloud Storage.

1. Navigate to the **Cloud Storage** page.
2. Click into the **Settings** tab on the left side menu.
3. In the **Interoperability** tab, click the **Create a key for a Service Account** button.
4. Select the **Service Account** created in **Step 1**, and click **Create key**.

![](https://storage.googleapis.com/prequel_docs/images/gcp-create-staging-bucket-access-key.png)

1. Make a note of the **Access key** and **Secret**.

### You're done!

Use this configured GCS staging bucket during the connection of your preferred data source or destination.

**Note**: depending on the connection method, you may need to refer to the following field name mappings:

* **Bucket Access ID**: your HMAC Access Key.
* **Bucket Secret Key**: your HMAC Secret.
