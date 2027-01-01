<!-- Source URL: https://docs.stripe.com/cli/projects/remove -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## projects remove

Remove a provisioned service from your project. This deprovisions the resource in the provider's system and removes it from your project state.

> This is a destructive operation. It deprovisions and deletes the resource in the provider's system. Back up any data before proceeding. You can't undo this action.

**Command:** `stripe projects remove`

### Arguments

- `<provider>/<service> | <resource-id>`
  The service to remove, specified as `<provider>/<service>` or by resource ID.

### Examples

**Remove by provider and service**

```sh
stripe projects remove supabase/project
```

**Remove by resource ID**

```sh
stripe projects remove res_abc123
```
