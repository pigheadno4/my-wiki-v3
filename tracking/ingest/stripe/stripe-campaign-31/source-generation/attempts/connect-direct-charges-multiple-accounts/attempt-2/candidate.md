---
title: "November 2026 Connect charge types"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/charges"
raw_files:
  - "stripe-connect-direct-charges-multiple-accounts-2026-11-07.md"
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

### November 2026 Connect direct-charge PaymentMethod cloning

The [November 7, 2026 guide](https://docs.stripe.com/connect/direct-charges-multiple-accounts) sets up a platform Customer and PaymentMethod for later direct charges across multiple connected accounts. Confirm the platform SetupIntent on the client so the customer can complete any required authentication. Successful confirmation creates and attaches the PaymentMethod to the platform Customer. The guide says country-specific authentication may require `on_behalf_of` for an account in the connected account's country. As a setup alternative, a PaymentIntent with `setup_future_usage` accepts the customer's payment on the platform and credits the platform balance. The connected-account direct charge is a separate step (cloning guide lines 11–47).

Clone a `card` or `us_bank_account` PaymentMethod by using the connected account in `Stripe-Account` and passing the original platform Customer and PaymentMethod IDs. The clone has its own ID and inherits the setup. It remains independent of the platform original and is not synchronized (cloning guide lines 49–67).

- **One-time direct charge.** The example requests confirmation with `off_session=true`. Creating a charge using an unattached clone consumes the clone and leaves the original available to clone again. The guide gives no consumption rule for a failed confirmation attempt. For one-time use, update platform objects and clone again for each direct charge (cloning guide lines 69–84 and 92–94).
- **Recurring direct charges.** Create a separate Customer on the connected account, attach the clone and create a Subscription. Update each corresponding connected Customer when platform Customer data changes. When the original platform PaymentMethod changes, create a replacement clone and attach it to the connected Customer and Subscription in every account storing the method for recurring payments (cloning guide lines 86–96).

The examples show no observed payment or setup result. See [[source-stripe-payment-methods#Single-use and reusable methods]] for PaymentMethod lifecycle and [[source-stripe-legacy-apis#November 2026 legacy Connect customer cloning with Tokens]] for the separately deprecated Tokens workflow.

### Settlement and payment methods

On an indirect charge, `on_behalf_of` sets the connected account as the business of record, uses its country for settlement and fee structure, and uses its statement descriptor. For a connected account in a different country, the guide also names its address and phone. On indirect charges the fee remains assessed on the platform. Dynamic payment method configurations can target connected accounts for direct charges or indirect charges with `on_behalf_of`. Indirect charges without it use the platform's settings. Some methods can only be enabled by the account owner (lines 116–136, 166–170).

### Refunds and disputes

If the debited balance lacks refund funds, the guide describes `pending` refunds that Stripe automatically processes when funds become sufficient. In a destination refund that also requests reversal, an insufficient connected balance produces an error instead of a pending refund. Transfers can be reversed to recover indirect refund or dispute costs. For indirect disputes, with or without `on_behalf_of`, Stripe debits the platform for the disputed amount and fee. The guide separately says attempting an external-account debit for a negative connected balance requires `debit_negative_balances=true` (lines 138–164). This capture supplies no account-specific eligibility or observed payment, reversal, refund or dispute result.

## Related Pages

- [[stripe]] and [[stripe-connect-transfers#Related routes]] — provider and Connect transfer routing.
- [[source-stripe-payment-method-connect-support#Activation and descriptors]] — payment method activation and descriptors.
- [[source-stripe-connect-account-balances]] — separate balance, external debit and reserve guide.

## Raw Sources

- [[raw/stripe-connect-direct-charges-multiple-accounts-2026-11-07|Share PaymentMethods across accounts for direct charges, captured 2026-11-07]]
- [[raw/stripe-connect-charges-2026-11-07|Connect charge types, 2026-11-07]]
