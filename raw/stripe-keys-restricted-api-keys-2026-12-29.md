<!-- Source URL: https://docs.stripe.com/keys/restricted-api-keys -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Restricted API keys

Use restricted API keys to control your application's access to&nbsp;the Stripe API.

> #### Restricted API keys are now secret keys
> 
> If you’re a new user, Stripe now refers to restricted keys as secret keys. Go to [Create a secret key](https://docs.stripe.com/keys.md#create-a-secret-key) to learn how to create one and choose its permissions.

You can use a restricted API key (RAK) to assign specific Stripe API permissions to your API keys. RAKs are the recommended type of key for [API keys you give to AI agents](https://docs.stripe.com/keys.md#agent-keys). Using a RAK limits the potential damage to your business if an API key is exposed to a bad actor. If a restricted API key doesn’t have the correct permissions to complete an API request, Stripe returns a [permission error](https://docs.stripe.com/error-handling.md#permission-errors).

## What is a restricted API key?

A restricted API key (RAK) is an API key your server-side applications include in Stripe API requests. A RAK starts with `rk_live_` or `rk_test_`. Unlike a secret key that can do anything in your Stripe account, a RAK can do only what you give it permission to do. When you create a RAK in the Stripe Dashboard, you select which Stripe resources the key can access and the permissions for each resource: **Read**, **Write**, or **None**. All Stripe APIs support restricted API keys.

Use RAKs as a defensive measure to protect your Stripe account in case your keys are exposed or compromised. If a bad actor obtains a RAK, they’re limited to that key’s permissions. For example, you could create a RAK that can only read dispute data and nothing else. If a bad actor obtained that key, they could only read dispute data. They couldn’t create charges, access customer payment methods, or trigger payouts.

Stripe recommends always using RAKs instead of unrestricted secret keys, especially when giving a key to an AI agent. Use RAK permissions to limit what an agent can do in your account.

Always follow [best practices](https://docs.stripe.com/keys-best-practices.md) when using RAKs to avoid accidental exposure or compromise. Treat RAKs with the same caution as secret API keys.

## Why use restricted keys instead of secret keys?

|  | Secret key (`sk_`) | Restricted key (`rk_`) |
| --- | --- | --- |
| **Scope of access** | Full access to every API resource | Only the permissions you assign |
| **Impact if compromised** | A bad actor can do anything in your account | A bad actor can do only what the key allows |
| **Suitability for AI agents** | An agent might do things you don’t want in your account | You explicitly control the agent’s permissions |
| **Third-party sharing** | Dangerous: gives full control to the third party | Safer: you hand out only the access the third party needs |
| **Principle of least privilege** | Not possible to achieve with unrestricted keys | You can give keys minimal permissions |
| **Compliance** | You can control who has access to your keys, but not what the keys can do | You can control who has access to your keys, and you control what those keys can do |
| **Stripe recommendation** | Use sparingly and protect aggressively | **Preferred**: Use restricted keys wherever possible |

## Create a restricted API key

You create an API key by clicking **Create secret key** and then assigning permissions. To create a restricted key, grant the key only the access it needs instead of choosing full access.

1. On the [API keys](https://dashboard.stripe.com/apikeys) tab, do one of the following:
   - To create a new key, click **Create secret key**.
   - To clone an existing key, click the overflow menu (⋯), then select **Duplicate key** for the key you want to clone. The default value for each permission is the value from the cloned key.
2. On the **Assign permissions to your key** screen, start from a template or choose custom permissions. Both options create a restricted key that has only the access you grant it. Don’t choose the full-access option, which creates an unrestricted secret key.
3. Enter a name in the **Key name** field. If you cloned an existing key, the default name is the cloned key’s name.
4. For each resource you want the new key to access, select the appropriate permission: **None**, **Read**, or **Write**. If you use Connect, you can also select the permission to allow for this key when accessing connected accounts. All permissions default to **None** when you start from zero permissions, but review permissions from cloned keys or templates and remove access you don’t need.
5. Click **Create key**.
6. In the dialog, complete the two-factor verification we send you.
7. Click the key value to copy it.
8. Save the key value. You can’t retrieve it later.

## Migrate from a secret key to a restricted key

In your server environment, restricted API keys are drop-in replacements for secret API keys. To use a restricted API key, provide it to your code in the same way you provide your secret key, following [best practices](https://docs.stripe.com/keys-best-practices.md) to avoid accidentally exposing the key. Every Stripe API supports restricted API keys. You need to configure each restricted key’s permissions to get the benefits.

The following sections describe a step-by-step approach to migrate from a secret key to a restricted key. See [Assign permissions to a restricted API key](https://docs.stripe.com/keys/restricted-api-keys.md#assign-permissions) to understand how to reduce a restricted key’s permissions.

### Create a restricted API key in a sandbox

Create a restricted API key in a [sandbox](https://docs.stripe.com/keys.md#test-live-modes) before creating a live-mode key.

1. On the [API keys page](https://dashboard.stripe.com/apikeys) in the Stripe Dashboard, click **Create secret key**.
2. On the **Assign permissions to your key** screen, choose custom permissions to create a restricted key.
3. Give the new key a descriptive name, such as `billing-service-test`.
4. Don’t give the key any permissions yet. You set the permissions after reviewing the secret key’s existing usage.

### Review the secret key’s API usage

Use the secret key’s existing API usage as a baseline to set the permissions for a RAK.

- Review your code and any third-party integrations to catalog the Stripe products you use and the API calls you currently make with your secret key.
- Review the secret key’s [request logs](https://docs.stripe.com/keys.md#view-request-logs) to see successful API requests.

Use the table below to map successful API requests to the permissions your RAK needs. For each resource, set the permission to **None**, **Read**, or **Write** based on the API usage you observed. Write permissions imply read permissions: any key that can write an API resource can also read that resource.

| HTTP method | RAK permission type |
| --- | --- |
| GET | read |
| POST | write |
| DELETE | write |

For example, if you see successful calls to `GET /v1/customers` with your secret key, you need to add read permissions for the [Customer](https://docs.stripe.com/api/customers.md) resource to the replacement RAK’s permissions.

### Configure your staging environment to use the restricted key

In your test or staging application, replace the secret key with the restricted key in your server environment (for example, in a [secrets vault](https://docs.stripe.com/keys-best-practices.md#use-a-secrets-vault), or an environment variable if your platform doesn’t provide a secrets vault). The Stripe SDK and HTTP calls that use your key work identically. The only difference is the key value.

### Review the restricted key’s request logs for errors and adjust permissions

Review the restricted key’s logs in your sandbox from the [key list](https://dashboard.stripe.com/apikeys) by clicking the overflow menu (⋯) next to the key and selecting **View request logs**.

If you find any error messages such as `403 ERR`, edit the restricted key’s permissions to add the actions that failed:

1. Click the overflow menu (⋯) next to the key.
2. Select **Edit key**.
3. Repeat your tests in a sandbox to confirm that you have assigned the restricted key the correct permissions.

Check your application logs for Stripe API errors. If a request fails because the restricted key lacks permissions, the error message might identify which permissions to add.

> #### Accounts v2 permissions
> 
> For Accounts v2, an error might indicate that your key lacks access without naming a specific permission. Assign the read or write permission for each configuration your integration uses. See [Accounts v2 permissions](https://docs.stripe.com/keys/permissions-reference.md#accounts-v2).

### Create a live-mode restricted key

Create a new restricted key in live mode with permissions that match the sandbox key you tested.

### Configure your production environment to use the restricted key

Use the new key in your production environment in the same way you configured the sandbox key in your staging environment.

### Retire the old secret key

Verify that your live integration works with the new restricted key. [Check the old secret key’s request logs](https://docs.stripe.com/keys.md#view-request-logs) until it’s no longer used, then [expire it](https://docs.stripe.com/keys.md#delete-secret-key) in the Dashboard to prevent further use.

## Assign permissions to a restricted API key 

You can configure restricted keys to fit your specific use cases in line with the principle of least privilege: a key should have the minimum permissions necessary to do its job, and no more. Here are several practical approaches to assign permissions.

### Elevated risk permissions

When you assign permissions, Stripe marks certain resources with an **Elevated risk** warning. These permissions can move money, grant broad control over your account or connected accounts, or expose sensitive personal data. Because a compromised key with these permissions can cause outsized harm, grant them only when a service genuinely needs them, prefer **Read** over **Write** whenever possible, and isolate them in a dedicated key (see [Use one restricted key per service or use case](https://docs.stripe.com/keys/restricted-api-keys.md#use-one-restricted-key-per-service-or-use-case)).

Elevated risk permissions include:

- **Money movement**: Money Management (financial accounts, financial addresses, inbound and outbound transfers, outbound payments, and payout methods), Treasury, Payouts, Transfers, Platform Transfers, Top-ups, and Balance Transfers. A leaked key with **Write** access can send funds out of your account.
- **Card issuing**: Issuing, which can create and manage spending cards and controls.
- **Account and platform control**: Connect Platform permissions, which can act across your connected accounts.
- **Credentials and access management**: API keys and other account access (IAM) permissions, which can create or modify keys and team access—effectively escalating a key’s own reach.
- **Sensitive identity data**: Identity verification PII and KYC data, including identity document numbers and raw bank account details. Some of these require an IP allowlist and can’t be combined with other permissions on the same key.

Before you create the key, the summary screen shows the elevated risk permissions the key includes so you can review them.

### Audit request logs to determine permissions

1. Go to the [API Keys](https://dashboard.stripe.com/apikeys) page in the Dashboard.
2. Find the restricted key you’re configuring.
3. Click the overflow menu (⋯) next to the key.
4. Click **View request logs** to see all of the requests made with that key.

Review the API endpoints your application used during your testing with the restricted key to see exactly which resources your application used and whether you read or wrote to them:

- `GET` requests are reads
- `POST` and `DELETE` requests are writes

If your application worked properly in your testing, make a list of the successful calls in the request logs, then compare the list to the permissions you granted to the restricted key. You can remove any permissions your key did not use. To edit the key’s permissions:

1. Click the overflow menu (⋯).
2. Click **Edit key**.

If your application doesn’t work properly, you can filter the key’s request logs to show unsuccessful requests, then edit the key’s permissions in the keys menu to add the corresponding Stripe API permissions.

### Review your code

You can build a list of required permissions by searching your codebase for Stripe SDK calls. Map each call to the corresponding permission in the Dashboard. For example:

- `PaymentIntent.create(...)` → **Payment Intents: Write**
- `Customer.retrieve(...)` → **Customers: Read**
- `Dispute.list(...)` → **Disputes: Read**

Then configure your restricted key’s permissions to match only what you found.

### Start with broad permissions, then remove what you don’t need

You can initially give a restricted key broad permissions, then remove any excess permissions after reviewing how the key is used.

In a sandbox, create a restricted key from the API keys menu. The available permissions are grouped into categories. If you know your Stripe API usage doesn’t include a particular category, like Stripe Billing, you can select **None** for that category. Otherwise, select **Write** for categories that are relevant to your Stripe API usage. **Write** permissions include **Read** permissions: if a key can write an API resource, it can also read that resource.

Test your application with the sandbox restricted key as described above so that your application uses the key to make Stripe API requests. Test every component of your application that uses Stripe APIs.

## Use one restricted key per service or use case

If you have multiple services that use Stripe APIs (for example, a billing service, a reporting service, and a webhook handler), create a separate restricted key for each service, and give each key only the Stripe API permissions that each service needs. Granting separate permissions allows you to limit the potential impact of a key takeover if any one of your services is compromised.

## See also

- [API keys](https://docs.stripe.com/keys.md)
- [Best practices for managing secret API keys](https://docs.stripe.com/keys-best-practices.md)
- [Go-live checklist](https://docs.stripe.com/get-started/checklist/go-live.md)
