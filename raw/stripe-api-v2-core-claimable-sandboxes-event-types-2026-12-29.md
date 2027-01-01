<!-- Source URL: https://docs.stripe.com/api/v2/core/claimable-sandboxes/event-types -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Claimable Sandbox event types

This is a list of all public [thin events](https://docs.stripe.com/event-destinations.md#thin-events) we currently send for updates to Claimable Sandbox, which are continually evolving and expanding. The payload of thin events is unversioned. During processing, you must fetch the versioned event from the API or fetch the resource’s current state.

## API event types

- [`v2.core.claimable_sandbox.claimed`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/event-types.md?query=v2.core.claimable_sandbox.claimed): Occurs when a claimable sandbox is claimed.
- [`v2.core.claimable_sandbox.created`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/event-types.md?query=v2.core.claimable_sandbox.created): Occurs when a claimable sandbox is created.
- [`v2.core.claimable_sandbox.expired`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/event-types.md?query=v2.core.claimable_sandbox.expired): Occurs when a claimable sandbox expires.
- [`v2.core.claimable_sandbox.expiring`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/event-types.md?query=v2.core.claimable_sandbox.expiring): Occurs when a claimable sandbox is expiring in 7 days.
- [`v2.core.claimable_sandbox.updated`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/event-types.md?query=v2.core.claimable_sandbox.updated): Occurs when a claimable sandbox object is updated.
