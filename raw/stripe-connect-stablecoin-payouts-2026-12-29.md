<!-- Source URL: https://docs.stripe.com/connect/stablecoin-payouts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stablecoin payouts for Connect

Enable stablecoin payouts on your platform or marketplace.

With stablecoin payouts, Stripe converts the USD you send to connected accounts into USDC. Connected accounts can hold their USDC balance and pay out to a compatible wallet or supported local bank account.

> Stablecoin payouts for Connect are in [private preview](https://docs.stripe.com/release-phases.md) for eligible platforms based in the United States (US). To request access, [submit your email](https://docs.stripe.com/connect/stablecoin-payouts.md#request-preview-access).

## Onboarding 

Set up a US-based [Connect platform](https://dashboard.stripe.com/connect) and request preview access. Before going live, work with Stripe to confirm supported destinations and complete any required onboarding.

## How it works 

Stripe converts the USD you send to a connected account into USDC and adds it to the account’s balance. Payouts from that balance depend on the destination:

- **USDC wallet**: Stripe pays out funds in USDC. Before a wallet payout, verify that the wallet address and network match the intended destination.
- **Local bank account**: Where supported, Stripe converts USDC to local currency for the payout.

## Supported features and limitations 

The preview supports Express and Custom connected accounts under the full service agreement. You can use these charge types:

- Separate charges and transfers
- Destination charges without `on_behalf_of`

Direct charges and Instant Payouts aren’t supported.

For manual payouts, the account type determines who initiates the payout:

- **Custom accounts**: Your platform can initiate payouts through the API.
- **Express accounts**: The account holder can initiate payouts in the Express Dashboard or an embedded payouts component.

## Supported countries 

Confirm with Stripe which connected account countries and payout destinations are available to your platform.

### Country and payout availability

Additional access requirements apply:

- To onboard connected accounts in countries marked with an asterisk (*), ask Stripe to enable those countries on your platform.
- To use local bank payouts, ask Stripe to enable payouts in local currency.

The local bank account payouts column reflects availability in Stripe-hosted onboarding, Connect embedded components, and the Express Dashboard, not API coverage. If you use the API, confirm country coverage and enablement with Stripe, even when the table lists “Yes.”

| Country | USDC wallet payouts | Local bank account payouts |
| --- | --- | --- |
| Angola | Yes | No |
| Anguilla* | Yes | No |
| Antigua and Barbuda* | Yes | No |
| Argentina | Yes | Yes |
| Armenia | Yes | No |
| Azerbaijan | Yes | No |
| Bahamas | Yes | No |
| Bahrain | Yes | No |
| Barbados | Yes | No |
| Belize* | Yes | No |
| Benin* | Yes | No |
| Bermuda* | Yes | No |
| Bhutan* | Yes | No |
| Bolivia* | Yes | No |
| Botswana | Yes | No |
| Brunei | Yes | No |
| Cabo Verde | Yes | No |
| Cayman Islands* | Yes | No |
| Chile | Yes | No |
| Colombia | Yes | Yes |
| Comoros* | Yes | No |
| Costa Rica* | Yes | No |
| Djibouti* | Yes | No |
| Dominica | Yes | No |
| Dominican Republic | Yes | No |
| Ecuador | Yes | No |
| El Salvador | Yes | No |
| Equatorial Guinea* | Yes | No |
| Eswatini* | Yes | No |
| Fiji | Yes | No |
| Gabon* | Yes | No |
| Gambia* | Yes | No |
| Guatemala | Yes | No |
| Guinea | Yes | No |
| Guyana* | Yes | No |
| Honduras | Yes | No |
| Jamaica | Yes | No |
| Jordan* | Yes | No |
| Kazakhstan | Yes | No |
| Kiribati* | Yes | No |
| Kyrgyzstan | Yes | No |
| Lesotho | Yes | No |
| Liberia* | Yes | No |
| Madagascar* | Yes | No |
| Malawi | Yes | No |
| Maldives* | Yes | No |
| Marshall Islands | Yes | No |
| Mauritania* | Yes | No |
| Mauritius | Yes | No |
| Micronesia* | Yes | No |
| Moldova | Yes | No |
| Mongolia* | Yes | No |
| Montenegro | Yes | No |
| Montserrat* | Yes | No |
| Namibia | Yes | No |
| Nauru* | Yes | No |
| Oman | Yes | No |
| Palau* | Yes | No |
| Panama | Yes | No |
| Papua New Guinea* | Yes | No |
| Paraguay* | Yes | No |
| Peru | Yes | No |
| Philippines | Yes | Yes |
| Qatar* | Yes | No |
| Saint Kitts and Nevis* | Yes | No |
| Saint Lucia* | Yes | No |
| Saint Vincent and the Grenadines* | Yes | No |
| Samoa* | Yes | No |
| San Marino | Yes | No |
| São Tomé and Príncipe* | Yes | No |
| Saudi Arabia | Yes | No |
| Senegal | Yes | No |
| Serbia | Yes | No |
| Seychelles* | Yes | No |
| Sierra Leone* | Yes | No |
| Solomon Islands* | Yes | No |
| Sri Lanka | Yes | No |
| Suriname* | Yes | No |
| Tajikistan | Yes | No |
| Tanzania | Yes | No |
| Timor-Leste* | Yes | No |
| Togo* | Yes | No |
| Tonga* | Yes | No |
| Trinidad and Tobago | Yes | No |
| Türkiye | Yes | No |
| Turkmenistan* | Yes | No |
| Turks and Caicos Islands* | Yes | No |
| Tuvalu | Yes | No |
| Uganda* | Yes | No |
| Uruguay* | Yes | No |
| Uzbekistan | Yes | No |
| Vanuatu* | Yes | No |
| Vietnam | Yes | No |
| Zambia | Yes | No |

### Request preview access

Submit your email to express interest in stablecoin payouts for Connect. Stripe reviews requests manually. Submitting a request doesn't enable the preview.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/connect/stablecoin-payouts" \
  -d '{"email": "EMAIL", "preview": "connect_stablecoin_payouts_preview"}'
```
