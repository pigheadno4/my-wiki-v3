<!-- Source URL: https://docs.stripe.com/cli/login/list -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## login list

List the accounts and sandboxes authorized for the current session. Each entry shows whether sandbox or live mode is available and marks the active account or sandbox.

Use [stripe switch](https://docs.stripe.com/cli/switch.md) to select a different authorized account or sandbox. To authorize more accounts or sandboxes, or to change permissions, use [stripe reauth](https://docs.stripe.com/cli/reauth.md).

**Command:** `stripe login list`

### Examples

**List authorized accounts and sandboxes**

```sh
stripe login list
```
