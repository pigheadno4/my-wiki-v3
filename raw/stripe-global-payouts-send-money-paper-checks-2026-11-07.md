<!-- Source URL: https://docs.stripe.com/global-payouts/send-money/paper-checks -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Send payouts by paper check

Send payouts to your recipients by paper check with the Outbound Payments API.

Send a USD payout from your financial account to a recipient as a paper check. You can customize the check with a signature, a memo, and attachments.

For live requests, use a restricted API key with the required permissions. See [Use API keys](https://docs.stripe.com/global-payouts/send-money.md?dashboard-or-api=api#use-api-keys).

To send a paper check, save the check destination as a payout method, then create an outbound payment.

1. **Save the check destination**

   Create a `check_send` payout method using an [OutboundSetupIntent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md?api-version=preview) in the recipient’s context. Set the `Stripe-Context` header to the recipient account’s ID. If the recipient belongs to a connected account, use the connected account ID followed by `/` and the recipient account ID, such as `acct_111a/acct_111b`.

   Provide a US `mailing_address` with `line1`, `city`, `state`, and `postal_code`. Set `country` to `US`.

   > #### Payee name limit
   > 
   > You must provide a `payee_name` of at most 35 characters. Stripe prints this name on the check.

   ```curl
   curl -X POST https://api.stripe.com/v2/money_management/outbound_setup_intents \
     -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
     -H "Stripe-Version: 2026-10-28.preview" \
     -H "Stripe-Context: {{CONTEXT_ID}}" \
     --json '{
       "payout_method_data": {
           "type": "check_send",
           "check_send": {
               "payee_name": "Jenny Rosen",
               "mailing_address": {
                   "line1": "27 Fredrick Ave",
                   "city": "Brothers",
                   "state": "OR",
                   "postal_code": "97712",
                   "country": "US"
               }
           }
       }
     }'
   ```

   Save the response’s `payout_method.id` (`chksend_...`) to reuse for each check sent to that destination. A recipient can have multiple check payout methods.

2. **Send the check**

   Set `to.payout_method` to the saved `chksend_...` ID and provide a sender signature in `to.payout_method_options.check_send.signature`. You must provide a signature of at most 30 characters.

   The `memo` and `shipping_speed` parameters under `to.payout_method_options.check_send` are optional. Stripe prints both the signature and memo on the check.

   ```curl
   curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
     -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
     -H "Stripe-Version: 2026-10-28.preview" \
     --json '{
       "from": {
           "financial_account": "{{FINANCIALACCOUNTID_ID}}",
           "currency": "usd"
       },
       "to": {
           "recipient": "{{ACCOUNTIDGLOBALPAYOUTS_ID}}",
           "payout_method": "chksend_...",
           "payout_method_options": {
               "check_send": {
                   "signature": "Jenny Rosen",
                   "memo": "Streamer earnings",
                   "shipping_speed": "standard"
               }
           }
       },
       "amount": {
           "value": 1999,
           "currency": "usd"
       },
       "description": "Streamer earnings"
     }'
   ```

## Add attachments to a paper check

You can include a PDF attachment with a paper check, such as an invoice or receipt. Stripe supports PDF files only. The maximum page count depends on the shipping speed: 5 pages for standard shipping and 50 pages for priority shipping.

Upload the file with the [Files API](https://docs.stripe.com/api/files.md) and set `purpose` to `check_send_attachment`. You must include the `Stripe-Account` header and set it to the connected account ID that owns the financial account.

```bash
curl https://files.stripe.com/v1/files \
  -u "{{SECRET_KEY}}:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -F purpose=check_send_attachment \
  -F "file=@/path/to/document.pdf"
```

Pass the returned file ID in `to.payout_method_options.check_send.attachment_file` when you create the outbound payment.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.preview" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIALACCOUNTID_ID}}",
        "currency": "usd"
    },
    "to": {
        "recipient": "{{ACCOUNTIDGLOBALPAYOUTS_ID}}",
        "payout_method": "chksend_...",
        "payout_method_options": {
            "check_send": {
                "signature": "Jenny Rosen",
                "memo": "Streamer earnings",
                "shipping_speed": "standard",
                "attachment_file": "{{FILE_ID}}"
            }
        }
    },
    "amount": {
        "value": 1999,
        "currency": "usd"
    },
    "description": "Streamer earnings"
  }'
```
