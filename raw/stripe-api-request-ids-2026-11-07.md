<!-- Source URL: https://docs.stripe.com/api/request_ids -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Request IDs

```sh
curl https://api.stripe.com/v1/customers \
  -u sk_test_...: \
  -D "-" \
  -X POST
```

Each API request has an associated request identifier. You can find this value in the response headers, under `Request-Id`. You can also find request identifiers in the URLs of individual request logs in your [Dashboard](https://dashboard.stripe.com/logs).

To expedite the resolution process, provide the request identifier when you contact us about a specific request.
