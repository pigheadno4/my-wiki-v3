<!-- Source URL: https://docs.stripe.com/cli/login/list -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## login list

List all the accounts and sandboxes currently authorized in the CLI, highlighting the one that's currently active. Each entry in the list shows whether sandbox or live mode is available.

To add accounts or change permissions, use the [reauth](https://docs.stripe.com/cli/reauth.md) command. To change the currently active account or sandbox, use the [switch](https://docs.stripe.com/cli/switch.md) command.

**Command:** `stripe login list`

### Examples

**List authorized accounts and sandboxes**

```sh
stripe login list
```
