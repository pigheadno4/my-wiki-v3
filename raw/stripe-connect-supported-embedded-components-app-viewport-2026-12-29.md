<!-- Source URL: https://docs.stripe.com/connect/supported-embedded-components/app-viewport -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# App viewport

Show a view from an installed App.

App viewport renders a view from an installed app. App viewport is a private preview component that requires using preview versions of Stripe SDKs. Read more about [private preview components](https://docs.stripe.com/connect/supported-embedded-components.md#preview-components).

For full integration details, see the [Embedded Stripe Apps integration guide](https://docs.stripe.com/stripe-apps/embedded-apps.md).

### Create an Account Session 

#### Account Sessions v1

When [creating an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable the App viewport component by specifying `app_viewport` in the `components` parameter. You must enable the app you want to render by listing its ID in the `allowed_apps` parameter under `features`.

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; embedded_connect_beta=v2;" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[app_viewport][enabled]=true" \
  -d "components[app_viewport][features][allowed_apps][]=APP_ID"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When [creating an Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable app viewport by specifying `app_viewport` in the `components` parameter.

List the app IDs in the top-level `allowed_stripe_app_ids` scope.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "app_viewport": {
            "enabled": true
        }
    },
    "scopes": {
        "allowed_stripe_app_ids": [
            "{{APP_ID}}"
        ]
    }
  }'
```

After creating the account session and [initializing ConnectJS](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), you can render the App viewport component in the front end. The view doesn’t render if the app isn’t installed:

#### JavaScript

```js
const appViewport = stripeConnectInstance.create('app-viewport');
appViewport.setApp('{{APP_ID}}');
appViewport.setAppData({userId: '{{PLATFORM_USER_ID}}'});
container.appendChild(appViewport);
```

This embedded component supports the following parameters:

#### HTML + JS

| Method | Type | Description |
| --- | --- | --- |
| `setApp` | `string` | Sets the ID of the App your connected account can render. See available apps in the  [Embedded Stripe Apps integration guide](https://docs.stripe.com/stripe-apps/embedded-apps.md#app-select). |
| `setAppData` | `Record<String, String>` | Sets data pertaining to your platform consumed by the App. |

#### React

| React prop | Type | Description |
| --- | --- | --- |
| `app` | `string` | The ID of the App your connected account can render. See [available apps](https://docs.stripe.com/stripe-apps/embedded-apps.md#app-select). |
| `appData` | `Record<String, String>` | Data pertaining to your platform consumed by the App. |

You can integrate our sample app (set `APP_ID` to `stripe.app-explorer`), which we’ve pre-approved for embedding on your platform.

Read more about [App install ](https://docs.stripe.com/connect/supported-embedded-components/app-install.md).

## Request early access  (Private preview)

Sign in to request access to this Connect embedded component in preview.

If you don’t have a Stripe account, you can [register now](https://dashboard.stripe.com/register).
