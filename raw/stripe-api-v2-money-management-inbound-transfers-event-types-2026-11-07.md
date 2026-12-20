<!-- Source URL: https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Inbound Transfer event types

This is a list of all public [thin events](https://docs.stripe.com/event-destinations.md#thin-events) we currently send for updates to Inbound Transfer, which are continually evolving and expanding. The payload of thin events is unversioned. During processing, you must fetch the versioned event from the API or fetch the resource’s current state.

## API event types

- [`v2.money_management.inbound_transfer.available`](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?query=v2.money_management.inbound_transfer.available): Occurs when an InboundTransfer's funds are made available.
- [`v2.money_management.inbound_transfer.bank_debit_failed`](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?query=v2.money_management.inbound_transfer.bank_debit_failed): Occurs when an InboundTransfer fails.
- [`v2.money_management.inbound_transfer.bank_debit_processing`](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?query=v2.money_management.inbound_transfer.bank_debit_processing): Occurs when an InboundTransfer starts processing.
- [`v2.money_management.inbound_transfer.bank_debit_queued`](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?query=v2.money_management.inbound_transfer.bank_debit_queued): Occurs when an InboundTransfer is queued.
- [`v2.money_management.inbound_transfer.bank_debit_returned`](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?query=v2.money_management.inbound_transfer.bank_debit_returned): Occurs when an InboundTransfer is returned.
- [`v2.money_management.inbound_transfer.bank_debit_succeeded`](https://docs.stripe.com/api/v2/money-management/inbound-transfers/event-types.md?query=v2.money_management.inbound_transfer.bank_debit_succeeded): Occurs when an InboundTransfer succeeds.
