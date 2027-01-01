<!-- Source URL: https://docs.stripe.com/api/tax_reporting/forms/pdf -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Download tax form PDF

Download the PDF for a tax form.

## Request

```curl
curl https://files.stripe.com/v1/tax/forms/taxform_OgfAcTwxE30dDb/pdf \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

The PDF file for the tax form.
