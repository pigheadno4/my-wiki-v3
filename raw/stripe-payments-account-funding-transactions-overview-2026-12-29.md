<!-- Source URL: https://docs.stripe.com/payments/account-funding-transactions/overview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Compliance, costs, and limits for Account Funding Transactions

Review the compliance requirements, costs, and limits that apply to AFTs.

> AFTs are a preview feature and subject to change. If you have any questions or feedback, [contact us](https://support.stripe.com/contact) or your Stripe account team directly.

Card networks call a transaction an Account Funding Transaction (AFT) when it uses a card to move funds from one account to another non-merchant account without exchanging goods or services. Common uses include transferring money between accounts, making person-to-person payments, and sending remittances. AFTs can also fund investment accounts, top up prepaid cards, stored-value wallets, or neobank balances, and support crypto on-ramps.

## Integration 

To enable AFTs for your business, you might need to update your integration to send additional sender and recipient details to Stripe through metadata for each transaction.

## Costs and limits

Businesses that process AFTs must adhere to the following costs and limits:

- **Transaction costs**: AFTs have different interchange and scheme rates compared to purchase transactions. These rates might vary by geographical region.
- **Transaction and velocity limits**: AFTs are subject to certain per-transaction and aggregate limits and might be declined if the applicable limit is exceeded.

The thresholds listed below are limits per card, rather than limits per processor.

Visa and Mastercard limits across all regions are as follows as of the dates indicated below:

### Visa

Visa specifies these limits in version 1.0 of the *Visa Direct for Card (AFT & OCT) Processing Guide*, dated April 18, 2026.

| Transaction type | 1-day limit | 7-day limit | 30-day limit | Maximum transaction amount |
| --- | --- | --- | --- | --- |
| Domestic money transfer | 100,000 USD | 250,000 USD | 500,000 USD | Same as the 1-day limit |
| Cross-border money transfer | 50,000 USD | 100,000 USD | 200,000 USD | 25,000 USD |

Visa’s Money Transfer category includes Account-to-Account (AA), Person-to-Person (PP), Funds Transfer (FT), and Wallet Transfer (WT). Visa applies its domestic AFT limits to transfers within the European Economic Area (EEA).

### Mastercard

Mastercard specifies these limits in the *Mastercard Move MoneySend and Funding Transactions Program Standards, Annex to the Addendum for limits*, published October 14, 2025.

#### General transfer to own account (F52)

| Scope | Applies to | Single transaction | Daily | Weekly | Monthly |
| --- | --- | --- | --- | --- | --- |
| Domestic | UK | 150,000 USD | 300,000 USD | 750,000 USD | 1,500,000 USD |
| Domestic | EEA | 100,000 USD | 200,000 USD | 500,000 USD | 1,000,000 USD |
| Domestic | US | 50,000 USD | 100,000 USD | 250,000 USD | 500,000 USD |
| Domestic | Any other domestic transaction | 25,000 USD | 25,000 USD | 50,000 USD | 100,000 USD |
| Cross-border | Between EEA countries and the UK | 50,000 USD | 100,000 USD | 250,000 USD | 500,000 USD |
| Cross-border | Any other cross-border transaction | 25,000 USD | 25,000 USD | 25,000 USD | 50,000 USD |

#### Person-to-person transfer (F07) and person-to-person transfer to card account (F08)

The limits apply to the combined total of F07 and F08 transactions.

| Scope | Applies to | Single transaction | Daily | Weekly | Monthly |
| --- | --- | --- | --- | --- | --- |
| Domestic | Australia, Canada, EEA, Singapore, UAE, UK, US | 10,000 USD | 20,000 USD | 25,000 USD | 50,000 USD |
| Domestic | Any other domestic transaction | 5,000 USD | 20,000 USD | 25,000 USD | 50,000 USD |
| Cross-border | Between EEA countries and the UK | 10,000 USD | 20,000 USD | 25,000 USD | 50,000 USD |
| Cross-border | Any other cross-border transaction | 5,000 USD | 10,000 USD | 10,000 USD | 20,000 USD |

#### Transfer to own debit or prepaid card account (F64)

| Scope | Applies to | Single transaction | Daily | Weekly | Monthly |
| --- | --- | --- | --- | --- | --- |
| Domestic | EEA, UK | 50,000 USD | 60,000 USD | 100,000 USD | 200,000 USD |
| Domestic | Any other domestic transaction | 25,000 USD | 40,000 USD | 75,000 USD | 100,000 USD |
| Cross-border | Between EEA countries and the UK | 50,000 USD | 60,000 USD | 100,000 USD | 200,000 USD |
| Cross-border | Any other cross-border transaction | 25,000 USD | 25,000 USD | 25,000 USD | 50,000 USD |

### Additional considerations for processing AFTs

- **Authorization rates**: Authorization rates might differ from those for conventional transactions.

- **Non-compliance fines**: Card networks might impose penalty fees if you don’t meet their AFT processing requirements.

- **Compliance**: If you process AFTs, you’re responsible for complying with all applicable laws, regulations, and network rules. This includes meeting network data requirements, providing required notices to the people involved, and obtaining any necessary rights and consents from them. You’re fully responsible for any fines, penalties, or losses that result from non-compliance.

  This page provides general guidance, not legal, tax, accounting, or other professional advice. Consult with a qualified professional if you’re unsure about your obligations.
