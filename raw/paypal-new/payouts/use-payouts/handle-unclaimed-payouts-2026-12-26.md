<!-- Source URL: https://developer.paypal.com/payouts/use-payouts/handle-unclaimed-payouts.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Handle unclaimed payouts
description: Track, resolve, and prevent unclaimed payouts to improve payment success rates.
---

# Handle unclaimed payouts (/payouts/use-payouts/handle-unclaimed-payouts)



When recipients do not claim their payouts, the status of the payout items remains `UNCLAIMED`. Typically, unclaimed payouts can occur due to:

* Incorrect recipient details such as email address or mobile number.
* Unverified email addresses.
* Unaccepted payments in the recipient's PayPal account.

Track and resolve unclaimed payouts promptly to avoid delays and improve the payment success rate. If not, these payouts expire in 30 days, and PayPal automatically returns the money to your PayPal account.

## Track unclaimed payouts [#track-unclaimed-payouts]

[Download the activity report](/payouts/use-payouts/view-transactions#generate-activity-report) to view the details of the payout items. To view the unclaimed payouts, filter the status column for `UNCLAIMED`.

## Resolve unclaimed payouts [#resolve-unclaimed-payouts]

Verify recipient details, such as email address and phone number.

1. If the recipient details are incorrect:
   1. [Cancel the payout item](/payouts/use-payouts/cancel-reverse-payouts).
   2. [Create a new payout](/api/payouts#1-create-payout-batch) with the correct recipient information.
2. If the recipient details are correct:
   1. Contact the recipient to verify their email address and phone number.
   2. If the recipient has not verified their email address, notify them to confirm it.
   3. If the recipient has not accepted the payment, notify your recipient to log in to their PayPal account and accept the payment.

## Best practices to reduce unclaimed payouts [#best-practices-to-reduce-unclaimed-payouts]

* Validate recipient data before initiating payouts.
* Notify payout timelines to recipients.
* Monitor payout statuses regularly to track and resolve issues.
