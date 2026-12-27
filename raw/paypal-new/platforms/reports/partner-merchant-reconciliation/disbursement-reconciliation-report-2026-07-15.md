<!-- Source URL: https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report.md -->
<!-- Fetched: 2026-07-15 -->
<!-- Discovery: paypal-new sealed inventory -->

# Disbursement Reconciliation report (/platforms/reports/partner-merchant-reconciliation/disbursement-reconciliation-report)



The Disbursement Reconciliation report (DRR) provides a comprehensive view of merchant activity on your platform and helps you reconcile bank payouts with the underlying transactions that make up each disbursement.

> **Note:** This report is only available for embedded integrations.

## Prerequisites [#prerequisites]

To use this report, you must meet the following requirements:

* Opt for automated settlements with PayPal
* Enable automatic settlements on your merchant accounts or settlement account, depending on your integration
* Have a valid bank account that is configured for settlements
* Have account activity that occurred after July 2025, which is when this feature became available

If you use manual withdrawals or auto sweep instead of automated withdrawals, see the [Balance report](/platforms/reports/partner-financial-reconciliation/balance).

Not sure which report to use? See the [reports overview](/platforms/reports/partner-reports-overview) or the [reconciliation guide](#reconciliation-guide).

> **Note:** PayPal may add columns to this report in the future. Reference columns by name in your integrations to avoid breaking changes.

## Report details [#report-details]

| Topic                           | Details                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Data availability**           | Includes data only for successful payouts initiated on or after March 2026, where all associated pay-in transactions also occurred after March 2026. The report appears blank if no successful payouts were made in the selected period, or if any pay-in transactions fall before March 2026.                                                                                                                                                                       |
| **Reconciliation use**          | Use this report for transaction reconciliation when your account has a positive balance and payouts are occurring consistently. Transactions aren't reported until a positive balance accumulates and a payout initiates. For daily reconciliation, subscribe to the Balance Report to avoid delays.                                                                                                                                                                 |
| **Automated report generation** | Reports generate automatically when automated settlements are enabled for each settlement currency immediately after account setup. If settlements are enabled after setup day, the first day's report can't be generated automatically—not all transactions will be available yet. Contact your PayPal support team or account manager if settlements for a currency were enabled late, or if no successful settlements occurred due to a negative or zero balance. |
| **ACH withdrawal denial**       | Reports generate upon successful withdrawal initiation. If a bank return occurs, the ACH reversal transaction appears in the next report, and the amount credits back to the available balance for re-settlement the following day.                                                                                                                                                                                                                                  |

## Report access and delivery [#report-access-and-delivery]

The DRR is delivered through scheduled SFTP on a daily basis.

|                  | Details                                                                            |
| ---------------- | ---------------------------------------------------------------------------------- |
| **Availability** | Available now                                                                      |
| **Schedule**     | Daily, before 12:00 PM in your account's time zone                                 |
| **Timing**       | T+2 — transactions occur on day T, payout initiates on T+1, report delivers on T+2 |
| **Location**     | Secure FTP server: `/ppreports/outgoing`                                           |
| **Format**       | CSV, UTF-8 encoded                                                                 |
| **Sample**       | [Sample report](#)                                                                 |

**To subscribe**

1. Contact your PayPal account team to enable scheduled reports.
2. Configure your SFTP credentials in the merchant portal.

Report configuration depends on your settlement model:

* **Merchant settlement model** — report is configured at the Partner Organization account.
* **Partner settlement model** — report is configured at the Partner Settlement account.

For more information about SFTP access, see [Access SFTP reports](/platforms/reports/sftp-access).

**What the report contains**

Each daily report includes successful payouts and associated pay-in transactions for all merchants with payouts on that day. If no merchants or settlement accounts had successful payouts, the report is blank. If your account is enabled for automated gross billing, the report also includes gross billing auto-debit transactions.

## File format specifications [#file-format-specifications]

The report is delivered as a CSV file. The following specifications apply to all report files.

**Technical specifications**

| Specification        | Details                                                          |
| -------------------- | ---------------------------------------------------------------- |
| **Format**           | Comma-separated values (.csv)                                    |
| **Encoding**         | UTF-8                                                            |
| **Currency**         | Major currency units (for example, dollars for USD, yen for JPY) |
| **Negative amounts** | Indicated with a minus sign (for example, `-1000` for refunds)   |
| **File size limit**  | 1 million records per file                                       |
| **Large reports**    | Split across multiple files when the limit is exceeded           |

**File naming convention**

Files follow this pattern:

```
{encryptedSubscriptionId}-{NodeIdentifier}-{subfamily}-{templateName}-{dateCadence}-{fileNumber}-{totalFile}-{genDateTime}.{extension}
```

Example:

```
0006542-6ABKUHNC34696-DRR-DISBURSEMENT-RECONCILIATION-REPORT-20220601-1-1-20220602000000.CSV
```

For more information, see the [terminology reference](/platforms/reports/reference/terminology).

## Reconciliation guide [#reconciliation-guide]

Use the following procedures to reconcile common scenarios with the DRR.

### Trace a payout in your bank statement [#trace-a-payout-in-your-bank-statement]

1. In the Report Details section, find the transaction where `Record Type` = `Withdraw money` and `Record Subtype` = `Disbursed` or `Created` for the relevant merchant and settlement currency.
2. Copy the value in the `Transfer ID` column for that payout transaction.
3. Use the Transfer ID to locate the corresponding deposit in your bank statement.

### Reconcile bank deposits [#reconcile-bank-deposits]

1. In the Report Details section, find the transaction where `Record Type` = `Withdraw money` and `Record Subtype` = `Disbursed` or `Created`.
2. Copy the `Transfer ID` for that payout transaction.
3. For each settlement currency, verify that the sum of all `Settlement Amount` values equals `0`.
4. Confirm that the `Transfer ID` is the same across all transactions in that group.

> **Note:** If a minimum threshold amount is being held before payout, include the 
>
> `Pending Settlement Amount`
>
>  for the payout transaction in your reconciliation.

### Track payout reversal transactions [#track-payout-reversal-transactions]

1. In the Report Details section, find the transaction where `Record Type` = `Failed disbursement` and `Record Subtype` = `Bank reversal`.
2. In the `Related Record ID` column for that failed disbursement, get the transaction ID of the original payout.
3. Get the `Transfer ID` associated with that original payout.
4. Use the original payout's Transfer ID to identify all transactions that were returned due to the bank reversal.

PayPal credits the reversed amount back to your available balance and re-attempts settlement on the next payout.

### Reconcile a payout reversal with the next payout [#reconcile-a-payout-reversal-with-the-next-payout]

You can reconcile a returned payout with the subsequent settlement using either of the following methods.

#### Use Related Record ID [#use-related-record-id]

1. In the Report Details section, find the transaction where `Record Type` = `Failed disbursement` and `Record Subtype` = `Bank reversal`.
2. In the `Related Record ID` column, get the transaction ID of the original payout.
3. Use that transaction ID to find the `Transfer ID` of the original payout.
4. Use the original Transfer ID to identify all transactions that were returned due to the bank reversal.
5. When the next payout occurs, use the new `Transfer ID` to reconcile all transactions that were resettled.

#### Use Reference ID [#use-reference-id]

1. In the Report Details section, find the transaction where `Record Type` = `Failed disbursement` and `Record Subtype` = `Bank reversal`.
2. Get the `Transfer ID` from the `Reference ID` column. This is the Transfer ID of the original payout that the bank returned.
3. Use this Transfer ID to identify all transactions mapped to that payout.
4. Cross-reference with the new payout's `Transfer ID` to determine which transactions couldn't be settled due to the bank return.

PayPal credits the reversed amount back to your available balance and re-attempts settlement on the next payout.

***

### Reconcile payouts for partner-managed merchants [#reconcile-payouts-for-partner-managed-merchants]

For each merchant account, repeat the payout reconciliation steps above. Use the `Merchant Account ID` column to filter transactions by merchant.

### Reconcile net-billed fees [#reconcile-net-billed-fees]

Net-billed fees are charged at transaction time and deducted upfront from the merchant's balance.

1. For each applicable transaction, locate the `Total Net Fees` column. This reflects the net-billed fee for that transaction.
2. To calculate total fees charged in a day, sum all values in the `Total Net Fees` column.

For merchants on the Net Settlement model, these fees are deducted directly from daily processing amounts.

### Reconcile gross-billed fees [#reconcile-gross-billed-fees]

Gross-billed fees (for example, IC++ fees) are billed periodically and aren't deducted at transaction time.

1. Filter records by `Merchant Account ID`.
2. For each record, extract the following columns at minimum:
   * `Record Type`
   * `Total Interchange Fees`
   * `Total Scheme Fees`
   * `Total Passthrough Fees`
3. Sum all values in the `Total Gross Fees` column to get the total gross-billed fees.
4. Check the `Invoiced Fees` field for the total amount billed, including any periodic charges such as monthly scheme fees.

**Note:** For merchants on the Gross Settlement model, fees from transaction events are billed in your next invoice.

## Report structure [#report-structure]

The DRR contains 3 sections: a report header, report details, and a report footer.

### Report Header (RH) [#report-header-rh]

The report header contains metadata about the report, including the report name, status, date ranges, and account hierarchy.

| Position | Column name                     | Required | Data type                    | Description                                                                                                                                |
| -------- | ------------------------------- | -------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| 1        | RH                              | Required | Static, 2 characters         | Identifies this row as report header data.                                                                                                 |
| 2        | Report Name                     | Required | Character varying (256)      | Name of the report. The default name is `DISBURSEMENT_RECONCILIATION_REPORT`. If the name is customized, the report shows the custom name. |
| 3        | Report Status                   | Required | Success / Error              | Report generation status.                                                                                                                  |
| 4        | Report Start Date and Time      | Required | `YYYY/MM/DD HH:MM:SS` offset | Start date and time for the data captured in the report.                                                                                   |
| 5        | Report End Date and Time        | Required | `YYYY/MM/DD HH:MM:SS` offset | End date and time for the data captured in the report.                                                                                     |
| 6        | Report Generation Date and Time | Required | YYYY/MM/DD HH:MM:SS offset   | Date and time when the report file was generated.                                                                                          |
| 7        | Hierarchy                       | Required | Character varying (256)      | Encrypted PayPal account number for the account.                                                                                           |
| 8        | Time Zone                       | Required | Character varying (256)      | Time zone of the report.                                                                                                                   |

### Report Details (RD) [#report-details-rd]

The report details section contains individual transaction records, including transaction amounts, fees, payment methods, and settlement information.

| Position | Column name                  | Required | Data type                 | Description                                                                                                                                                                |
| -------- | ---------------------------- | -------- | ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1        | RD                           | Required | Static, 2 characters      | Identifies this row as report details data.                                                                                                                                |
| 2        | Merchant Account ID          | Required | Character varying (256)   | Encrypted account number of the merchant.                                                                                                                                  |
| 3        | Record ID                    | Required | Character varying (256)   | Unique identifier for the transaction.                                                                                                                                     |
| 4        | Related Record ID            | Optional | Character varying (256)   | Unique ID of a previous transaction referenced by this transaction. For example, a refund transaction contains the ID of the original sale transaction.                    |
| 5        | Invoice ID                   | Optional | Character varying (256)   | Invoice ID passed at the time of the transaction.                                                                                                                          |
| 6        | Original Invoice ID          | Optional | Character varying (256)   | Invoice ID of the original sale transaction. Used to link all transactions associated with the original invoice.                                                           |
| 7        | Partner Identifier           | Optional | Character varying (256)   | Identifier for the partner or marketplace that enabled this transaction.                                                                                                   |
| 8        | Created At                   | Required | YYYY-MM-DD HH:MM:SS       | UTC timestamp of when the record was created.                                                                                                                              |
| 9        | Record Type                  | Required | Character varying (256)   | Type of the transaction. See the [terminology page](/platforms/reports/reference/terminology) for possible values.                                                         |
| 10       | Record Subtype               | Optional | Character varying (256)   | Subtype of the transaction. See the [terminology page](/platforms/reports/reference/terminology) for possible values.                                                      |
| 11       | Transaction Currency         | Optional | 3-character currency code | Currency of the transaction. See PayPal-supported currencies for possible values.                                                                                          |
| 12       | Gross Transaction Amount     | Optional | Numeric (23, 2)           | Total transaction amount before fees.                                                                                                                                      |
| 13       | Total Gross Fees             | Optional | Numeric (23, 2)           | Total fees accrued to be billed in the upcoming statement.                                                                                                                 |
| 14       | Total Net Fees               | Optional | Numeric (23, 2)           | Fee amount for transactions where a transactional fee has been processed.                                                                                                  |
| 15       | Partner Commission           | Optional | Numeric (23, 2)           | Commission charged by the partner or marketplace.                                                                                                                          |
| 16       | Net Transaction Amount       | Optional | Numeric (23, 2)           | Gross Transaction Amount minus Total Net Fees minus Partner Commission.                                                                                                    |
| 17       | Settlement Currency          | Optional | Character (3)             | Three-letter ISO code for the merchant's settlement currency.                                                                                                              |
| 18       | Settlement Amount            | Optional | Numeric (23, 2)           | Net transaction amount in the settlement currency.                                                                                                                         |
| 19       | Pending Settlement Amount    | Optional | Numeric (23, 2)           | Amount not yet settled based on settlement instructions received by PayPal.                                                                                                |
| 20       | Exchange Rate                | Optional | Numeric (23, 8)           | Exchange rate used to calculate the Settlement Amount or Pending Settlement Amount.                                                                                        |
| 21       | Reference Type               | Optional | Character varying (256)   | Type of reference associated with the transaction. Possible values: `Payout Item ID`, `Case ID`, `Subscription ID`. Future values will include invoice number and bill ID. |
| 22       | Reference ID                 | Optional | Character varying (256)   | Identifier corresponding to the Reference Type for this transaction.                                                                                                       |
| 22a      | Payout Reference ID          | Optional | Character varying (256)   | Unique identifier for tracing the lifecycle of a payout using the Payouts API. Applies to Flexible Payouts and on-demand payouts.                                          |
| 23       | Transfer ID                  | Optional | Character varying (256)   | Unique transfer identifier that appears on the merchant's bank statement. Used to reconcile a deposit against its line items.                                              |
| 24       | Transfer Account             | Optional | Character varying (256)   | Last four digits of the account where funds were disbursed.                                                                                                                |
| 25       | Customer Name                | Optional | Character varying (256)   | Name of the customer associated with the transaction.                                                                                                                      |
| 26       | Payment Instrument Type      | Optional | Character varying (256)   | Payment method used to process the transaction. See the [terminology page](/platforms/reports/reference/terminology) for possible values.                                  |
| 27       | Payment Instrument Subtype   | Optional | Character varying (256)   | Specific tender used to process the transaction. See the [terminology page](/platforms/reports/reference/terminology) for possible values.                                 |
| 27a      | Card Fingerprint             | Optional | Character varying (256)   | Privacy-safe identifier for a customer's credit or debit card, which supports consistent identification across online and in-store transactions.                           |
| 28       | Payment Network              | Optional | Character varying (256)   | Credit or PIN-less debit network for the transaction.                                                                                                                      |
| 29       | Payment Channel              | Optional | Character varying (256)   | Channel for the payment transaction: `Online`, `POS`, or `MOTO`.                                                                                                           |
| 30       | Payment Token                | Optional | Character varying (256)   | Vault token for this payment method.                                                                                                                                       |
| 31       | Issuing Country              | Optional | Character varying (256)   | Country where the issuer is domiciled.                                                                                                                                     |
| 32       | Issuing Bank                 | Optional | Character varying (256)   | Name of the issuing bank.                                                                                                                                                  |
| 33       | BIN                          | Optional | Character varying (256)   | First six or eight digits of a credit card number, identifying the issuer.                                                                                                 |
| 34       | Acquirer Reference Number    | Optional | Character varying (256)   | ID assigned to the record by the acquirer.                                                                                                                                 |
| 35       | Store ID                     | Optional | Character varying (256)   | ID of the store where the transaction was initiated.                                                                                                                       |
| 36       | Reader ID                    | Optional | Character varying (256)   | Terminal ID of the reader where the transaction was initiated.                                                                                                             |
| 37       | Reason Code                  | Optional | Character varying (256)   | Reason for declining the transaction, when available. For credit card transactions, this is a processor decline code. For bank transactions, this is a bank decline code.  |
| 38       | Memo                         | Optional | Character varying (256)   | Memo passed via API at the time of the transaction. Blank if not provided.                                                                                                 |
| 39       | Custom Field                 | Optional | Character varying (256)   | Custom information that passes by way of the API at the time of the transaction. Blank if not provided.                                                                    |
| 40       | Fixed Fee                    | Optional | Numeric (23, 2)           | Fixed fee that PayPal assesses.                                                                                                                                            |
| 41       | Variable Fee Rate            | Optional | Numeric (23, 2)           | Variable fee rate assessed by PayPal.                                                                                                                                      |
| 42       | Total Processing Fees        | Optional | Numeric (23, 2)           | Total PayPal fees charged for the transaction.                                                                                                                             |
| 43       | FX Fixed Fee                 | Optional | Numeric (23, 2)           | Foreign exchange fixed fee assessed by PayPal.                                                                                                                             |
| 44       | FX Variable Rate             | Optional | Numeric (23, 2)           | Foreign exchange variable fee assessed by PayPal.                                                                                                                          |
| 45       | Campaign Fee                 | Optional | Numeric (23, 2)           | Campaign fee assessed by PayPal.                                                                                                                                           |
| 46       | Credit Transaction Fee       | Optional | Numeric (23, 2)           | Credit-related transaction fee for a merchant-selected credit offering.                                                                                                    |
| 47       | Cross-Border Fee             | Optional | Numeric (23, 2)           | Cross-border fee assessed by PayPal.                                                                                                                                       |
| 48       | Chargeback Protection Fee    | Optional | Numeric (23, 2)           | Chargeback protection fee assessed by PayPal.                                                                                                                              |
| 50       | Interchange Fixed Fee        | Optional | Numeric (23, 5)           | Per-transaction interchange fee applied to the event.                                                                                                                      |
| 51       | Interchange Rate             | Optional | Numeric (23, 2)           | Rate at which interchange was applied to the settlement amount.                                                                                                            |
| 52       | Total Interchange Fees       | Optional | Numeric (23, 5)           | Total interchange fees on the transaction.                                                                                                                                 |
| 53       | Total Scheme Fees            | Optional | Numeric (23, 5)           | Total scheme fees on the transaction.                                                                                                                                      |
| 54       | Total Passthrough Fees       | Optional | Numeric (23, 5)           | Sum of Total Interchange Fees and Total Scheme Fees.                                                                                                                       |
| 55       | Passthrough Fee Currency     | Optional | Character (3)             | Currency in which the passthrough fee is charged.                                                                                                                          |
| 56       | Description                  | Optional | Character varying (256)   | Description of the interchange program name, event fees, bulk scheme fees, or subscription plan name.                                                                      |
| 57       | Count                        | Optional | Numeric (256)             | Number of transactions for which the fee is being charged.                                                                                                                 |
| 58       | Fee Period                   | Optional | YYYY-MM                   | Month in which the fee-accruing transaction took place.                                                                                                                    |
| 59       | Invoicing Currency           | Optional | Character (3)             | Currency in which the invoice is created.                                                                                                                                  |
| 60       | Invoiced Fees                | Optional | Numeric (23, 5)           | Total invoiced amount.                                                                                                                                                     |
| 61       | Crypto Currency              | Optional | Character (max 5)         | Cryptocurrency used in the transaction. See PayPal-supported cryptocurrencies for possible values.                                                                         |
| 62       | Crypto Currency Gross Amount | Optional | Numeric (23, 8)           | Gross amount of cryptocurrency bought, sold, transferred, or disputed.                                                                                                     |
| 63       | Crypto Currency Fee          | Optional | Numeric (23, 8)           | Fee on cryptocurrency bought, sold, transferred, or disputed.                                                                                                              |
| 64       | Crypto Currency Net Amount   | Optional | Numeric (23, 8)           | Net amount of cryptocurrency bought, sold, transferred, or disputed.                                                                                                       |

### Report Footer (RF) [#report-footer-rf]

The report footer contains summary information and pagination details for multi-file reports.

| Position | Column name   | Required | Data type            | Description                                                             |
| -------- | ------------- | -------- | -------------------- | ----------------------------------------------------------------------- |
| 1        | RF            | Required | Static, 2 characters | Identifies this row as report footer data.                              |
| 2        | File Number   | Required | Numeric (23, 2)      | Current file number. Can be used as part of the file naming convention. |
| 3        | Total Records | Required | Numeric (23, 2)      | Number of transactions in the details section of this file.             |
| 4        | Total Files   | Required | Numeric (23, 2)      | Total number of files generated for the report.                         |
