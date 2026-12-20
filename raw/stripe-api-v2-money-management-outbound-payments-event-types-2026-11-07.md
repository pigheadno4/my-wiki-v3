<!-- Source URL: https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Outbound Payment event types

This is a list of all public [thin events](https://docs.stripe.com/event-destinations.md#thin-events) we currently send for updates to Outbound Payment, which are continually evolving and expanding. The payload of thin events is unversioned. During processing, you must fetch the versioned event from the API or fetch the resource’s current state.

## API event types

- [`v2.money_management.outbound_payment.canceled`](https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types.md?query=v2.money_management.outbound_payment.canceled): Occurs when an OutboundPayment transitions into the canceled state.
- [`v2.money_management.outbound_payment.created`](https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types.md?query=v2.money_management.outbound_payment.created): Occurs when an OutboundPayment is created.
- [`v2.money_management.outbound_payment.failed`](https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types.md?query=v2.money_management.outbound_payment.failed): Occurs when an OutboundPayment transitions into the failed state.
- [`v2.money_management.outbound_payment.posted`](https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types.md?query=v2.money_management.outbound_payment.posted): Occurs when an OutboundPayment transitions into the posted state.
- [`v2.money_management.outbound_payment.returned`](https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types.md?query=v2.money_management.outbound_payment.returned): Occurs when an OutboundPayment transitions into the returned state.
- [`v2.money_management.outbound_payment.under_review`](https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types.md?query=v2.money_management.outbound_payment.under_review): Occurs when an OutboundPayment is placed under review.
- [`v2.money_management.outbound_payment.updated`](https://docs.stripe.com/api/v2/money-management/outbound-payments/event-types.md?query=v2.money_management.outbound_payment.updated): Occurs when an OutboundPayment is updated.
