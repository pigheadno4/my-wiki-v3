<!-- Source URL: https://docs.stripe.com/connect/supported-embedded-components/export-tax-transactions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Export tax transactions

Enable connected account to generate summarized export of tax transactions.

The export tax transactions component lets your connected account generate and download summarized tax reports necessary for filing. This component enables platform users to select a date range and time zone, and access tax data formatted for local jurisdictions. It doesn’t require direct Stripe Dashboard access. For more details on the data in the report, see [summarized exports](https://docs.stripe.com/tax/reports.md#summarized-exports).

The export tax transactions component is a private preview component that requires using preview versions of Stripe SDKs. This component requires version `">=v3.3.29-preview-1"` of the `react-connect-js` SDK or `">=v3.3.30-preview-1"` of the `connect-js` SDK. Learn more about [private preview components](https://docs.stripe.com/connect/supported-embedded-components.md#preview-components).

## Integrate the export tax transactions component 

#### Account Sessions v1

When creating an [Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable the export tax transactions component by specifying `export_tax_transactions` in the `components` parameter.

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; embedded_connect_beta=v2;" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[export_tax_transactions][enabled]=true"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When creating an [Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable export tax transactions by specifying `export_tax_transactions` in the `components` parameter.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "export_tax_transactions": {
            "enabled": true
        }
    }
  }'
```

After creating the account session and [initializing Connect.js](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), render the export tax transactions component in the front end:

#### React

```jsx
// Include this React component
import {
  ConnectExportTaxTransactions,
  ConnectComponentsProvider,
} from "@stripe/react-connect-js";

return (
  <ConnectComponentsProvider connectInstance={stripeConnectInstance}>
    <div>
      <h2>Export Tax Transactions</h2>
      <ConnectExportTaxTransactions />
    </div>
  </ConnectComponentsProvider>
);
```

## Request early access  (Private preview)

### Request to join the preview for the export tax transactions embedded component.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/connect/supported-embedded-components/export-tax-transactions" \
  -d '{"email": "EMAIL", "preview": "export_tax_transactions_embedded_component_preview"}'
```

## See also

- [Tax Reports](https://docs.stripe.com/tax/reports.md)
- [Tax Filing](https://docs.stripe.com/tax/filing.md)
- [Tax on Connect](https://docs.stripe.com/tax/connect.md)
- [Tax for software platforms](https://docs.stripe.com/tax/tax-for-platforms.md)
