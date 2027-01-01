<!-- Source URL: https://docs.stripe.com/api/accounts/login_link/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a login link

Creates a login link for a connected account to access the Express Dashboard.

**You can only create login links for accounts that use the [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md) and are connected to your platform**.

## Request

```curl
curl -X POST https://api.stripe.com/v1/accounts/{{ACCOUNT_ID}}/login_links \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "object": "login_link",
  "created": 1686084879,
  "url": "https://connect.stripe.com/express/acct_1032D82eZvKYlo2C/F44eiGHh5sEV"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a login link object if the call succeeded.
