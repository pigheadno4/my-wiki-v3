---
title: "Stripe — Workflows for Slack"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-workflows-slack"
raw_files:
  - "stripe-use-stripe-apps-stripe-workflows-slack-2026-11-07.md"
tags: [stripe, workflows]
---

## Overview

The November 7, 2026 guide described how to use the Stripe Workflows for Slack app to send automated Stripe event notifications to Slack channels, customize messages with event data, optionally include Dashboard links and route notifications through workflow conditions (L5–L15).

## Key takeaways and detail locators

- **Installation and authorization.** The guide instructed users to install the Marketplace app on the selected Stripe account, then use **Add to Slack** in the app settings to select a workspace and authorize access to basic channel information and permission to send messages. The settings page identified the connected workspace. Switching workspaces required removing the connection and connecting again (L17–L37).
- **Channel access and delivery.** Users added or removed the app within each Slack channel using `/invite @Stripe` or `/remove @Stripe`, confirmed removal when prompted and refreshed the app’s channel list as needed. After clicking **Test** beside a channel in Stripe, users checked Slack for the test message to confirm delivery (L39–L63).
- **Workflow configuration.** The **Send Slack Notification** action required an authorized channel, a message template and a choice of whether to include a Dashboard link. Selecting **true** exposed **Event object ID**, which users populated with the target object’s ID from the trigger or an earlier step. The variable picker appeared only when a preceding step supplied selectable data (L69–L86).
- **Sandbox testing.** The guide instructed users to publish the workflow, perform the trigger action in a sandbox and verify that the notification appeared in Slack. Users could edit and republish the workflow as needed (L88).
- **Message formatting and mentions.** Templates supported most Slack text formatting, preserved line breaks and allowed custom link text. User, channel and group mentions used Slack IDs instead of display names. The guide specified admin privileges for groups and listed special mentions separately (L90–L135).
- **Large-payment example.** The introductory text described payments over 1,000 USD, but the configured **Payment intent succeeded** trigger included payments of exactly 1,000.00 USD because it tested whether **Amount received** was greater than or equal to that amount. The example retrieved the customer for message data and used the trigger’s Payment intent ID for the Dashboard link (L139–L160).
- **Subscription example.** On **Customer subscription is created**, the workflow notified a general channel about every new subscription and linked to the subscription. It then retrieved the customer and checked whether any subscription item’s price had the Enterprise product ID. A match routed a second notification to `#enterprise`, and the false branch routed it to `#hobby`. Both branches linked to the customer (L162–L183).

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-workflows-slack-2026-11-07|use-stripe-apps/stripe-workflows-slack · 2026-11-07]]
