---
title: "November 2026 Connect charge types"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/charges"
raw_files:
  - "stripe-connect-configuration-migration-guide-2026-11-07.md"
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

### November 2026 supported Connect configuration migration

The [November 7, 2026 migration guide](https://docs.stripe.com/connect/configuration-migration-guide) says that for destination charges and separate charges and transfers the platform covers negative balances and pays Stripe fees, and connected accounts cannot manage refunds or disputes. Stripe recommends assigning both responsibilities to the platform for these charge types, with or without `on_behalf_of`. Direct charges in the same integration still follow connected-account settings (raw lines 9–21).

- **Switch to direct charges.** This option preserves the described configuration where Stripe bears negative balance liability and connected accounts pay processing fees. It shifts charge events, stored customer and payment data, revenue recording, and refund and dispute handling to connected-account context. The connected account must be merchant of record. The guide separately says that for indirect charges the platform is merchant of record by default, with `on_behalf_of` able to designate the connected account. Clone relevant saved PaymentMethods from the platform explicitly. The API changes section announces PaymentIntent examples without including request examples in the capture (raw lines 23–72).
- **Keep indirect charges and change who is responsible.** Move users from the full Stripe Dashboard to an Express Dashboard or embedded experience. Create new connected accounts with the desired configuration and re-onboard because Stripe does not support directly changing an existing account's type. Plan for terms changes, communications, support, and feature parity. A new Account's `metadata.migrated_from_account_id` can record the old ID. Copying customers and payment methods is a separate step. The documented options include networked onboarding or prefill, with confirmation and renewed acceptance of Connect terms when completing the described hosted or embedded onboarding. Stripe recommends starting with a small group and onboarding new users on the new configuration while moving existing accounts in phases (raw lines 74–108).

See [[source-stripe-api-v2-core-accounts-create#Create a configured Account]] for account creation and [[source-stripe-connect-accounts-v2-migrate-integration#November 2026 Connect integration migration to Accounts v2]] for the separate API transition.

### Settlement and payment methods

On an indirect charge, `on_behalf_of` sets the connected account as the business of record, uses its country for settlement and fee structure, and uses its statement descriptor. For a connected account in a different country, the guide also names its address and phone. On indirect charges the fee remains assessed on the platform. Dynamic payment method configurations can target connected accounts for direct charges or indirect charges with `on_behalf_of`. Indirect charges without it use the platform's settings. Some methods can only be enabled by the account owner (lines 116–136, 166–170).

### Refunds and disputes

If the debited balance lacks refund funds, the guide describes `pending` refunds that Stripe automatically processes when funds become sufficient. In a destination refund that also requests reversal, an insufficient connected balance produces an error instead of a pending refund. Transfers can be reversed to recover indirect refund or dispute costs. For indirect disputes, with or without `on_behalf_of`, Stripe debits the platform for the disputed amount and fee. The guide separately says attempting an external-account debit for a negative connected balance requires `debit_negative_balances=true` (lines 138–164). This capture supplies no account-specific eligibility or observed payment, reversal, refund or dispute result.

## Related Pages

- [[stripe]] and [[stripe-connect-transfers#Related routes]] — provider and Connect transfer routing.
- [[source-stripe-payment-method-connect-support#Activation and descriptors]] — payment method activation and descriptors.
- [[source-stripe-connect-account-balances]] — separate balance, external debit and reserve guide.

## Raw Sources

- [[raw/stripe-connect-configuration-migration-guide-2026-11-07|Connect supported configuration migration, captured 2026-11-07]]
- [[raw/stripe-connect-charges-2026-11-07|Connect charge types, 2026-11-07]]
