<!-- Source URL: https://developer.paypal.com/payouts/troubleshooting.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Troubleshoot payouts
description: Resolve incorrect email addresses, missing notification emails, and
  unclaimed payments.
---

# Troubleshoot payouts (/payouts/troubleshooting)



Resolve the following common payout problems.

## API error messages [#api-error-messages]

For a description of API error messages, see [Error codes](/payouts/use-payouts/view-transactions) in the Payouts API reference or the [Activity log and error codes](/payouts/use-payouts/view-transactions#review-error-and-reason-codes) table.

## Incorrect email address [#incorrect-email-address]

If the recipient's email address is incorrect, resend the payment:

1. Log into your PayPal Business account and be sure your PayPal balance covers the total cost of the payout.
2. Create a .CSV or .TXT file with the recipient's corrected email address, payment amount, and currency type.
3. Upload and submit your payout.

## Recipient did not receive the email [#recipient-did-not-receive-the-email]

If the email might be in the recipient's spam folder, ask the recipient to log into their PayPal account to view the payment.

## Reverse payments [#reverse-payments]

PayPal can't reverse payments sent to incorrect recipient email addresses or mobile phone numbers in an uploaded file, unless the money is unclaimed after 30 days.

## Unclaimed payments [#unclaimed-payments]

If the recipient doesn't claim the money within 30 days, PayPal returns the money to your PayPal account. To view unclaimed payments, go to your transaction history.

## Additional information [#additional-information]

* [Payouts frequently asked questions](/payouts/faqs/)
