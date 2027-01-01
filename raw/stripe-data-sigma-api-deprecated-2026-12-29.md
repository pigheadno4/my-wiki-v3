<!-- Source URL: https://docs.stripe.com/data/sigma-api-deprecated -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# [Deprecated] Use the Stripe Sigma API

Learn how to use the Stripe Sigma API to execute queries and extract and retrieve data.

The content on this page is deprecated and is superseded by:

- [Queries API](https://docs.stripe.com/data/api/queries.md)

> #### Deprecated
> 
> The Stripe Sigma API is closed to new users. For programmatic query execution, read [Run a SQL query](https://docs.stripe.com/data/api/queries.md).

The [Stripe Sigma API](https://docs.stripe.com/api/sigma/query_runs.md?api-version=preview) allows you to execute Stripe Sigma queries programmatically that are currently executable through the Stripe Sigma editor. It permits a wider range of use cases beyond the editor. For example, you can use the Stripe Sigma API to retrieve data and render it within a Jupyter notebook, retrieve data at internally scheduled time periods, and extract and transform data. Sign-up for access to the Stripe Sigma API by submitting your email address in the interest form below.

### Interested in getting early access to the Sigma API?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/data/sigma-api-deprecated" \
  -d '{"email": "EMAIL", "preview": "sigma_api_preview"}'
```
