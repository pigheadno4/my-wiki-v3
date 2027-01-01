<!-- Source URL: https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-orders -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Terminal hardware orders

Allow connected accounts to view and manage their hardware orders.

The Terminal hardware orders component displays a connected account’s hardware order history and gives the account access to hardware order management actions.

Connected accounts can use the component to:

- Filter and page through hardware orders.
- Select an order to review its items, payment, shipping, and tracking details.
- Track a shipment when tracking information is available.

- Start or review an eligible return or warranty claim.

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

## Understand which orders appear 

The component only shows orders placed by the connected account. This includes orders placed in the [Terminal hardware shop](https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-shop.md) component.

Orders that your platform places using the [Hardware Ordering API](https://docs.stripe.com/terminal/fleet/order-and-return-readers.md#use-the-hardware-orders-api) belong to the platform and don’t appear in the connected account’s order history.

## Integrate the terminal hardware orders component

#### Account Sessions v1

When you [create an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable the Terminal hardware orders embedded component by specifying `terminal_hardware_orders` in the `components` parameter.

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; embedded_connect_beta=v2;" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[terminal_hardware_orders][enabled]=true"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When you [create an Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable Terminal hardware orders by specifying `terminal_hardware_orders` in the `components` parameter.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "terminal_hardware_orders": {
            "enabled": true
        }
    }
  }'
```

After creating the Account Session and [initializing Connect.js](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), render the Terminal hardware orders component in your front end:

#### React

```jsx
// Include this React component
import {
  ConnectTerminalHardwareOrders,
  ConnectComponentsProvider,
} from "@stripe/react-connect-js";

return (
  <ConnectComponentsProvider connectInstance={stripeConnectInstance}>
    <div>
      <h2>Terminal Hardware Orders</h2>
      <ConnectTerminalHardwareOrders />
    </div>
  </ConnectComponentsProvider>
);
```
