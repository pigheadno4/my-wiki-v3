<!-- Source URL: https://docs.stripe.com/connect/using-v2-account-sessions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use the Account Sessions v2 API

Provide Connect embedded components for v2 accounts.

Account sessions grant access to [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md). V2 account sessions build on the functionality available in v1.

Sign in to request access to the v2 Account Sessions API.

## Supported components and features 

For `Accounts` that represent connected accounts, the Account Sessions v2 API supports Connect embedded components based on the account’s configurations and each component’s prerequisites. If an `Account` has the `merchant` configuration, configure permissions using `scopes`, even if the `Account` has additional configurations.

The components you can enable depend on the account’s configurations, although you can’t enable individual component features like you do in the v1 API.

See [Supported embedded components](https://docs.stripe.com/connect/supported-embedded-components.md) for component behavior and product requirements.

## Create a v2 account session

Specify the account and enable its embedded components in the `components` parameter. For an account with the `merchant` configuration, use the top-level `scopes` parameter to configure permissions. When multiple enabled components use the same scope, its value applies across those components.

The response shows the resulting permissions under each component’s `scopes` property. Each component includes only the scopes it supports. The response doesn’t include a top-level `scopes` property.

### Sample request

The following example creates a session for an account with the `merchant` configuration using `POST /v2/core/account_sessions`.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "payments": {
            "enabled": true
        },
        "payouts": {
            "enabled": true
        }
    },
    "scopes": {
        "capture_payments": "disabled",
        "manage_payment_disputes": "enabled",
        "manage_refund_payments": "disabled",
        "manage_smart_disputes": "disabled",
        "manage_destination_on_behalf_of_charges": "disabled",
        "create_instant_payouts": "disabled",
        "disable_stripe_user_authentication": "disabled",
        "create_payout_schedule": "disabled",
        "manage_payout_methods": "disabled",
        "create_standard_payouts": "disabled"
    }
  }'
```

### Sample response

The response includes data for all components available in the API version, regardless of which ones you included in the request or enabled. For clarity, this example shows only the two enabled components. The actual response includes the other components, including disabled components.

```json
{
  "id": "{{ACCOUNT_SESSION_ID}}",
  "object": "v2.core.account_session",
  "account": "{{CONNECTED_ACCOUNT_ID}}",
  "client_secret": "{{ACCOUNT_SESSION_CLIENT_SECRET}}",
  "components": {
    "payments": {
      "enabled": true,
      "scopes": {
        "capture_payments": "disabled",
        "manage_payment_disputes": "enabled",
        "manage_refund_payments": "disabled",
        "manage_smart_disputes": "disabled",
        "manage_destination_on_behalf_of_charges": "disabled"
      }
    },
    "payouts": {
      "enabled": true,
      "scopes": {
        "create_instant_payouts": "disabled",
        "disable_stripe_user_authentication": "disabled",
        "create_payout_schedule": "disabled",
        "manage_payout_methods": "disabled",
        "create_standard_payouts": "disabled"
      }
    }
  },
  "created": "2026-10-14T12:00:00.000Z",
  "expires_at": "2026-10-14T12:02:00.000Z",
  "livemode": false
}
```

Don’t log the `client_secret` or expose it to anyone other than the intended user.

## Map v2 scopes to v1 features 

The following table maps component-level features in v1 account sessions to the top-level scopes in v2 account sessions that enable the same functionality. In a v2 request, scopes exist only at the top level, even if they have the same name as a v1 feature.

| v1 component-level feature | v2 top-level scope |
| --- | --- |
| `external_account_collection` | `manage_payout_methods` |
| `edit_payout_schedule` | `create_payout_schedule` |
| `standard_payouts` | `create_standard_payouts` |
| `instant_payouts` | `create_instant_payouts` |
| `destination_on_behalf_of_charge_management` | `manage_destination_on_behalf_of_charges` |
| `refund_management` | `manage_refund_payments` |
| `dispute_management` | `manage_payment_disputes` |
| `smart_disputes_management` | `manage_smart_disputes` |
| `allowed_apps` | `allowed_stripe_app_ids` |
| `bill_management` | `manage_bills` |
| `card_management` | `manage_issuing_cards` |
| `card_spend_dispute_management` | `manage_issuing_disputes` |
| `cardholder_management` | `manage_issuing_cardholders` |
| `spend_control_management` | `manage_issuing_spending_controls` |
| `send_money` | `create_outbound_payments` |
| `capture_payments` | `capture_payments` (unchanged) |
| `disable_stripe_user_authentication` | `disable_stripe_user_authentication` (unchanged) |
