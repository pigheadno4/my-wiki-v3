<!-- Source URL: https://docs.stripe.com/js/embedded_checkout/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Create an embedded Checkout instance

`stripe.createEmbeddedCheckoutPage(options: object)`

This method creates an embedded Checkout instance.

- `options`
  Embedded Checkout create options.
    - `fetchClientSecret`
      A callback function `fetchClientSecret() => Promise<string>` that resolves with the [client secret](https://docs.stripe.com/api/checkout/sessions/object.md#checkout_session_object-client_secret) for the [Checkout Session](https://docs.stripe.com/api/checkout/sessions/object.md).

Required unless you pass `clientSecret`. Pass only one of `fetchClientSecret` or `clientSecret`.
    - `clientSecret (deprecated)`
      _This param has been deprecated in favor of the `fetchClientSecret` param, which offers a faster loading experience._

The [client secret](https://docs.stripe.com/api/checkout/sessions/object.md#checkout_session_object-client_secret) for the [Checkout Session](https://docs.stripe.com/api/checkout/sessions/object.md).

Pass this instead of `fetchClientSecret`, not in addition to it.
    - `onComplete`
      An optional callback function `onComplete() => void` that is called on completion for Checkout Sessions with `redirect_on_completion` set to `if_required` or `never`.

### Example

```title
Create embedded Checkout instance
```
