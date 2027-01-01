<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/elements-update-error-handling -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds error results to Elements updates

## What’s new

The `elements.update()` Promise resolves to an object with an optional [error](https://docs.stripe.com/js/elements_object/update) property for handled API and session-validation failures. The error contains standard Stripe error properties, including [type](https://docs.stripe.com/api/errors.md?api-version=2026-12-16.endive#errors-type), [message](https://docs.stripe.com/api/errors.md?api-version=2026-12-16.endive#errors-message), and [code](https://docs.stripe.com/api/errors.md?api-version=2026-12-16.endive#errors-code) when available. Successful updates resolve with an empty object. Promise results are available in Stripe.js `dahlia` and later.

The [update-end event](https://docs.stripe.com/js/element/events/on_update_end) also receives an object with the same optional `error` property. You can use the event to handle errors in earlier Stripe.js versions, where `elements.update()` returns `undefined`.

Invalid options can throw synchronously, and unexpected asynchronous failures can reject the Promise.

## Impact

Previously, these failures appeared only in the console. Inspect the resolved result’s `error` or `event.error` to display an error or keep payment submission disabled. Existing Elements remain mounted after a failure, but some options might already have changed. An error doesn’t guarantee that Stripe.js rolled back the requested options or that the displayed amount matches the requested amount. See [Error handling](https://docs.stripe.com/error-handling.md) for guidance on interpreting and responding to errors.

## Related changes

- [Adds BLIK support for deferred payments in the Payment Element](https://docs.stripe.com/changelog/endive/2026-12-16/blik-deferred-payments.md)
- [Adds phone number collection to the Address Element in Checkout Sessions](https://docs.stripe.com/changelog/endive/2026-12-16/add-address-element-phone-collection-to-checkout.md)
