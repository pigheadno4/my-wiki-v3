<!-- Source URL: https://docs.stripe.com/js/issuing/create_ephemeral_key_nonce -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Create an ephemeral key nonce

`stripe.createEphemeralKeyNonce(options: object)`

Use `stripe.createEphemeralKeyNonce` in the [Issuing Elements](https://docs.stripe.com/issuing/elements.md) flow to create an ephemeral key nonce. Refer to our [integration guide](https://docs.stripe.com/issuing/elements.md#web-api-integration) for more details.

- `options`
  Data to be sent with the request.
    - `issuingCard`
      The `id` of an existing [Issuing card](https://docs.stripe.com/api/issuing/cards/object.md). The nonce returned by this method can only be used to retrieve this Issuing card.

### Example

```title
Create ephemeral key nonce
```
