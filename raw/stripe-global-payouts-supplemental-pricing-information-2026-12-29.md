<!-- Source URL: https://docs.stripe.com/global-payouts/supplemental-pricing-information -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Supplemental pricing information

Learn about fees associated with Global Payouts.

Global Payouts pricing includes the following fees:

- [Per-payout fee](https://docs.stripe.com/global-payouts/supplemental-pricing-information.md#per-payout-fee): A fixed fee for each payout. Depending on your country, you get an allowance toward domestic payout fees.
- [FX fee](https://docs.stripe.com/global-payouts/supplemental-pricing-information.md#fx-fee): A percentage of the amount converted, charged when a payout requires a currency conversion.
- [Platform fee](https://docs.stripe.com/global-payouts/supplemental-pricing-information.md#platform-fee): A volume-based fee for access to the Global Payouts infrastructure.

For the full list of Global Payouts prices, see the [Global Payouts pricing page](https://stripe.com/pricing#global-payouts).

## Per-payout fee

We charge a fixed fee for each payout and deduct it from the balance funding the payout. If the fee currency differs from the funding currency, we convert the fee into the funding currency at the mid-market exchange rate before collecting it.

### Domestic payouts

Depending on your country, you get an allowance toward domestic payout fees. To learn more, see the [Global Payouts pricing page](https://stripe.com/pricing#global-payouts).

### Cross-border payouts with local rails

In key corridors, we settle locally and support payouts across multiple rails. Fees for these corridors are in the destination currency.

| Destination | Rail | Fee |
| --- | --- | --- |
| United States | ACH next day | 0.50 USD |
| ACH same day | 1.00 USD |
| RTP | 2.50 USD |
| Fedwire | 25.00 USD |
| Eurozone | SEPA Credit Transfer | 0.50 EUR |
| SEPA Instant Credit Transfer | 0.50 EUR |
| United Kingdom | Faster Payments (FPS) | 0.50 GBP |
| Australia | BECS | 0.50 AUD |
| NPP | 2.50 AUD |
| Canada | EFT | 0.50 CAD |
| [All other countries](https://docs.stripe.com/global-payouts/supplemental-pricing-information.md#local-rail-groups) | Local rail | 2.50 USD, 2.50 GBP, 2.50 EUR, 3.50 CAD, or 3.50 AUD, depending on your location |

### Cross-border payouts with SWIFT

| Destination | Rail | Fee |
| --- | --- | --- |
| [All other countries](https://docs.stripe.com/global-payouts/supplemental-pricing-information.md#swift-groups) | SWIFT | 25.00 USD, 20.00 GBP, 20.00 EUR, 35.00 CAD, or 35.00 AUD, depending on your location |

## FX fee

We charge a percentage of the amount converted. For each conversion, we apply the higher of the FX fee rates assigned to the two currencies, regardless of the direction of the conversion. For example, if the rate for USD is 0.50% and the rate for BRL is 1.00%, converting from USD to BRL or from BRL to USD incurs a 1.00% FX fee.

| Currencies | Fee |
| --- | --- |
| AUD, CAD, CHF, EUR, GBP, HKD, JPY, NZD, SGD, USD, DKK, NOK, SEK, AED, CZK, HUF, MXN, PLN, RON, ZAR | 0.50% |
| All 135 other currencies | 1.00% |

## Platform fee

If you send more than 1M USD per month, we charge a flat-rate platform fee on the volume above this threshold. The platform fee covers the value our infrastructure provides, including rail connectivity and reliability. For platform fee pricing, see the [Global Payouts pricing page](https://stripe.com/pricing#global-payouts).

If you work with an account executive, contact them to learn about volume-based discounts.

## Country and currency groupings

For negotiated Global Payouts pricing, destination countries and currencies are organized into pricing groups. These groups help determine the per-payout and FX fees in your custom pricing agreement. They don’t affect standard self-serve pricing.

### Per-payout fee country groupings

We group countries differently for local rails and SWIFT.

#### Local rail groups

| Group | Destination countries |
| --- | --- |
| Group 1 | Costa Rica, Denmark, Hong Kong, Hungary, India, Indonesia, Mexico, New Zealand, Norway, Peru, South Africa, Sweden, and Tunisia |
| Group 2 | Dominican Republic, Guatemala, Israel, Jamaica, Kenya, Morocco, Poland, Romania, Singapore, Trinidad and Tobago, and Uruguay |
| Group 3 | Benin, Burkina Faso, Côte d’Ivoire, Guinea-Bissau, Mali, Niger, Philippines, Senegal, and Togo |

#### SWIFT groups

| Group | Destination countries |
| --- | --- |
| Group 1 | Albania, Algeria, Argentina, Armenia, Bahamas, Bhutan, Bosnia and Herzegovina, Botswana, Cambodia, Colombia, Ecuador, Ethiopia, Gambia, Guatemala, Guyana, Jordan, Kazakhstan, Kuwait, Laos, Malaysia, Moldova, Mongolia, Namibia, Nigeria, North Macedonia, Pakistan, Philippines, Rwanda, Serbia, Taiwan, Tanzania, Uzbekistan, and Vietnam |
| Group 2 | Antigua and Barbuda, Australia, Bangladesh, Brazil, Brunei, Canada, Egypt, El Salvador, Finland, Germany, India, Kenya, Mauritius, Mexico, Netherlands, New Zealand, Panama, Portugal, Saint Lucia, Saudi Arabia, Singapore, South Africa, Sri Lanka, Sweden, United Arab Emirates, and United Kingdom |
| Group 3 | Bahrain, China, Denmark, France, Hong Kong, Indonesia, Italy, Japan, Macao, Madagascar, Mozambique, Oman, Qatar, Republic of Korea, Spain, Thailand, and Türkiye |

### FX fee currency groupings

| Group | Currencies |
| --- | --- |
| Group 1 | Euro (EUR), British Pound Sterling (GBP), and United States Dollar (USD) |
| Group 2 | Australian Dollar (AUD), Canadian Dollar (CAD), Hong Kong Dollar (HKD), Japanese Yen (JPY), New Zealand Dollar (NZD), and Swiss Franc (CHF) |
| Group 3 | Czech Koruna (CZK), Danish Krone (DKK), Hungarian Forint (HUF), Mexican Peso (MXN), Norwegian Krone (NOK), Polish Zloty (PLN), Romanian Leu (RON), South African Rand (ZAR), Swedish Krona (SEK), and United Arab Emirates Dirham (AED) |
| Group 4 | All other currencies |
