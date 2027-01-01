<!-- Source URL: https://docs.metronome.com/api-reference/authentication.md -->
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

# API Authentication

Metronome’s API uses bearer tokens to authenticate requests. This page walks through how to create and manage tokens.

If you use Stripe, you can also [authenticate with a Stripe secret key](#authenticate-with-a-stripe-secret-key) instead of a Metronome API token.

## **Create a token**

API tokens can be created through the Metronome app.

1. Click on **Developer** in the navigation bar.
2. Click on **API tokens** in the horizontal navigation bar on the resulting page.
3. Click on the **+ Add** button.
4. Enter a descriptive name for the token and click **Create new token.**
5. Copy the token string to a secure location before clicking **Done.**

> [!WARNING]
>
> **SAVE YOUR TOKEN**
>
> Be sure to save the token you create. You cannot view the full token again.

Create as many tokens as is useful, providing descriptive names for each. The token's name is associated with API calls made using it, which can be helpful when tracking changes and requests in the Metronome's [audit logs](https://docs.metronome.com/guides/platform-configuration/audit-logs.md).

## Using tokens

When making API calls, provide the token using the `Authorization` header. If using the SDK, the SDK will look for the API key under the environment variable `METRONOME_BEARER_TOKEN` by default. See **SDK documentation** for more details.

```python Python theme={null}
from metronome import Metronome

client = Metronome(
  # Defaults to os.environ.get("METRONOME_BEARER_TOKEN") if omitted
  bearer_token="My bearer token",
)
```

```javascript Node theme={null}
import Metronome from "@metronome/sdk";

const client = new Metronome({
  // Defaults to os.environ.get("METRONOME_BEARER_TOKEN") if omitted
  bearerToken: "My bearer token",
});
```

```ruby Ruby theme={null}
require "bundler/setup"
require "metronome_sdk"

metronome = MetronomeSDK::Client.new(
    bearer_token: "My Bearer Token" # defaults to ENV["METRONOME_BEARER_TOKEN"]
)
```

```go Go theme={null}
package main

import (
  "context"
  "github.com/Metronome-Industries/metronome-go"
  "github.com/Metronome-Industries/metronome-go/option"
)

func main() {
  client := metronome.NewClient(
    option.WithBearerToken("My bearer token"), // defaults to os.LookupEnv("METRONOME_BEARER_TOKEN") if omitted
  )
}
```

If your token is valid, you’ll receive a JSON payload from the API—either data (if the endpoint returns records) or a 404 JSON error object if no resources are found.

If your token is invalid, you’ll receive a 401 or 403 error. See API status codes for more detail.

## Postman Setup

If you use Postman:

1. Import the [Metronome OpenAPI spec](https://api.metronome.com/v1/docs/openapi).
2. In the collection settings, set **Authorization** to **Bearer Token** and use `{{api_token}}` as the token.
3. Add `api_token` to your Postman environment variables.

See our [Postman guide](https://docs.metronome.com/api-reference/postman.md) for step-by-step instructions.

## Permissions

By default, Metronome API tokens will retain the same permissions as the user that created them. Metronome API tokens can also be limited in scope to reduce risk and follow the principle of least privilege. Metronome supports scoping by:

* Access level (e.g., read-only)
* Environment (e.g., sandbox only)
* Endpoint (e.g., only getCustomers)

To adjust permissions, contact us via the [Metronome support portal](https://app.metronome.com/support).

## Archiving tokens

Metronome enables archiving tokens that are no longer in use. To do this, simply hit the Trash icon next to the relevant token in the Metronome UI. This action cannot be undone.

> [!TIP]
>
> **BEST PRACTICES**
>
> Follow security best practices by removing unused tokens and regularly rotating tokens in use.

## Authenticate with a Stripe secret key

If you use Stripe, you can authenticate Metronome API requests with a Stripe secret key instead of a Metronome API token. The first request with a Stripe secret key creates a Metronome account connected to that Stripe account, so you don't need to sign up for Metronome separately. Metronome API tokens keep working.

> [!WARNING]
>
> **EXISTING METRONOME ACCOUNTS**
>
> If your company already has a Metronome account, contact us via the [Metronome support portal](https://app.metronome.com/support) before you use a Stripe secret key. Metronome doesn't connect existing accounts automatically.

### Supported Stripe keys

The Stripe key determines the Metronome environment:

| Stripe key | Description | Metronome environment | Access |
| :- | :- | :- | :- |
| `sk_test_...` | Secret key for a Stripe sandbox or Stripe test mode | Sandbox | Full API access |
| `sk_live_...` | Stripe live mode secret key | Production | Restricted until you go live |

Stripe [restricted API keys](https://docs.stripe.com/keys/restricted-api-keys) (`rk_test_...`, `rk_live_...`) aren't supported. A secret key has full access to your Stripe account, so store it in an environment variable or secrets manager, not in code. See Stripe's [best practices for managing secret keys](https://docs.stripe.com/keys-best-practices).

### Make a request

Pass the Stripe secret key in the `Authorization` header, the same way you pass a Metronome API token:

```bash theme={null}
curl https://api.metronome.com/v1/customers -H "Authorization: Bearer $STRIPE_SECRET_KEY"
```

If this is the first request for the Stripe account, Metronome creates the account and returns an empty list:

```json theme={null}
{"data": [], "next_page": null}
```

The rest of the API works the same as with a Metronome API token. To build your first invoice, follow the [API quickstart](https://docs.metronome.com/guides/get-started/api-quickstart.md).

### Production access

An account created with a Stripe key starts with production access disabled. With an `sk_live_...` key:

* Product requests like `POST /v1/ingest` will return a 403 until the account goes live.

To go live, open the [Metronome app in the Stripe Dashboard](https://dashboard.stripe.com/app/com.metronome.stripe) and follow the go-live flow. Production access can take up to 5 minutes to update after activation.
