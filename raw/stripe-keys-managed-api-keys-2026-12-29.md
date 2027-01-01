<!-- Source URL: https://docs.stripe.com/keys/managed-api-keys -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Managed API keys

Let your hosting platform manage Stripe API keys for you.

Some third-party platforms, such as [Vercel](https://vercel.com/docs/integrations/ecommerce/stripe), can create and manage API keys on your behalf when you install their integration. These keys are called managed API keys, and the platform creates them programmatically instead of you creating them manually in the Dashboard. Follow your platform’s documentation to understand how it manages your Stripe API keys.

This guide is for account owners using a hosting platform’s integration. If you’re developing a Stripe App, see [Managed API keys](https://docs.stripe.com/stripe-apps/api-authentication/managed-api-keys.md) to learn how to programmatically create and manage API keys on behalf of your app’s users.

Because a managed key grants access to your Stripe account, you’re responsible for securing it. Make sure you follow [best practices](https://docs.stripe.com/keys-best-practices.md) to keep these keys safe in your server environment. In particular, if your server platform provides managed API keys to your application as environment variables, don’t expose debugging features or error messages in your application that could show environment variables.

Managed API keys appear alongside your other keys on the [API keys](https://dashboard.stripe.com/apikeys) tab, labeled with the name of the managing platform. You can’t reveal managed keys because you don’t need them outside the server platform. If you need additional API keys that you can manage, create your own [secret keys with permissions](https://docs.stripe.com/keys.md#create-a-secret-key) instead.

The following table summarizes the differences between unmanaged and managed keys.

|  | Unmanaged keys | Managed keys |
| --- | --- | --- |
| Key creation | You create keys in the Dashboard | The platform creates keys using the API |
| User interaction | You copy keys from the Dashboard and configure them in the platform | The platform handles key setup automatically |
| Key delivery | Displayed to you in the Dashboard | Delivered directly to the platform |
| Key management | You control rotation and expiration | The platform manages the key lifecycle; you can expire the keys at any time |

### Request to join the preview for managed API keys.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/keys/managed-api-keys" \
  -d '{"email": "EMAIL", "preview": "iam_product_preview"}'
```

### Revoke managed key access 

You can revoke a managed API key at any time by doing one of the following:

- **Expire the key**: On the [API keys](https://dashboard.stripe.com/apikeys) tab, click the overflow menu (⋯) for the managed key and expire it. That immediately revokes the platform’s access granted by that key without removing the integration.
- **Uninstall the integration**: Uninstall the platform’s app from your Stripe account. When you uninstall an app, you can expire the managed keys immediately or keep them active. Retained keys remain active and are your responsibility as the account owner until you expire them from the [API keys](https://dashboard.stripe.com/apikeys) tab.

## See also

- [API keys](https://docs.stripe.com/keys.md)
- [Best practices for managing secret API keys](https://docs.stripe.com/keys-best-practices.md)
