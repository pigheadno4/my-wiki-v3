<!-- Source URL: https://docs.stripe.com/api/v2/money-management/received-credits/event-types -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Received Credit event types

This is a list of all public [thin events](https://docs.stripe.com/event-destinations.md#thin-events) we currently send for updates to Received Credit, which are continually evolving and expanding. The payload of thin events is unversioned. During processing, you must fetch the versioned event from the API or fetch the resource’s current state.

## API event types

- [`v2.money_management.received_credit.available`](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?query=v2.money_management.received_credit.available): Occurs when a ReceivedCredit's funds are received and are available in your balance.
- [`v2.money_management.received_credit.failed`](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?query=v2.money_management.received_credit.failed): Occurs when a ReceivedCredit is attempted to your balance and fails. See the status_details for more information.
- [`v2.money_management.received_credit.returned`](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?query=v2.money_management.received_credit.returned): Occurs when a ReceivedCredit is reversed, returned to the originator, and deducted from your balance.
- [`v2.money_management.received_credit.succeeded`](https://docs.stripe.com/api/v2/money-management/received-credits/event-types.md?query=v2.money_management.received_credit.succeeded): Occurs when a ReceivedCredit succeeds.
