<!-- Source URL: https://docs.stripe.com/connect/integration-fundamentals -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Connect integration fundamentals

Learn how your platform and connected accounts work together.

A Connect integration includes your platform account and the connected accounts you serve. Your platform can act on its own behalf or on behalf of a connected account. That distinction matters when you configure accounts, make API requests, and listen for events.

## Connected account behavior

The [recommended configurations](https://docs.stripe.com/connect/integration-recommendations.md) explain how to match your charge type to your business model. In addition, you can specify connected accounts’ Dashboard access, who pays Stripe fees, and who covers negative balances.

If you use Accounts v1 and need an Accounts v2 feature, you can [use Accounts v2 with your existing accounts](https://docs.stripe.com/connect/accounts-v2/migrate-integration.md).

If your fee or negative balance settings don’t match your charge type, see how to [migrate to a supported configuration](https://docs.stripe.com/connect/configuration-migration-guide.md).

## Platform and connected account contexts

API requests using your platform’s credentials act on your platform by default. You can also [make requests for a connected account](https://docs.stripe.com/connect/authentication.md) to work with its resources, such as payments or balances. In the Dashboard, you can [view an individual connected account](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md) to manage or support it.

A [Connect event destination](https://docs.stripe.com/connect/webhooks.md) listens to events in the scope you choose. For example, direct charges on connected accounts trigger events in the **Connected accounts** scope, while some Accounts v2 events for those same accounts use **Your account**. If you receive events through a webhook, [verify the webhook signature](https://docs.stripe.com/webhooks.md#verify-events) before acting on them.

## Test your integration

In a sandbox, you can [test your Connect integration](https://docs.stripe.com/connect/testing.md) through account creation and verification, transfers to connected accounts, and payouts to their bank accounts.
