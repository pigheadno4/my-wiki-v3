<!-- Source URL: https://docs.metronome.com/api-reference/pagination.md -->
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

# API Pagination

Calling any list method that returns multiple results, such as `/customers`, may require pagination: multiple calls to fetch all the results. Metronome provides two URL parameters on most list endpoints for this purpose:

* `limit` customizes how many results are returned per page
* `next_page` specifies the cursor to use as a starting point to fetch the next set of results

When a returned response contains a `next_page` value, more records exist than were returned. Include that `next_page` value in a subsequent query to fetch the next set of results. To fetch every result, repeat this process until `next_page` is null.

```bash theme={null}
GET /v1/customers?limit=10
```

```json theme={null}
{
  "data": [
    {
      "id": 1
    },
    {
      "id": 2
    },
    // ...
  ]
  // The next_page cursor that can be passed in the URL
  // to get the next set of results.
  "next_page": "0c34b75b47491b73db66d46737d9a87"
}
```

Given the above response, you can provide the `next_page` cursor with the next request.

```bash theme={null}
GET /v1/customers?limit=10&next_page=0c34b75b47491b73db66d46737d9a87
```

```json theme={null}
{
  "data": [
    {
      "id": 3
    }
  ],
  // If no next_page value is returned, this is the last page of results.
  "next_page": null
}
```

> [!TIP]
>
> **BEST PRACTICES FOR LIMIT**
>
> To make a quick API call to inspect the response format, set `limit=1`. To load many results with as few API calls as possible, set `limit=50`. For performance reasons, `limit` is capped at `100`.

## Pagination in the request body

Some `POST` list endpoints read `limit` and `next_page` from the JSON request body instead of the URL. These include:

* [`POST /v1/contracts/customerBalances/list`](https://docs.metronome.com/api-reference/credits-and-commits/list-balances)
* [`POST /v1/contracts/customerCommits/list`](https://docs.metronome.com/api-reference/credits-and-commits/list-commits)
* [`POST /v1/contracts/customerCredits/list`](https://docs.metronome.com/api-reference/credits-and-commits/list-credits)

> [!WARNING]
>
> These endpoints ignore `limit` and `next_page` in the query string. They don't return an error. Instead, they return the first page again, so a loop that passes the cursor in the URL never advances. Other `POST` list endpoints, such as `/v1/contract-pricing/rate-cards/list`, `/v1/contract-pricing/products/list`, and `/v1/usage`, take these values as URL parameters.

Pass the `next_page` value from the previous response in the request body, alongside the endpoint's other fields. On these endpoints, `limit` is capped at `25`.

```bash theme={null}
curl -X POST https://api.metronome.com/v1/contracts/customerBalances/list \
  -H "Authorization: Bearer <TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "23f894af-c350-45df-bb3e-3b134e352109",
    "limit": 25,
    "next_page": "0c34b75b47491b73db66d46737d9a87"
  }'
```

As with other list endpoints, repeat the request with each new `next_page` value until the response returns `next_page: null`.
