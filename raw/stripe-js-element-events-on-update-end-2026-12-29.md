<!-- Source URL: https://docs.stripe.com/js/element/events/on_update_end -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Update-end event

`elements.on(event: 'update-end', handler: function)`

Triggered when the call to `elements.update()` is complete.
If the update succeeds, the event object is empty. If the update fails, the event object contains an `error` property with Stripe error properties, including `type`, `message`, and `code` when available.

Existing Elements remain mounted when an update fails, but some options might already have changed.

- `event`
  The name of the event.
In this case, `update-end`.

- `handler`
  `handler(event) => void` is a **callback function** that you provide that will be called when the event is fired. The event object contains an `error` property if the update fails.

### Example

```title
Handle an Elements update-end event
```
