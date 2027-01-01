<!-- Source URL: https://docs.stripe.com/disputes/smart-disputes/auto-respond -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Configure auto-respond settings for Smart Disputes

Choose whether Stripe automatically sends evidence for your account or connected accounts.

When Smart Disputes auto-respond is on, Stripe sends an available evidence packet at the deadline, unless you already responded or accepted the dispute. You can still review and add to the response before submission, add evidence, send your own response, or accept the dispute. If the status is **Needs evidence**, add evidence to meet the threshold so Smart Disputes can send a response. See the [Smart Dispute statuses](https://docs.stripe.com/disputes/set-up-smart-disputes.md#smart-disputes-status) for more details.

## Configure auto-respond for your account 

1. In the Dashboard, go to the [Disputes tab](https://dashboard.stripe.com/settings/disputes) in your Payments settings.
2. Under **Manage your evidence response**, turn on **Enable auto-respond** for **Smart Disputes**.

Changes apply immediately to disputes that still require a response. If you turn off auto-respond, make sure you send evidence by the deadline for any dispute you want to contest. If you don’t respond by the deadline, you lose the dispute.

If you’re a connected account and can’t change the auto-respond setting for payments associated with your platform, contact the platform.

## Configure auto-respond for connected accounts 

The charge type determines which setting applies:

- [Direct charges and destination charges](https://docs.stripe.com/connect/charges.md), including destination charges that use `on_behalf_of`: Use [Connect dispute settings](https://dashboard.stripe.com/settings/connect/disputes).
- [Separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md): Use your platform’s [Payments dispute settings](https://dashboard.stripe.com/settings/disputes).

### Set default and override settings 

Connected accounts inherit the platform default unless you set an override through the Accounts API, or a connected account changes its own setting. Allowing overrides doesn’t change an account’s setting by itself.

When you change the platform default, accounts that inherit it use the new setting immediately for disputes that still require a response. Accounts with an explicit override keep their setting. To remove an API override, set `preference` to `inherit`.

#### Dashboard

1. Go to **Connect** > [Disputes](https://dashboard.stripe.com/settings/connect/disputes).

2. Configure your preferences:

   - To turn auto-responses on or off by default for all connected accounts, toggle **Enable auto-respond**.
   - To let connected accounts with access to the full Stripe Dashboard or Express Dashboard change their own setting, set **Let connected accounts turn Smart Disputes auto-respond on or off** to **Allow**.

### Configure how Express Dashboard accounts respond to disputes

To let connected accounts choose between Smart Disputes and a manual response for individual disputes, turn on **Smart Disputes** under **Payments** in your [Express Dashboard settings](https://dashboard.stripe.com/settings/connect/express-dashboard/features). This doesn’t give accounts permission to change their auto-respond setting.

#### API

For more control over individual connected accounts, use the Accounts API to set the `smart_disputes` hash.

After you set an explicit `preference`, the account ignores platform-level default changes until you reset it to `inherit`.

| Field | Description | Values |
| --- | --- | --- |
| `preference` (writable) | Controls the intended behavior | - `on`: Enable auto-respond, and override the platform default - `off`: Disable auto-respond, and override the platform default - `inherit`: Use the platform’s default setting |
| `value` (read-only) | Shows the actual effective setting | - `on`: Auto-respond is currently enabled - `off`: Auto-respond is currently disabled |

Example API call:

```curl
curl https://api.stripe.com/v1/accounts/{{ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-02-25.preview" \
  -d "settings[smart_disputes][auto_respond][preference]=on"
```
