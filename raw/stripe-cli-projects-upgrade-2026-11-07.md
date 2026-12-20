<!-- Source URL: https://docs.stripe.com/cli/projects/upgrade -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## projects upgrade

Upgrade a provisioned service to a higher plan tier. You'll receive a prompt to select a plan and confirm billing using the payment method on file.

Run `stripe projects billing add` first if you haven't set up billing.

**Command:** `stripe projects upgrade`

### Arguments

- `<provider>/<service> | <resource-id> | <provider>`
  The service to upgrade, specified as `<provider>/<service>`, by resource ID, or by provider name.

### Examples

**Upgrade a specific service**

```sh
stripe projects upgrade vercel/project
```

**Upgrade by provider name**

```sh
stripe projects upgrade supabase
```
