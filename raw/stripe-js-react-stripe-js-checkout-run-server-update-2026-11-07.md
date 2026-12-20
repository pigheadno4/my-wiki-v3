<!-- Source URL: https://docs.stripe.com/js/react_stripe_js/checkout/run_server_update -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Run server update

`runServerUpdate(userFunction: function)`

Use this method to wrap an async function that makes a request to your server to update the Checkout Session.

> `runServerUpdate` enforces a 20-second timeout for your update function. If your function doesn't resolve within 20 seconds, `runServerUpdate` returns an error. Wrap `runServerUpdate` calls in `try`/`catch` blocks to handle any errors.

- `userFunction`
  An async function to make a request to your server to update the Checkout Session.

### Example

```title
Run server update
```
