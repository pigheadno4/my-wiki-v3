<!-- Source URL: https://developer.paypal.com/payouts/troubleshooting.md -->
<!-- Fetched: 2026-07-15 -->
<!-- Discovery: paypal-new sealed inventory -->

# Payouts troubleshooting (/payouts/troubleshooting)



Use this information to troubleshoot Payouts transactions:

## API error messages [#api-error-messages]

For a description of API error messages, see [Error Codes](/payouts/view-transactions/) in the Payouts API Reference or the [Activity log and error codes](/payouts/view-transactions#transaction-activity-log-error-and-reason-codes) table.

## Incorrect email address [#incorrect-email-address]

If the recipient's email address was entered incorrectly, you'll need to resend their payment.

1. Log in to your PayPal business account and make sure you have enough money in your PayPal balance to cover the total cost of the payout.
2. Create a .CSV or .TXT file with the recipient's corrected email address, payment amount, and currency type.
3. Upload and submit your payout.

## Recipient did not receive the email [#recipient-did-not-receive-the-email]

If you suspect the email may have been redirected to a recipient's spam folder, ask your recipient to log in to their PayPal account to view the payment.

## Reverse payments [#reverse-payments]

PayPal is unable to reverse funds for any incorrect recipient email addresses or mobile phone numbers included in an uploaded file unless the money is unclaimed after 30 days.

## Unclaimed payments [#unclaimed-payments]

If money is not claimed within 30 days, PayPal will return the money to your PayPal account. Go to your transaction history to view any unclaimed payments.

## Additional information [#additional-information]

* [FAQs](/payouts/faqs/)
