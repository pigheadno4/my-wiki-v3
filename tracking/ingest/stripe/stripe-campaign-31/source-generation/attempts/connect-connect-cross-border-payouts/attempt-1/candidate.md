---
title: "November 2026 Connect charge types"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/charges"
raw_files:
  - "stripe-connect-connect-cross-border-payouts-2026-11-07.md"
  - "stripe-connect-charges-2026-11-07.md"
tags: [stripe, connect, charges, transfers, refunds]
---

## November 2026 Connect charge types

The November 7, 2026 guide uses charge type to determine where the payment appears, how connected accounts receive funds, whose statement details apply and which balance covers refunds and chargebacks (raw lines 9–35).

### Direct and indirect charges

| Charge type | Payment and transfer | Fee and balance responsibility |
| --- | --- | --- |
| Direct | The charge appears on one connected account's balance and settles in its country. It requires active `card_payments`. An application fee can credit the platform. | The Stripe fee payer is configurable. Refunds and disputed amounts debit the connected account. The dispute fee depends on configuration. |
| Destination | The platform creates the charge and immediately transfers some or all funds to one connected account. | Stripe fees, refunds and chargebacks debit the platform. |
| Separate charges and transfers | The platform creates the charge and sends decoupled transfers to one or more accounts, including when the recipient is unknown at charge time. | Stripe fees, refunds and chargebacks debit the platform. Transfers depend on available platform funds. A transfer associated with a charge can wait for those funds to become available. |

The guide recommends avoiding direct charges for legacy v1 Express and Custom accounts, suggesting Accounts v2 or destination charges instead. It describes Managed Risk on direct charges subject to availability and labels the destination-charge option private preview. Destination and separate charges have region-specific cross-border support. The guide describes a same-region requirement elsewhere unless using `on_behalf_of`, and routes exact regional eligibility to separate documentation (lines 37–114, 156–164).

### Settlement and payment methods

On an indirect charge, `on_behalf_of` sets the connected account as the business of record, uses its country for settlement and fee structure, and uses its statement descriptor. For a connected account in a different country, the guide also names its address and phone. On indirect charges the fee remains assessed on the platform. Dynamic payment method configurations can target connected accounts for direct charges or indirect charges with `on_behalf_of`. Indirect charges without it use the platform's settings. Some methods can only be enabled by the account owner (lines 116–136, 166–170).

### November 2026 Connect cross-border payouts

The [November 7, 2026 Connect cross-border payouts guide](https://docs.stripe.com/connect/connect-cross-border-payouts) describes transfers in the connected account's local currency across supported regions. It lists the US, UK, EEA, Canada and Switzerland for both platform and connected-account location, regardless of the payment settlement currency. Stripe says self-serve cross-border payouts outside those regions are unsupported and points to sales or Global Payouts. Fees depend on the recipient's location. The capture links to pricing, verification, currencies and bank account formats for the details (raw lines 7–26 and 36–40).

The guide lists three eligible funds flows for this named product: separate charges and transfers without `on_behalf_of`, top-ups and transfers, and destination charges without `on_behalf_of`. It excludes connected accounts under a recipient service agreement and routes those accounts to [Global Payouts](https://docs.stripe.com/global-payouts.md) (raw lines 28–34).

The separately scoped [legacy Express guide](../../raw/stripe-connect-express-accounts-2026-11-07.md#L32-L42) describes a recipient service agreement as a way for legacy Express platforms to enable cross-border transfers, with restricted access to capabilities. That guidance is for platforms already using legacy connected account types (Express raw lines 11–13 and 32–42). The two guides do not establish interchangeable eligibility.

### Refunds and disputes

If the debited balance lacks refund funds, the guide describes `pending` refunds that Stripe automatically processes when funds become sufficient. In a destination refund that also requests reversal, an insufficient connected balance produces an error instead of a pending refund. Transfers can be reversed to recover indirect refund or dispute costs. For indirect disputes, with or without `on_behalf_of`, Stripe debits the platform for the disputed amount and fee. The guide separately says attempting an external-account debit for a negative connected balance requires `debit_negative_balances=true` (lines 138–164). This capture supplies no account-specific eligibility or observed payment, reversal, refund or dispute result.

## Related Pages

- [[stripe]] and [[stripe-connect-transfers#Related routes]] — provider and Connect transfer routing.
- [[source-stripe-payment-method-connect-support#Activation and descriptors]] — payment method activation and descriptors.
- [[source-stripe-connect-account-balances]] — separate balance, external debit and reserve guide.

## Raw Sources

- [[raw/stripe-connect-connect-cross-border-payouts-2026-11-07|Connect cross-border payouts, captured 2026-11-07]]
- [[raw/stripe-connect-charges-2026-11-07|Connect charge types, 2026-11-07]]
