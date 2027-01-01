<!-- Source URL: https://developer.paypal.com/payouts/use-payouts/customize/customize-web-ui.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Customize Web UI payouts
description: Pay recipients in their local currency and set up a payout approval
  flow using the Web UI.
---

# Customize Web UI payouts (/payouts/use-payouts/customize/customize-web-ui)



Use these procedures to improve payout governance and global payout capabilities in the Web UI.

## Pay recipients in their local currency [#pay-recipients-in-their-local-currency]

Pay recipients in any supported currency, even if your PayPal account holds no balance in that currency. To pay in a recipient's local currency:

1. [Create one input file](/payouts/use-payouts/send-money/use-web-ui#1-create-input-file) for each payout currency.
   > **Note:** An input file supports one currency. For local-currency payouts, group recipients by currency and create one file for each currency.
2. [Upload the input files one by one](/payouts/use-payouts/send-money/use-web-ui#2-upload-input-file). PayPal reviews each file. If the file is valid, PayPal shows the **Review your payment details** page, which contains the currency conversion fees and other currency exchange details that PayPal calculates automatically.
3. Review the details and select **Send Payout**.

> **Note:** See 
>
> [Countries and supported features](/payouts/supported-features)
>
>  for more information.

## Set up payout approval flow [#set-up-payout-approval-flow]

Add an approval flow to your payouts to require approval before money is sent. To set up the flow:

1. Log into your PayPal Business account.
2. Go to **Account Settings** > **Account Access** > **Manage Users** and select **Update**.
3. On the **Users** page, select **Manage Approvals**.
4. On the **Approvals** page, select **Get Started** for **Send payouts**.
5. In the pop-up window, choose the users who can approve payout requests and select **Done**.
6. Select **Yes, Turn On Approvals**.
7. Select **Close**. The **Send Payout approvers** page shows the users who can approve payout requests.

> **Note:** The user who creates a payout can't approve the same payout.
