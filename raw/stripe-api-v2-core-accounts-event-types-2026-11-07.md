<!-- Source URL: https://docs.stripe.com/api/v2/core/accounts/event-types -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Account event types

This is a list of all public [thin events](https://docs.stripe.com/event-destinations.md#thin-events) we currently send for updates to Account, which are continually evolving and expanding. The payload of thin events is unversioned. During processing, you must fetch the versioned event from the API or fetch the resource’s current state.

## API event types

- [`v2.core.account.closed`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account.closed): This event occurs when an account is closed.
- [`v2.core.account.created`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account.created): Occurs when an Account is created.
- [`v2.core.account.updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account.updated): Occurs when an Account is updated.
- [`v2.core.account[configuration.customer].capability_status_updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bconfiguration.customer%5D.capability_status_updated): Occurs when the status of an Account's customer configuration capability is updated.
- [`v2.core.account[configuration.customer].updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bconfiguration.customer%5D.updated): Occurs when an Account's customer configuration is updated.
- [`v2.core.account[configuration.merchant].capability_status_updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bconfiguration.merchant%5D.capability_status_updated): Occurs when the status of an Account's merchant configuration capability is updated.
- [`v2.core.account[configuration.merchant].updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bconfiguration.merchant%5D.updated): Occurs when an Account's merchant configuration is updated.
- [`v2.core.account[configuration.recipient].capability_status_updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bconfiguration.recipient%5D.capability_status_updated): Occurs when the status of an Account's recipient configuration capability is updated.
- [`v2.core.account[configuration.recipient].updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bconfiguration.recipient%5D.updated): Occurs when a Recipient's configuration is updated.
- [`v2.core.account[defaults].updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bdefaults%5D.updated): This event occurs when account defaults are created or updated.
- [`v2.core.account[future_requirements].updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bfuture_requirements%5D.updated): Occurs when an Account's future requirements are updated.
- [`v2.core.account[identity].updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Bidentity%5D.updated): Occurs when an Identity is updated.
- [`v2.core.account[requirements].updated`](https://docs.stripe.com/api/v2/core/accounts/event-types.md?query=v2.core.account%5Brequirements%5D.updated): Occurs when an Account's requirements are updated.
