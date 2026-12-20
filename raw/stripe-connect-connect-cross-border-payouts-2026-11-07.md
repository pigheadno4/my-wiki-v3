<!-- Source URL: https://docs.stripe.com/connect/connect-cross-border-payouts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Connect cross-border payouts

Transfer and pay out funds to connected accounts in other countries.

Use cross-border payouts to transfer funds to connected accounts in their local currencies when your platform and connected accounts are in different supported regions.

## Availability

Platforms based in the US, UK, EEA, Canada, or Switzerland can transfer funds to connected accounts in any of those regions, regardless of the payment settlement currency. For example:

- A platform in the UK can pay out to a seller in the US.
- A platform in Germany can pay out to a seller in Canada.

Stripe doesn’t support self-serve cross-border payouts to countries outside the listed regions. [Contact sales](https://stripe.com/contact) to discuss alternatives, or use Global Payouts.

## Compare integrations

Global Payouts allows platforms in [certain countries](https://docs.stripe.com/global-payouts.md#availability) to transfer funds to recipients in [any supported country](https://docs.stripe.com/global-payouts/recipient-requirements.md). To choose between cross-border payouts and Global Payouts, you can review [a detailed comparison](https://docs.stripe.com/connect/cross-border-payouts-to-recipients/compare-global-payouts.md).

## Pricing

Cross-border payout fees depend on the location of the recipient. See [Connect payout pricing](https://stripe.com/connect/pricing#payouts).

## Limitations

- **Service agreement**: You can’t make cross-border payouts to connected accounts under a [recipient service agreement](https://stripe.com/connect-account/legal/recipient). For those accounts, use [Global payouts](https://docs.stripe.com/global-payouts.md).
- **Supported funds flows**: Cross border payments supports the following funds flows
  - [Separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md) without `on_behalf_of`
  - [Top-ups and transfers](https://docs.stripe.com/connect/top-ups.md)
  - [Destination charges](https://docs.stripe.com/connect/destination-charges.md) without `on_behalf_of`

## See also

- [Required verification information](https://docs.stripe.com/connect/required-verification-information.md)
- [Supported settlement currencies](https://docs.stripe.com/connect/manage-connected-account-payouts.md#supported-settlement)
- [Bank account formats](https://docs.stripe.com/connect/payouts-bank-accounts.md)
