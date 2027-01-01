<!-- Source URL: https://docs.stripe.com/cli/pay/send-transfer -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## pay

Send money to another business identified by a Stripe profile handle or network ID. Fees and delivery timing depend on the payment route.

Install the plugin with `stripe plugin install pay`.

Financial-account transfers, including transfers to bank accounts, take priority. If the sender has no eligible financial account or the recipient isn't configured for transfers, the command returns the recipient's configured payment link, if available. Insufficient funds and currency errors alone don't trigger this fallback.

The payment link fallback requires only a recipient. With `--format json`, the result has `status: payment_link_available`, `payment_link_url`, and `transfer_sent: false`. Give the user the URL to complete payment in Checkout, where they must enter the amount and check the currency. Transfer arguments don't carry over.

Returning or opening the URL doesn't confirm payment, and `-y` doesn't pay the link. A `--dry-run` can return the same URL without sending money.

The following instructions describe the financial-account transfer workflow.

In an interactive terminal, you can omit the recipient, amount, and currency and enter them in the interactive form. For a new financial-account transfer with `--format json`, you must provide all three arguments.

The command lists your eligible open financial accounts. If one account is eligible, the command selects it automatically. If multiple accounts are eligible, interactive sessions show a selector. JSON runs return the available accounts and require you to rerun with `--financial-account fa_...`. Ask the user to choose the source account instead of guessing.

For agent or scripted use:

1. Run `stripe whoami` to verify the active Stripe account. If authentication fails, ask the user to run `stripe login`.
2. To review without sending money or submitting an approval request, run `stripe pay @recipient 10.00 usd --format json --dry-run` with the exact recipient, amount, and currency that the user requested. Include `--financial-account fa_...` if the user supplied a source financial account.
3. Review the returned source financial account, recipient, amount, currency, fee, delivery timing, internal note, and memo with the user before submitting the transfer. Preserve the exact recipient, amount, currency, and source financial account. Explicitly pass `--financial-account` with the selected account ID when submitting.
4. After the user confirms those details, remove `--dry-run` to submit the transfer. If the command returns `confirmation_required`, review the returned details with the user and rerun the same command with `-y`. Don't assume every transfer requires Dashboard approval.

If the result has `status: approval_required`, follow the contract in the returned JSON:

- If the result includes `approval_url` and `next_step.command`, give the user the approval link and wait for them to approve or reject the request. After the user confirms approval, run the exact command in `next_step.command`. Don't change its recipient, amount, currency, or financial account.
- If the result includes `approvals_dashboard_url` without `next_step`, tell the user that the request was submitted for review. Stripe sends the transfer automatically after approval, so don't rerun the pay command or poll it.

A resume command checks approval once. If the request is still pending, return the approval link and wait instead of polling. Resumable approval requests expire after 5 minutes. If a request expires or is rejected, report that no transfer was sent and don't reuse its `--approval-id`. Only start a new transfer from the review step if the user explicitly asks to start over.

To verify the workflow without sending money, run `stripe pay @recipient 10.00 usd --financial-account fa_... --format json --dry-run`. JSON dry runs complete without `-y`. They resolve the profile, source financial account, recipient, transfer rail, and confirmation details, but don't create a profile, recipient, approval request, or outbound payment.

Supported currencies are `usd`, `gbp`, and `usdc`.

**Command:** `stripe pay [recipient] [amount] [currency]`

### Arguments

- `[recipient]`
  Destination Stripe profile handle, such as `@recipient`, or profile network ID, such as `profile_...`. Optional in an interactive terminal and required with `--format json`.

- `[amount]`
  Positive decimal amount in major units, for example `10.00`. Optional in an interactive terminal and required for financial-account transfers with `--format json`. Precision is currency-specific. Not used for payment links.

- `[currency]`
  Currency code to transfer. Supported values are `usd`, `gbp`, and `usdc`. Optional in an interactive terminal and required for financial-account transfers with `--format json`. For payment links, check the currency in Checkout.

### Flags

- `--internal-note, -n <note>`
  Optional internal note that isn't shown to the recipient. Must contain only ASCII characters and be 50 characters or fewer.

- `--memo, -m <memo>`
  Optional recipient-facing memo. Must contain only ASCII characters and be 22 characters or fewer.

- `--financial-account <financial-account>`
  Source financial account ID, such as `fa_...`. The account must be open, eligible for network transfers, and support the selected currency.

- `-y, --yes`
  Confirm the transfer without an interactive prompt when required. Review the transfer details before using this option.

- `--format <format>`
  Use non-interactive, machine-readable JSON output. Follow the returned confirmation or approval instructions. Payment link results return a URL without sending money.

- `--dry-run`
  Validate and review the transfer without creating a profile, recipient, approval request, or outbound payment. In JSON mode, completes without `-y`.

- `--approval-id <approval-request>`
  Resume a previously approved request. Use the exact command returned in `next_step.command`; the recipient, amount, currency, and financial account must match the approval.

- `--create-profile-if-missing`
  Create a Stripe profile if the authenticated account doesn't have one. Requires `--profile-handle`, `--profile-display-name`, and `--profile-email`.

- `--profile-handle <handle>`
  Stripe profile handle to create with `--create-profile-if-missing`.

- `--profile-display-name <display-name>`
  Display name for the Stripe profile created with `--create-profile-if-missing`.

- `--profile-email <email>`
  Email address for the Stripe profile created with `--create-profile-if-missing`.

### Examples

**Enter transfer details interactively**

```sh
stripe pay
```

**Send a transfer to a Stripe profile handle**

```sh
stripe pay @profile-handle 10.00 usd
```

**Send a transfer with a profile network ID**

```sh
stripe pay profile_... 10.00 usd
```

**Preview a transfer**

```sh
stripe pay @profile-handle 10.00 usd \
  --financial-account fa_... \
  --internal-note "Invoice 1234" \
  --memo "PROFILE PAY" \
  --dry-run
```

**Review a transfer as JSON**

```sh
stripe pay @profile-handle 10.00 usd \
  --financial-account fa_... \
  --format json \
  --dry-run
```
