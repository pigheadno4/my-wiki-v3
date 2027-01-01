<!-- Source URL: https://docs.stripe.com/js/embedded_checkout -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Checkout

[Checkout](https://docs.stripe.com/payments/checkout.md) is a low-code payment integration
that creates a customizable payment form so you can quickly collect
payments on desktop and mobile devices.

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

## Mount embedded Checkout

`checkout.mount(domElement: string | DOM element)`

The `checkout.mount` method attaches Checkout to the DOM.
`checkout.mount` accepts either a CSS Selector (e.g., `'#checkout'`) or a DOM element.

You need to create a container DOM element to mount Checkout.

- `domElement`
  The CSS selector or DOM element where Checkout will be mounted.

### Example

```title
Mount embedded Checkout
```

## Unmount embedded Checkout

`checkout.unmount()`

Unmounts Checkout from the DOM. Call `checkout.mount` to reattach it to the DOM.

### Example

```title
Unmount embedded Checkout
```

## Destroy embedded Checkout

`checkout.destroy()`

Removes Checkout from the DOM and destroys it. Once destroyed, an embedded
Checkout instance cannot be reattached to the DOM.

Call `stripe.createEmbeddedCheckoutPage` to create a new embedded Checkout instance
after unmounting the previous instance from the DOM.

### Example

```title
Destroy embedded Checkout
```
