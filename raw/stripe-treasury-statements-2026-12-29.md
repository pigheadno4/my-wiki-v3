<!-- Source URL: https://docs.stripe.com/treasury/statements -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Download financial account statements

Download monthly PDF statements for your financial accounts in the Dashboard.
Available in: US, GB
Download monthly PDF statements for your financial accounts in the United States and United Kingdom. A statement shows your opening and closing balances and your posted account activity. You can use statements for bookkeeping, tax filings, audits, and applications that require account documentation.

Statements are available for financial accounts with a `type` of `storage` or `payments`. Financial accounts with a `type` of `payments` are available only in the US.

Stripe generates statements automatically after each statement period ends. You don’t need to request a statement to download it from the Dashboard.

If you provide financial accounts to your connected accounts, see [Statements for Treasury for platforms](https://docs.stripe.com/treasury/connect/transactions/statements.md).

## Download statements in the Dashboard 

To download a statement, find its period on the **Financial account statements** page and download its PDFs.

1. Sign in to the [Stripe Dashboard](https://dashboard.stripe.com) and select the account that you want statements for. Use your live account for records of real transactions, not a sandbox.
2. Go to **Reports** and select **Financial account statements**, or open [Financial account statements](https://dashboard.stripe.com/reports/financial-account-statements) directly.
3. If you have more than one financial account, select the financial account from the **Financial account** list.
4. Find the dates that you need in the **Statement period** column. Use the pagination controls to find more periods.
5. Click **Download** next to the statement period.

The Dashboard downloads a separate PDF for each currency available for that account and period. For example, if a statement is available in USD and GBP, **Download** saves two PDFs, one for each currency. Stripe doesn’t combine them into a single multi-currency statement.

If your browser asks whether to allow multiple downloads, allow downloads from the Dashboard so that you receive every currency PDF. If you blocked them, allow multiple downloads in your browser settings and click **Download** again.

A statement covers the selected financial account, not all of the balances and products in your Stripe account. To get statements for another financial account or period, repeat these steps.

## Statement contents 

Each statement is an English-language PDF with Stripe branding that covers one financial account, one currency, and one statement period. It includes the following sections:

- **Account holder information**: Your legal name, your address, and the account’s display name, when you set one.
- **Account details**: The currency and the account identifiers available for your account, such as an account number and routing number, an account number and sort code, or an IBAN. The identifiers depend on the currency.
- **Statement summary**: The statement period, opening balance, total money in, total money out, and closing balance.
- **Account activity**: Posted activity during the statement period, with descriptions and amounts.
- **Disclosures**: The regulatory disclosures and financial partner information that apply to your account, including the terms of your account.

## Statement periods and availability 

Statements follow monthly cycles that start on the date you created your financial account, not on calendar-month boundaries. For example, an account created on September 23 has statement periods such as September 23 to October 22. Stripe generates each statement after its period ends.

Use the start and end dates in the Dashboard and on the PDF to identify the period that a statement covers. A statement isn’t a real-time balance report.

Historical statements start no earlier than January 1, 2026. The periods available to you also depend on when you opened your financial account. If no statements are available yet, the page shows **No statements available yet**. If you don’t see a statement that you expect, check that its period has ended and that you selected the correct financial account.

### Posted and pending activity 

Statements include posted activity only. If a transaction is still pending at the end of a statement period, it doesn’t appear as posted activity in that period’s statement.

To reconcile a statement, compare its closing balance with your balance at the end of the statement period, not with your current Dashboard balance. For other reporting periods or transaction-level exports, use the other reports in the Dashboard.

## Corrected statements 

Stripe might issue a corrected statement for a period that already has one. The Dashboard shows only the current statement for each period, and marks a replacement statement with a **Corrected** label. Download the corrected statement when you need the current statement for that period.

If you think a statement contains an error, [contact Stripe support](https://support.stripe.com/contact). Include the financial account, currency, statement period, and a description of the discrepancy. You can’t edit a generated statement yourself.
