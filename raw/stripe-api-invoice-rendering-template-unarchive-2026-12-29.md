<!-- Source URL: https://docs.stripe.com/api/invoice-rendering-template/unarchive -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Unarchive an invoice rendering template

Unarchive an invoice rendering template so it can be used on new Stripe objects again.

## Request

```curl
curl -X POST https://api.stripe.com/v1/invoice_rendering_templates/inrtem_abc/unarchive \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "inrtem_abc",
  "object": "invoice_rendering_template",
  "nickname": "My Invoice Template",
  "status": "active",
  "version": 1,
  "created": 1678942624,
  "livemode": false
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

The updated template object is returned if successful. Otherwise, this call raises [an error](https://docs.stripe.com/api/invoice-rendering-template/unarchive.md#errors).
