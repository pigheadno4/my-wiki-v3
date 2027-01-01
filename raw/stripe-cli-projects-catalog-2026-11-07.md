<!-- Source URL: https://docs.stripe.com/cli/projects/catalog -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## projects catalog

Browse the full service catalog, or inspect a specific provider's available services and plan tiers. Use this to discover service identifiers and plan names before running `stripe projects add`.

**Command:** `stripe projects catalog`

### Arguments

- `<provider>`
  Optional provider name to inspect. Omit to list all available providers.

### Examples

**List all available providers**

```sh
stripe projects catalog
```

**Inspect a provider's services and plans**

```sh
stripe projects catalog supabase
```

**Return the catalog as structured JSON**

```sh
stripe projects catalog supabase --json
```
