<!-- Source URL: https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-shop -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Terminal hardware shop

Allow connected accounts to browse and purchase hardware.

The Terminal hardware shop component embeds a simple storefront so connected accounts can discover and order hardware directly from Stripe. Connected accounts can browse products, view details, and complete checkout. Orders placed through this component show up in the [Terminal hardware orders](https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-orders.md) component.

By default, the component shows all hardware items available from Stripe

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

## Integrate the terminal hardware shop component

#### Account Sessions v1

When you [create an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable the terminal hardware shop embedded component by specifying `terminal_hardware_shop` in the `components` parameter.

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; embedded_connect_beta=v2;" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[terminal_hardware_shop][enabled]=true"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When you [create an Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable Terminal hardware shop by specifying `terminal_hardware_shop` in the `components` parameter.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "terminal_hardware_shop": {
            "enabled": true
        }
    }
  }'
```

After creating the account session and [initializing ConnectJS](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), you can render the terminal hardware shop component in the front end:

#### React

```jsx
// Include this React component
import {
  ConnectTerminalHardwareShop,
  ConnectComponentsProvider,
} from "@stripe/react-connect-js";

return (
  <ConnectComponentsProvider connectInstance={stripeConnectInstance}>
    <div>
      <h2>Terminal Hardware Shop</h2>
      <ConnectTerminalHardwareShop
        // Optional
        // onCheckoutFinished={() => console.log("Checkout finished.")}
       />
    </div>
  </ConnectComponentsProvider>
);
```

#### HTML + JS

| Method | Type | Description | Default |
| --- | --- | --- | --- |
| `setOnCheckoutFinished` | `() => void` | Callback executed when the checkout has finished | undefined (not a required method) |

#### React

| React prop | Type | Description | Default | Required or optional |
| --- | --- | --- | --- | --- |
| `onCheckoutFinished` | `() => void` | Callback executed when the checkout has finished | undefined (not a required method) | optional |

## Control available Terminal hardware for purchase

To use this embedded component, first enable [Terminal hardware shop configurations](https://dashboard.stripe.com/settings/connect/terminal-hardware-orders) in your Dashboard settings. After you enable it, your connected accounts can purchase any Terminal reader available in their country by default. Learn more about how you can [restrict which hardware SKUs appear](https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts.md#control-available-terminal-hardware-for-purchase).
