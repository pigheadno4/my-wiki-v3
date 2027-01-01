<!-- Source URL: https://docs.stripe.com/connect/connect-cross-border-payouts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Connect cross-border payouts

Transfer and pay out funds to connected accounts in other countries.

Use [v1 Transfers](https://docs.stripe.com/api/transfers.md) to make cross-border payouts to connected accounts in their local currencies when your platform and connected accounts are in different regions that [Global payouts](https://docs.stripe.com/global-payouts.md) doesn’t support.

## Availability

Platforms based in the US, the UK, the EEA (with the exception of Iceland), Switzerland, Canada, Singapore or Australia can transfer funds to connected accounts in any of those regions, regardless of the payment settlement currency. Both your platform and the connected account must be in one of the following countries:

- AT
- AU
- BE
- BG
- CA
- CH
- CY
- CZ
- DE
- DK
- EE
- ES
- FI
- FR
- GB
- GR
- HR
- HU
- IE
- IT
- LI
- LT
- LU
- LV
- MT
- NL
- NO
- PL
- PT
- RO
- SE
- SG
- SI
- SK
- US

For example:

- A platform in the UK can pay out to a seller in the US.
- A platform in Germany can pay out to a seller in Canada.

The standard Connect integration doesn’t support self-serve cross-border payouts to countries outside the listed regions. Alternative options include:

- If your platform is licensed to be in the flow of funds, use [Global Payouts](https://docs.stripe.com/global-payouts.md#availability) if it’s available in your country.
- If you’re a Connect platform, configure sellers in other countries as [merchant of record](https://docs.stripe.com/connect/merchant-of-record.md#select-a-charge-type) connected accounts using direct charges or indirect charges with `on_behalf_of`.
- US-based Connect platforms can request private preview access to stablecoin payouts for Connect. See the [list of supported countries](https://docs.stripe.com/connect/stablecoin-payouts.md#supported-countries).
- [Contact sales](https://stripe.com/contact) to discuss alternatives.

## Compare integrations

Global Payouts allows platforms based in [certain countries](https://docs.stripe.com/global-payouts.md#availability) to transfer funds to recipients in [supported countries](https://docs.stripe.com/global-payouts/recipient-requirements.md). To choose between cross-border payouts and Global Payouts, you can review [a detailed comparison](https://docs.stripe.com/connect/cross-border-payouts-to-recipients/compare-global-payouts.md).

## Pricing

Cross-border payout fees depend on the location of the recipient. See [Connect payout pricing](https://stripe.com/connect/pricing#payouts).

## Additional considerations

- **Service agreement**: Connected accounts must be under the full service agreement for cross-border payouts through the standard Connect integration. To transfer money to accounts under a [recipient service agreement](https://stripe.com/connect-account/legal/recipient), use [Global Payouts](https://docs.stripe.com/global-payouts.md).
- **Supported funds flows**: Cross border payments support the following funds flows:
  - [Funds segregation for separate charges and transfers](https://docs.stripe.com/connect/funds-segregation.md)
  - [Separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md) without `on_behalf_of`
  - [Top-ups and transfers](https://docs.stripe.com/connect/top-ups.md)
  - [Destination charges](https://docs.stripe.com/connect/destination-charges.md) without `on_behalf_of`

## See also

- [Required verification information](https://docs.stripe.com/connect/required-verification-information.md)
- [Supported settlement currencies](https://docs.stripe.com/connect/manage-connected-account-payouts.md#supported-settlement)
- [Bank account formats](https://docs.stripe.com/connect/payouts-bank-accounts.md)
