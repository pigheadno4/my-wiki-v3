<!-- Source URL: https://docs.stripe.com/api/external_account_bank_accounts/delete -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Delete a bank account

You can delete destination bank accounts from a connected account where [account.controller.requirement_collection](https://docs.stripe.com/api/accounts/object.md#account_object-controller-requirement_collection) is `application` (includes [Custom accounts](https://docs.stripe.com/connect/custom-accounts.md)).

There are restrictions for deleting a bank account with `default_for_currency` set to true. You cannot delete a bank account if any of the following apply:

- The bank account’s `currency` is the same as the connected account’s [default_currency](https://docs.stripe.com/api/accounts/object.md#account_object-default_currency).
- There is another external account (card or bank account) with the same currency as the bank account.

To delete a bank account, you must first replace the default external account by setting `default_for_currency` with another external account in the same currency.

## Request

```curl
curl -X DELETE https://api.stripe.com/v1/accounts/{{ACCOUNT_ID}}/external_accounts/{{BANK_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "ba_1NAz2w2eZvKYlo2CgeR2w6yU",
  "object": "bank_account",
  "deleted": true
}
```

## Parameters

- `account_id` (string, required)
- `id` (string, required)
  Unique identifier for the external account to be deleted.

## Returns

Returns the deleted bank account object.
