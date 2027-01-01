<!-- Source URL: https://docs.stripe.com/cli/reauth -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## reauth

Reauthorize the current session to change its permissions, or authorize additional accounts or sandboxes. This command opens the Stripe Dashboard, where you can update consent for the session.

Use the [login list](https://docs.stripe.com/cli/login/list.md) command to view currently authorized accounts and sandboxes. Use the [switch](https://docs.stripe.com/cli/switch.md) command to select one. If the current session expired or was revoked, use the [login](https://docs.stripe.com/cli/login.md) command to authorize again.

**Command:** `stripe reauth`

### Examples

**Change authorization**

```sh
stripe reauth
```
