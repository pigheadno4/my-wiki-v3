---
title: "November 2026 Marketplace refunds and disputes"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/refunds-disputes"
raw_files:
  - "stripe-connect-marketplace-tasks-refunds-disputes-2026-11-07.md"
tags: [stripe, connect, marketplace, refunds, disputes]
---

## November 2026 Marketplace refunds and disputes

This [[stripe|Stripe]] task covers destination charges and separate charges and transfers. With or without `on_behalf_of`, the platform balance bears refunds, disputed amounts and associated fees. The platform is ultimately liable for chargebacks. The guide describes holding a reserve if a connected account’s balance becomes negative. For US or Canadian accounts, it describes an external-account debit attempt when the negative-balance debit setting is enabled.

### Time a dispute reversal

Listen for `charge.dispute.created` and handle the dispute in the Dashboard or Disputes API. If accepting, the platform can reverse the transfer immediately. If challenging, the guide says to wait, reverse on a loss and leave the transfer in place on a win. Returning funds after an early reversal can fail for insufficient platform balance or cross-border restrictions. The timing and repayment steps supply no assurance of recovery.

The task’s evidence example links to Issuing Dispute Create. Use the separate [[source-stripe-disputes-api#Stage or submit dispute evidence|payments Disputes API]] for payment-dispute evidence fields.

### Refund and reconcile transfers

- With a destination charge, the connected account retains the transfer by default. Set `reverse_transfer=true` to reverse all of the transfer for a full refund or a proportional amount for a partial refund.
- With separate charges and transfers, the refund leaves associated transfers unchanged. Reduce later transfers to reconcile or reverse the earlier transfers separately.
- Refunding the payment does not automatically return the application fee. Set `refund_application_fee=true` to refund it proportionally or use the separate transfer route described in the guide. Funds segregation is a separate private-preview path that uses allocated funds before the platform payments balance.

### Keep insufficient-balance cases scoped

The [Marketplace refund section](../../raw/stripe-connect-marketplace-tasks-refunds-disputes-2026-11-07.md#L115-L121) says an insufficient platform balance leaves destination or separate-charge refunds `pending`; Stripe processes them when funds are available. It calls the resulting status `successful`. The [Refund object reference](../../raw/stripe-api-refunds-object-2026-11-07.md#L117-L118) lists `succeeded`.

The separate [Refund guide](../../raw/stripe-refunds-2026-11-07.md#L11) says insufficient available funds leave card refunds pending and cause refunds for other payment methods to fail. The [Connect charge-types guide](../../raw/stripe-connect-charges-2026-11-07.md#L147-L154) separately says a destination refund that also attempts a transfer reversal returns an error if the connected account balance is insufficient. These are different published scopes. The captures leave their interaction and precedence unresolved.

## Related Pages

- [[stripe-connect-transfers#Transfer Reversals]]
- [[source-stripe-refunds#Connect Behavior]]
- [[source-stripe-connect-charges#Refunds and disputes]]
- [[source-stripe-disputes-api#Stage or submit dispute evidence]]
- [[source-stripe-connect-funds-segregation#Refunds, disputes and reversals]]

## Raw Sources

- [[raw/stripe-connect-marketplace-tasks-refunds-disputes-2026-11-07|Handle refunds and disputes in a marketplace]]
