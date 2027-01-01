---
title: "Stripe — pay"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/pay/send-transfer"
raw_files:
  - "stripe-cli-pay-send-transfer-2026-12-29.md"
  - "stripe-cli-pay-send-transfer-2026-11-07.md"
---

## December 29, 2026 · pay

`stripe pay` prioritizes financial-account transfers to another business and can return a Checkout payment link without sending money. Agents can complete a JSON dry run without `-y` and must obtain user confirmation before submitting a transfer.

- Install the plugin with `stripe plugin install pay`. Identify the recipient by Stripe profile handle or network ID. Fees and delivery timing depend on the route (lines 7–11).
- A new JSON transfer requires the recipient, amount and currency. Interactive users can enter them in the form. The source account must be open, eligible for network transfers and support the selected currency of `usd`, `gbp` or `usdc`. If several accounts qualify, ask the user to choose and rerun JSON with `--financial-account` (lines 19–21, 39–52, 62–63).
- Agents should verify the active account with `stripe whoami`, ask the user to log in if authentication fails and review with `--format json --dry-run`. Confirm the source account, recipient, amount, currency, fee, delivery timing, internal note and memo with the user. Remove `--dry-run`, explicitly pass the selected account and preserve the exact transfer details. If `confirmation_required` returns, review again before rerunning with `-y` (lines 23–28, 37).
- For `approval_required` with `approval_url` and `next_step.command`, wait for user confirmation of approval and run the exact returned command. A resume checks once. If pending, return the link and wait. Resumable requests expire after five minutes. Rejection or expiry sends nothing. Never reuse the approval ID and restart review only on explicit user request. With `approvals_dashboard_url` and no `next_step`, Stripe sends automatically after approval. Do not rerun or poll (lines 30–35).
- If the sender lacks an eligible account or the recipient lacks transfer setup, the recipient's configured payment link can be returned when available. Insufficient funds or currency errors alone do not qualify. Only the recipient is needed. JSON returns `status: payment_link_available`, `payment_link_url` and `transfer_sent: false`. A dry run can return the same URL. Neither opening it nor using `-y` pays. The user must enter the amount, check the currency and complete Checkout because transfer arguments do not carry over (lines 11–15).

November 7, 2026 described an instant transfer, required all three arguments with `--agent` or `--json` and instructed agents to review `confirmation_required` before rerunning with `--yes`. Completing an agent dry run also used `--yes` (lines 7–19, 28, 37–44, 57–64). December 29, 2026 makes fees and timing route-dependent, documents the recipient-only Checkout fallback and distinguishes its no-transfer JSON result from a submitted transfer (lines 7–15, 46–52). Agents now review with `--format json --dry-run` without `-y`, obtain user confirmation and remove `--dry-run` to submit. They add `-y` only if `confirmation_required` returns. JSON runs with multiple eligible source accounts require the user's choice and an explicit account on rerun (lines 19–28, 37, 65–72). The two approval paths and five-minute resumable expiry remain unchanged (November lines 21–26, December lines 30–35). The revised reference does not establish removal of the earlier flags or a particular installed version's behavior.

Evidence — [[raw/stripe-cli-pay-send-transfer-2026-12-29|pay, December 29]] · December 29, 2026, `pay` lines 7–41, `Arguments` lines 43–52, `Flags` lines 54–87 and `Examples` lines 89–126.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-pay-send-transfer-2026-12-29|December 29, 2026 · pay]]

- [[raw/stripe-cli-pay-send-transfer-2026-11-07|Previous November 7 capture for comparison]]

