<!-- Source URL: https://docs.stripe.com/connect/dashboard/onboarding-insights -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# View onboarding insights

Use the Connect compliance page to understand your onboarding performance.

Use the onboarding insights section of the [Connect compliance page](https://dashboard.stripe.com/connect/compliance) to understand how connected accounts move through your onboarding funnel, identify drop-off points, and monitor conversion rates over time.

## Before you begin

Onboarding insights are available only to Connect platforms that use [hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md) or [embedded onboarding](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md), and only for connected accounts with platform controls enabled. Accounts onboarded entirely through the API or with platform controls disabled aren’t included in onboarding insights metrics. If your platform uses a combination of API and [hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md) or [embedded onboarding](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md), the onboarding insights metrics only show connected accounts that onboarded using [hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md) or [embedded onboarding](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md).

## Understand conversion metrics

The conversion metrics section shows three summary rates for how connected accounts move through onboarding:

- **Submitted within 24 hours**: The percentage of accounts that submitted the onboarding application within 24 hours of starting onboarding.
- **Enabled within 7 days**: The percentage of accounts that had all initially requested capabilities, excluding local payment methods, enabled within 7 days of starting onboarding.
- **First charge within 14 days**: The percentage of accounts that processed a first successful card payment or received a first payout within 14 days of starting onboarding.

## Understand the onboarding funnel

The onboarding funnel chart shows how connected accounts progress through key onboarding steps. Each bar shows the number of accounts that reached that step and the number that dropped off from the previous step.

The onboarding funnel includes the following steps:

| Step | Definition |
| --- | --- |
| **Onboarding start** | The first time a connected account interacts with Stripe onboarding. For [hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md), this step occurs when the account clicks the account link. For [embedded onboarding](https://docs.stripe.com/connect/supported-embedded-components/account-onboarding.md), this step occurs when the onboarding component renders. |
| **Account authentication** | The connected account completes authentication with Stripe. This step includes setting up email, password, SMS verification, or two-factor authentication, depending on the account configuration. If your platform doesn’t rely on Stripe authentication, this step isn’t included in the funnel. |
| **Requirements collection** | The connected account provides required personal and business information, as well as external account information. This step includes business type, business details, personal details, management and ownership information, and public details. Bank external account collection can be optional for some platforms, which can affect the funnel. |
| **Account submission** | The connected account submits the onboarding application based on an explicit submission event. |
| **Account enablement** | Stripe activates all capabilities requested during onboarding, excluding [local payment methods](https://docs.stripe.com/connect/manage-payment-methods.md). |
| **First payment or payout** | The connected account processes a first successful card payment or receives a first payout. |

### Non-sequential funnel

Connected accounts don’t always complete every funnel step in the same order. As a result, the number of accounts might not decrease steadily between steps. This can happen for the following reasons:

- **Prefilled information**: Connected accounts skip parts of requirements collection when your platform provides the information before onboarding.
- **Optional external account collection**: Connected accounts skip external account collection when your platform doesn’t require it during onboarding.
- **Non-blocking requirements**: Some incomplete requirements don’t prevent connected accounts from progressing to later steps.
- **No Stripe authentication**: Connected accounts that don’t use Stripe authentication skip the account authentication step.
- **Different account populations**: Onboarding characteristics can differ across groups of accounts on your platform, such as by [onboarding type or account configuration](https://docs.stripe.com/connect/dashboard/onboarding-insights.md#filters).
- **Onboarding changes over time**: Your platform might have changed its onboarding configuration during the selected date range.
- **Partial capability enablement**: A connected account can process its first card payment or receive its first payout before Stripe enables other initially requested capabilities.

Using [filters](https://docs.stripe.com/connect/dashboard/onboarding-insights.md#filters) can produce a more sequential funnel. If your platform changed its onboarding integration, select a date range entirely before or after the change. To compare groups with different onboarding experiences, filter for connected accounts with similar onboarding characteristics.

### Requirements collection drop-off

In addition to the funnel stages, you can see drop-off at the level of individual requirements collection. Each page in an onboarding flow has one of the following step names.

| Step name | Description |
| --- | --- |
| Risk intervention | Guides the connected account to resolve risk-related requirements. |
| Account information refresh | Allows the connected account to review and confirm or update their account information. |
| Networked onboarding | Connected accounts can optionally [reuse business information](https://docs.stripe.com/connect/networked-onboarding.md) from existing accounts with the same owner. |
| Business type | Sets the business type of the connected account. In certain cases the connected account can also set their country. |
| Networked onboarding with Link | Eligible connected accounts can reuse identity and payout information from their [Link](https://docs.stripe.com/payments/link/link-payment-methods.md) account. |
| Business details | Collects information related to the connected account’s business. |
| Additional business details | Collects additional regulatory and compliance information about the connected account’s business when required. |
| Additional person details | Collects additional information needed to verify people associated with the connected account. |
| Business verification | Collects a proof of entity document establishing the business’ entity ID number, such as the company’s articles of incorporation. Or allows users to correct wrongly entered information related to the entity. |
| Bank account ownership verification | Collects documents needed to verify that bank account information, such as the legal owner’s name and account number, match the information on the user’s Stripe account. |
| Business documents | Collects other documents and verification requirements related to the business. |
| Representative details | Collects information about the account representative. |
| Representative documents | Collects a government-issued ID verifying the existence of the account representative. |
| Additional representative documents | Collects an additional document to verifying the details of the account representative. |
| Legal guardian details | Collects the legal guardians consent for accounts opened by minors. |
| Business owners | Collects information about the [beneficial owners](https://support.stripe.com/questions/beneficial-owner-and-director-definitions) of a company. |
| Business directors | Collects information about the [directors](https://support.stripe.com/questions/beneficial-owner-and-director-definitions) of a company. |
| Business executives | Collects information about the [executives](https://support.stripe.com/questions/beneficial-owner-and-director-definitions) of a company. |
| Person identity verification | Verifies the identity of people associated with the connected account using an available verification method. |
| Representative verification method selection | Allows the account representative to select an available method to verify their identity. |
| Proof of ownership | Collects documentation that verifies a company’s [beneficial owners](https://support.stripe.com/questions/beneficial-owner-and-director-definitions). |
| Proof of authorization | Collects documentation to verify that the [account representative holds a position of sufficient authority](https://support.stripe.com/questions/representative-authority-verification) within a company. |
| Person authorization | Allows the account representative to request authorization from someone at their organization who has the authority to open financial accounts. |
| Confirm business ownership | Allows connected accounts to attest that the beneficial owner information provided to Stripe is both current and correct. |
| Revised Installment Sales Act compliance survey | (Applies only to businesses in Japan.) Answers questions concerning the [Revised Installment Sales Act](https://stripe.com/guides/installment-sales-act). |
| Owner or director verification | Allows a connected account to review and verify information about its owners or directors when required. |
| Business owner verification | Allows a connected account to review and verify information about its owners when required. |
| Business director verification | Allows a connected account to review and verify information about its directors when required. |
| Treasury and Card Issuing terms of service | Collects [Treasury for platforms and Card Issuing](https://docs.stripe.com/treasury/connect.md) terms of service when requesting those capabilities. |
| Platform fee payment method | Collects a bank account from an eligible connected account to pay platform fees when using gross settlement. |
| External account | Collects the [external account](https://docs.stripe.com/api/accounts/object.md#account_object-external_accounts) of the connected account. To access the external accounts for a connected account represented using Accounts v2, use the Accounts v1 endpoints. |
| Crypto payments terms of service | Collects the terms of service acceptance required to use crypto payments. |
| Crypto transfers terms of service | Collects the terms of service acceptance required to use crypto transfers. |
| Crypto financial accounts terms of service | Collects the terms of service acceptance required to use crypto financial accounts. |
| Public details | Collects information that helps customers recognize the connected accounts business. This support information can be visible in payment statements, invoices, and receipts. |
| Fraud protection | Allows a connected account to confirm their [Radar fraud protection plan](https://docs.stripe.com/radar.md). |
| Climate | Allows a connected account to opt in to [Stripe Climate](https://docs.stripe.com/climate.md). |
| Tax | Allows a connected account to opt in to [Stripe Tax](https://docs.stripe.com/tax.md). |
| Summary | Final review step of onboarding. The connected account can update entered information from this step. The terms of service and privacy URL is displayed in this screen. |
| Summary risk | From the summary step, a connected account can update information related to risk requirements. |
| Summary business type | From the summary step, a connected account can update information related to their business type. |
| Summary business | From the summary step, a connected account can update information related to their business. |
| Summary public details | From the summary step, a connected account can update public-facing information related to their business. |
| Summary persons | From the summary step, a connected account can update information about each person on their account. |
| Summary platform fee payment method | From the summary step, an eligible connected account can update the bank account used to pay platform fees when using gross settlement. |
| Summary external account | From the summary step, a connected account can update information related to their [external account](https://docs.stripe.com/api/accounts/object.md#account_object-external_accounts). To access the external accounts for a connected account represented using Accounts v2, use the Accounts v1 endpoints. |
| Summary tax information | From the summary step, a connected account can update information related to their [Stripe Tax](https://docs.stripe.com/tax.md) integration. |
| Summary W-8/W-9 (Private preview) | From the summary step, a connected account can update information related to their W8/W9 certified tax information. This appears when the platform requests [W8/W9 form completion](https://docs.stripe.com/connect/w8-w9-tax-forms.md) from the connected account. |
| Summary tax identification form | From the summary step, a connected account can update information related to their W8/W9 certified tax information. This is shown when Stripe must collect W8/W9 information. |
| Summary climate | From the summary step, a connected account can update information related to their [Stripe Climate](https://docs.stripe.com/climate.md) integration. |
| Summary fraud protection | From the summary step, a connected account can update their selected [Radar fraud protection plan](https://docs.stripe.com/radar.md). |
| Terms of service | When leveraging requirement restrictions to collect `only` ToS acceptance, we render a special step because the summary step isn’t rendered when leveraging `only` requirement restrictions. |

### Filters

Use filters to narrow the onboarding funnel results to specific connected account segments. Filter options are dynamic and show only values with sufficient data.

- **Date range**: Select a predefined range or a custom range. This filter includes only connected accounts that started onboarding during this date range. Data is available starting on April 4, 2026.
- **Account country**: Filter by connected account country.
- **Business type**: Filter by connected account business type.
- **Onboarding type**: Filter by hosted or embedded onboarding.

## Data freshness

Onboarding insights data refreshes daily. Data is available starting on April 4, 2026. The most recent available data is typically from two days earlier.

## See also

- [Hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md)
- [Embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md)
