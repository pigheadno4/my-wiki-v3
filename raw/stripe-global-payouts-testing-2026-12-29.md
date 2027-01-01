<!-- Source URL: https://docs.stripe.com/global-payouts/testing -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Test payouts

Learn how to test Global Payouts in a sandbox environment.

To confirm your integration works, test funding and sending payouts in a [sandbox](https://docs.stripe.com/sandboxes.md) before using live mode. Sandbox transactions don’t move real money or affect your live account.

For API requests, use your sandbox API key and objects created in the same sandbox. Stripe provides `test_helpers` API endpoints to simulate external events, such as receiving a bank transfer, that you can’t initiate through the API in live mode.

## Use API keys

Sandbox secret keys work with the Global Payouts APIs, but full-access keys don’t work in live mode. For live requests, use a secret key with limited permissions. To get started, [create a secret key](https://dashboard.stripe.com/apikeys/create) and in **Start with a template**, under **Money movement**, select **Send payouts to recipients**.

The key needs these permissions. If you build a custom key, or the template doesn’t include one of them, add it before you create the key:

- `Recipient Configuration: Write`
- `Money Management Financial Accounts: Read`
- `Money Management Payout Methods: Write`
- `Money Management Outbound Payments: Write`
- `Money Management Payout Intents: Write`

## Sandboxes

In the Stripe Dashboard, go to a **Sandbox** to test functionality without affecting your live integration. Learn more about [Sandboxes](https://docs.stripe.com/sandboxes.md).

### Use sandbox API key

Use your sandbox’s secret key to test your integration. Keys associated with a sandbox can only operate on objects in that sandbox.

1. Navigate to **Developers**, and click [**API keys**](https://dashboard.stripe.com/apikeys).
2. Copy a sandbox secret key.

### Set up your sandbox 

1. In the Dashboard, click the account picker, and choose **Create sandbox**. If you have an existing sandbox, select that sandbox.
2. On the [Global Payouts](https://dashboard.stripe.com/global-payouts/onboarding) page, click **Get started** to begin testing.

You can exit the sandbox and return to your live mode account from the account picker.

### Additional sandboxes

You can create additional sandboxes using the instructions in [Set up your sandbox](https://docs.stripe.com/global-payouts/testing.md#set-up-your-sandbox). Additional sandboxes that you create don’t have payouts activated by default. To activate payouts, repeat step 2 in each sandbox.

## Fund your sandbox

You can use your sandbox financial account to test the [funding options](https://docs.stripe.com/treasury/add-funds.md) for Global Payouts.

### Send funds from your external bank account

Use the Dashboard or a test helper API with your sandbox API key to simulate receiving funds into your financial account from an external bank account.

If you don’t see a sandbox banner at the top of the Dashboard, use the account picker to select a sandbox to use.

#### Dashboard

1. On the [Balances](https://dashboard.stripe.com/balances) page, click **Add funds**.
2. Select the financial account to fund.
3. Select **Manually transfer from your bank account**, then click **Continue**.
4. In **Sandbox shortcut**, enter an amount, then click **Add money**.

#### API

Retrieve the FinancialAccount ID of your sandbox financial account using the [Financial Accounts API](https://docs.stripe.com/api/v2/money-management/financial-accounts.md) and your [sandbox API key](https://docs.stripe.com/keys.md). The FinancialAccount ID is prefixed with `fa_test_`.

```curl
curl https://api.stripe.com/v2/money_management/financial_accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Retrieve your sandbox financial addresses using the [Financial Addresses API](https://docs.stripe.com/api/v2/money-management/financial-addresses.md). The response returns all financial addresses associated with your sandbox financial account.

```curl
curl https://api.stripe.com/v2/money_management/financial_addresses \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

If you don’t have a sandbox financial address, create one. Set `type` to `bank_account`, and set `bank_account.currency` to the currency you want to receive. The response includes the FinancialAddress ID with the `finaddr_test_` prefix.

```curl
curl -X POST https://api.stripe.com/v2/money_management/financial_addresses \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
    "type": "bank_account",
    "bank_account": {
        "currency": "usd"
    }
  }'
```

In live mode, you fund a financial account by sending funds from your bank to its financial address. In a sandbox, use the [Credit a Financial Address test helper](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md) to simulate that incoming transfer without sending real money. Call it with the FinancialAddress ID and your sandbox API key. Set `network` to `ach` to fund in USD or `fps` to fund in GBP.

```curl
curl -X POST https://api.stripe.com/v2/money_management/test_helpers/financial_addresses/{{FINANCIAL_ADDRESS_ID}}/credit \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "amount": {
        "value": 2500,
        "currency": "usd"
    },
    "network": "ach"
  }'
```

The response confirms that Stripe accepted the sandbox credit.

```
{
  "object": "financial_address_credit_simulation",
  "status": "accepted",
  "livemode": false
}
```

### Pull funds from your external bank account (US only)

Stripe provides a test bank account that you can use to fund your account through the Dashboard or API. To enable the test bank account:

1. On the [Balances](https://dashboard.stripe.com/balances) page, click **Add funds**.
2. Select the financial account to add money to.
3. For the payment method, select **Linked bank account**, then select the default unverified test bank account. This option is only available in a sandbox.
4. When prompted, follow the steps to verify the bank account. Use the placeholder value provided during verification to finish setting up your first sandbox bank account.

After setup, follow the instructions to [pull funds from your external bank account in the Dashboard](https://docs.stripe.com/treasury/add-funds.md?dashboard-or-api=dashboard#pull-funds-into-your-financial-account-balance) using the test credentials in your sandbox, or [pull funds using the API](https://docs.stripe.com/treasury/add-funds.md?dashboard-or-api=api#pull-funds-into-your-financial-account-balance) using your sandbox API key.

## Transfer funds from your payments balance 

Use the Dashboard or API to create a test charge on your account using a [test card that bypasses your pending balance](https://docs.stripe.com/testing.md?testing-method=card-numbers#available-balance). The test charge settles immediately into the available balance to avoid simulated delays.

You can transfer funds following the instructions to [transfer funds from your payments balance](https://docs.stripe.com/treasury/add-funds.md#transfer-funds-stripe-balance-once).

## Create recipients and send payouts 

After enabling Global Payouts on your sandbox and funding the sandbox financial account, you can create recipients and send payouts to them. Use test payout credentials to test different scenarios in your sandboxes. You can’t use these test accounts in live mode.

### Test bank account numbers

If you’re in a sandbox, you can use `SM11AA` as the verification code.

The column names in these tables use each country’s local terms. When you create a payout method with the [Outbound Setup Intents API](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md), pass each value in the matching `payout_method_data.bank_account` field:

| Column | API field |
| --- | --- |
| Account number, Account, or IBAN | `account_number` |
| Routing number, Sort code, Bank code, or Transit number | `routing_number` |
| Branch number, Branch code, or Institution number | `branch_number` |

#### Recipient country - Albania

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAALTXXXX` | `AL35202111090000000001234567` | Payout succeeds. |
| `AAAAALTXXXX` | `AL45203212081330011330011330` | Payout fails with a `no_account` code. |
| `AAAAALTXXXX` | `AL31203212081330021330021330` | Payout fails with an `account_closed` code. |
| `AAAAALTXXXX` | `AL17203212081330031330031330` | Payout fails with a `insufficient_funds` code. |
| `AAAAALTXXXX` | `AL03203212081330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `AAAAALTXXXX` | `AL86203212081330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Algeria

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAADZDZXXX` | `00001234567890123456` | Payout succeeds. |
| `AAAADZDZXXX` | `00001001001111111116` | Payout fails with a `no_account` code. |
| `AAAADZDZXXX` | `00001001001111111113` | Payout fails with an `account_closed` code. |
| `AAAADZDZXXX` | `00001001002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAADZDZXXX` | `00001001003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAADZDZXXX` | `00001001004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Antigua and Barbuda

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAAGAGXYZ` | `005555555558` | Payout succeeds. |
| `AAAAAGAGXYZ` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAAGAGXYZ` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAAGAGXYZ` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAAGAGXYZ` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAAGAGXYZ` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Armenia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAAMNNXXX` | `00001234567` | Payout succeeds. |
| `AAAAAMNNXXX` | `11111111116` | Payout fails with a `no_account` code. |
| `AAAAAMNNXXX` | `11111111113` | Payout fails with an `account_closed` code. |
| `AAAAAMNNXXX` | `22222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAAMNNXXX` | `33333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAAMNNXXX` | `44444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Australia

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `110000` | `000123456` | Payout succeeds. |
| `110000` | `111111116` | Payout fails with a `no_account` code. |
| `110000` | `111111113` | Payout fails with an `account_closed` code. |
| `110000` | `222222227` | Payout fails with a `insufficient_funds` code. |
| `110000` | `333333335` | Payout fails with a `debit_not_authorized` code. |
| `110000` | `444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Austria

| IBAN | Behavior |
| --- | --- |
| `AT891400013300013300` | Payout succeeds. |
| `AT841400013300113300` | Payout fails with a `no_account` code. |
| `AT791400013300213300` | Payout fails with an `account_closed` code. |
| `AT741400013300313300` | Payout fails with a `insufficient_funds` code. |
| `AT691400013300413300` | Payout fails with a `debit_not_authorized` code. |
| `AT641400013300513300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - The Bahamas

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAABSNSXXX` | `0001234` | Payout succeeds. |
| `AAAABSNSXXX` | `1111116` | Payout fails with a `no_account` code. |
| `AAAABSNSXXX` | `1111113` | Payout fails with an `account_closed` code. |
| `AAAABSNSXXX` | `2222227` | Payout fails with a `insufficient_funds` code. |
| `AAAABSNSXXX` | `3333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABSNSXXX` | `4444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bahrain

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAABHBMXYZ` | `BH29BMAG1299123456BH00` | Payout succeeds. |
| `AAAABHBMXYZ` | `BH32ALSA13300113300113` | Payout fails with a `no_account` code. |
| `AAAABHBMXYZ` | `BH92ALSA13300213300213` | Payout fails with an `account_closed` code. |
| `AAAABHBMXYZ` | `BH55ALSA13300313300313` | Payout fails with a `insufficient_funds` code. |
| `AAAABHBMXYZ` | `BH18ALSA13300413300413` | Payout fails with a `debit_not_authorized` code. |
| `AAAABHBMXYZ` | `BH78ALSA13300513300513` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bangladesh

Use these details for payouts in BDT.

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `110000000` | `0000123456789` | Payout succeeds. |
| `110000000` | `0000000011116` | Payout fails with a `no_account` code. |
| `110000000` | `0000000011113` | Payout fails with an `account_closed` code. |
| `110000000` | `0000000022227` | Payout fails with a `insufficient_funds` code. |
| `110000000` | `0000000033335` | Payout fails with a `debit_not_authorized` code. |
| `110000000` | `0000000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Belgium

| IBAN | Behavior |
| --- | --- |
| `BE62510007547061` | Payout succeeds. |
| `BE37510133000133` | Payout fails with a `no_account` code. |
| `BE91510013002013` | Payout fails with an `account_closed` code. |
| `BE57510013003013` | Payout fails with a `insufficient_funds` code. |
| `BE23510013004013` | Payout fails with a `debit_not_authorized` code. |
| `BE86510013005013` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Benin

| IBAN | Behavior |
| --- | --- |
| `BJ66BJ0610100100144390000769` | Payout succeeds. |
| `BJ54BJ0610130010130010130010` | Payout fails with a `no_account` code. |
| `BJ43BJ0610130020130020130020` | Payout fails with an `account_closed` code. |
| `BJ32BJ0610130030130030130030` | Payout fails with a `insufficient_funds` code. |
| `BJ21BJ0610130040130040130040` | Payout fails with a `debit_not_authorized` code. |
| `BJ10BJ0610130050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bhutan

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABTBTXXX` | `0000123456789` | Payout succeeds. |
| `AAAABTBTXXX` | `0000000011116` | Payout fails with a `no_account` code. |
| `AAAABTBTXXX` | `0000000011113` | Payout fails with an `account_closed` code. |
| `AAAABTBTXXX` | `0000000022227` | Payout fails with a `insufficient_funds` code. |
| `AAAABTBTXXX` | `0000000033335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABTBTXXX` | `0000000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bolivia

Use these details for local bank payouts in BOB.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `999` | `000123000001` | Payout succeeds. |
| `999` | `000123000002` | Payout fails with a `no_account` code. |
| `999` | `000123000003` | Payout fails with an `account_closed` code. |
| `999` | `000123000004` | Payout fails with a `insufficient_funds` code. |
| `999` | `000123000005` | Payout fails with a `debit_not_authorized` code. |
| `999` | `000123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bosnia and Herzegovina

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABABAXXX` | `BA095520001234567812` | Payout succeeds. |
| `AAAABABAXXX` | `BA235520000130010130` | Payout fails with a `no_account` code. |
| `AAAABABAXXX` | `BA715520000130020130` | Payout fails with an `account_closed` code. |
| `AAAABABAXXX` | `BA225520000130030130` | Payout fails with a `insufficient_funds` code. |
| `AAAABABAXXX` | `BA705520000130040130` | Payout fails with a `debit_not_authorized` code. |
| `AAAABABAXXX` | `BA215520000130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Botswana

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABWBWXXX` | `012345678912` | Payout succeeds. |
| `AAAABWBWXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAABWBWXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAABWBWXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAABWBWXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABWBWXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Brunei

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABNBBXXX` | `0000123456789` | Payout succeeds. |
| `AAAABNBBXXX` | `0000000011116` | Payout fails with a `no_account` code. |
| `AAAABNBBXXX` | `0000000011113` | Payout fails with an `account_closed` code. |
| `AAAABNBBXXX` | `0000000022227` | Payout fails with a `insufficient_funds` code. |
| `AAAABNBBXXX` | `0000000033335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABNBBXXX` | `0000000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bulgaria

| IBAN | Behavior |
| --- | --- |
| `BG80BNBG96611020345678` | Payout succeeds. |
| `BG53BNBG96610130010130` | Payout fails with a `no_account` code. |
| `BG04BNBG96610130020130` | Payout fails with an `account_closed` code. |
| `BG52BNBG96610130030130` | Payout fails with a `insufficient_funds` code. |
| `BG03BNBG96610130040130` | Payout fails with a `debit_not_authorized` code. |
| `BG51BNBG96610130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Canada

| Transit number | Institution number | Account number | Behavior |
| --- | --- | --- | --- |
| `11000` | `000` | `000123456789` | Payout succeeds. |
| `11000` | `000` | `000111111116` | Payout fails with a `no_account` code. |
| `11000` | `000` | `000111111113` | Payout fails with an `account_closed` code. |
| `11000` | `000` | `000222222227` | Payout fails with a `insufficient_funds` code. |
| `11000` | `000` | `000333333335` | Payout fails with a `debit_not_authorized` code. |
| `11000` | `000` | `000444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Chile

Use these details for local bank payouts in CLP.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `999` | `000123000001` | Payout succeeds. |
| `999` | `000123000002` | Payout fails with a `no_account` code. |
| `999` | `000123000003` | Payout fails with an `account_closed` code. |
| `999` | `000123000004` | Payout fails with a `insufficient_funds` code. |
| `999` | `000123000005` | Payout fails with a `debit_not_authorized` code. |
| `999` | `000123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Costa Rica

| IBAN | Behavior |
| --- | --- |
| `CR04010212367856709123` | Payout succeeds. |
| `CR52011700000000123145` | Payout fails with a `no_account` code. |
| `CR25011700000000123146` | Payout fails with an `account_closed` code. |
| `CR95011700000000123147` | Payout fails with an `insufficient_funds` code. |
| `CR68011700000000123148` | Payout fails with a `debit_not_authorized` code. |
| `CR41011700000000123149` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Côte d'Ivoire

| IBAN | Behavior |
| --- | --- |
| `CI93CI0080111301134291200589` | Payout succeeds. |
| `CI36CI0080130010130010130010` | Payout fails with a `no_account` code. |
| `CI25CI0080130020130020130020` | Payout fails with an `account_closed` code. |
| `CI14CI0080130030130030130030` | Payout fails with a `insufficient_funds` code. |
| `CI03CI0080130040130040130040` | Payout fails with a `debit_not_authorized` code. |
| `CI89CI0080130050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Croatia

| IBAN | Behavior |
| --- | --- |
| `HR7624020064583467589` | Payout succeeds. |
| `HR2725000096983499248` | Payout fails with a `no_account` code. |
| `HR5724020060130020130` | Payout fails with an `account_closed` code. |
| `HR7424020060002222227` | Payout fails with a `insufficient_funds` code. |
| `HR5624020060130040130` | Payout fails with a `debit_not_authorized` code. |
| `HR0724020060130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Cyprus

| IBAN | Behavior |
| --- | --- |
| `CY17002001280000001200527600` | Payout succeeds. |
| `CY82002001280130010130010130` | Payout fails with a `no_account` code. |
| `CY68002001280130020130020130` | Payout fails with an `account_closed` code. |
| `CY54002001280130030130030130` | Payout fails with a `insufficient_funds` code. |
| `CY40002001280130040130040130` | Payout fails with a `debit_not_authorized` code. |
| `CY26002001280130050130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Czech Republic

| IBAN | Behavior |
| --- | --- |
| `CZ6508000000192000145399` | Payout succeeds. |
| `CZ7608000000190130010130` | Payout fails with a `no_account` code. |
| `CZ2708000000190130020130` | Payout fails with an `account_closed` code. |
| `CZ7508000000190130030130` | Payout fails with a `insufficient_funds` code. |
| `CZ2608000000190130040130` | Payout fails with a `debit_not_authorized` code. |
| `CZ7408000000190130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Denmark

| IBAN | Behavior |
| --- | --- |
| `DK5000400440116243` | Payout succeeds. |
| `DK8003450003179681` | Payout fails with a `no_account` code. |
| `DK4000400130020130` | Payout fails with an `account_closed` code. |
| `DK8800400130030130` | Payout fails with a `insufficient_funds` code. |
| `DK3900400130040130` | Payout fails with a `debit_not_authorized` code. |
| `DK8700400130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Dominican Republic

| Bank code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `999` | `001` | `000123456789` | Payout succeeds. |
| `999` | `001` | `001111111116` | Payout fails with a `no_account` code. |
| `999` | `001` | `001111111113` | Payout fails with an `account_closed` code. |
| `999` | `001` | `002222222227` | Payout fails with an `insufficient_funds` code. |
| `999` | `001` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `999` | `001` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ecuador

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAAECE1XXX` | `000123456789` | Payout succeeds. |
| `AAAAECE1XXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAECE1XXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAECE1XXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAECE1XXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAECE1XXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Egypt

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAEGCCXXX` | `EG800002000156789012345180002` | Payout succeeds. |
| `AAAAEGCCXXX` | `EG020002000100000000000123101` | Payout fails with a `no_account` code. |
| `AAAAEGCCXXX` | `EG720002000100000000000123102` | Payout fails with an `account_closed` code. |
| `AAAAEGCCXXX` | `EG450002000100000000000123103` | Payout fails with an `insufficient_funds` code. |
| `AAAAEGCCXXX` | `EG180002000100000000000123104` | Payout fails with a `debit_not_authorized` code. |
| `AAAAEGCCXXX` | `EG880002000100000000000123105` | Payout fails with an `invalid_currency` code. |

#### Recipient country - El Salvador

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAASVS1XXX` | `SV44BCIE12345678901234567890` | Payout succeeds. |
| `AAAASVS1XXX` | `SV59BCIE01300101300101300101` | Payout fails with a `no_account` code. |
| `AAAASVS1XXX` | `SV46BCIE01300201300201300201` | Payout fails with an `account_closed` code. |
| `AAAASVS1XXX` | `SV33BCIE01300301300301300301` | Payout fails with a `insufficient_funds` code. |
| `AAAASVS1XXX` | `SV20BCIE01300401300401300401` | Payout fails with a `debit_not_authorized` code. |
| `AAAASVS1XXX` | `SV07BCIE01300501300501300501` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Estonia

| IBAN | Behavior |
| --- | --- |
| `EE382200221020145685` | Payout succeeds. |
| `EE762200221020145680` | Payout fails with a `no_account` code. |
| `EE532200013002013002` | Payout fails with an `account_closed` code. |
| `EE672200000002222227` | Payout fails with a `insufficient_funds` code. |
| `EE932200013004013004` | Payout fails with a `debit_not_authorized` code. |
| `EE162200013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ethiopia

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAAETETXXX` | `0000000012345` | Payout succeeds. |
| `AAAAETETXXX` | `0011111111112` | Payout fails with a `no_account` code. |
| `AAAAETETXXX` | `0022222222223` | Payout fails with an `account_closed` code. |
| `AAAAETETXXX` | `0033333333334` | Payout fails with a `insufficient_funds` code. |
| `AAAAETETXXX` | `0044444444445` | Payout fails with a `debit_not_authorized` code. |
| `AAAAETETXXX` | `0055555555556` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Finland

| IBAN | Behavior |
| --- | --- |
| `FI2112345600000785` | Payout succeeds. |
| `FI9112345600000786` | Payout fails with a `no_account` code. |
| `FI1012345601300201` | Payout fails with an `account_closed` code. |
| `FI6712345602222227` | Payout fails with a `insufficient_funds` code. |
| `FI4212345601300401` | Payout fails with a `debit_not_authorized` code. |
| `FI5812345601300501` | Payout fails with an `invalid_currency` code. |

#### Recipient country - France

| IBAN | Behavior |
| --- | --- |
| `FR1420041010050500013M02606` | Payout succeeds. |
| `FR8420041010050500013M02607` | Payout fails with a `no_account` code. |
| `FR2720041010050130020130020` | Payout fails with an `account_closed` code. |
| `FR9720041010050000002222227` | Payout fails with a `insufficient_funds` code. |
| `FR3920041010050130040130040` | Payout fails with a `debit_not_authorized` code. |
| `FR4520041010050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Gabon

Use these details for payouts in XAF.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `AAAAGAGAXXX` | `00001234567890123000001` | Payout succeeds. |
| `AAAAGAGAXXX` | `00001234567890123000002` | Payout fails with a `no_account` code. |
| `AAAAGAGAXXX` | `00001234567890123000003` | Payout fails with an `account_closed` code. |
| `AAAAGAGAXXX` | `00001234567890123000004` | Payout fails with a `insufficient_funds` code. |
| `AAAAGAGAXXX` | `00001234567890123000005` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGAGAXXX` | `00001234567890123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Gambia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAGMGMXYZ` | `000123000456000789` | Payout succeeds. |
| `AAAAGMGMXYZ` | `001000111000111116` | Payout fails with a `no_account` code. |
| `AAAAGMGMXYZ` | `001000111000111113` | Payout fails with an `account_closed` code. |
| `AAAAGMGMXYZ` | `002000222000222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAGMGMXYZ` | `003000333000333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGMGMXYZ` | `004000444000444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Germany

| IBAN | Behavior |
| --- | --- |
| `DE89370400440532013000` | Payout succeeds. |
| `DE97370400440130010130` | Payout fails with a `no_account` code. |
| `DE48370400440130020130` | Payout fails with an `account_closed` code. |
| `DE96370400440130030130` | Payout fails with a `insufficient_funds` code. |
| `DE47370400440130040130` | Payout fails with a `debit_not_authorized` code. |
| `DE95370400440130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ghana

Use these details for wire payouts in GHS.

| Sort code | Account number | Behavior |
| --- | --- | --- |
| `022112` | `000000170001` | Payout succeeds. |
| `022112` | `000000170002` | Payout fails with a `no_account` code. |
| `022112` | `000000170003` | Payout fails with an `account_closed` code. |
| `022112` | `000000170004` | Payout fails with a `insufficient_funds` code. |
| `022112` | `000000170005` | Payout fails with a `debit_not_authorized` code. |
| `022112` | `000000170006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Greece

| IBAN | Behavior |
| --- | --- |
| `GR1601101250000000012300695` | Payout succeeds. |
| `GR3301101250130010130010130` | Payout fails with a `no_account` code. |
| `GR1901101250130020130020130` | Payout fails with an `account_closed` code. |
| `GR0501101250130030130030130` | Payout fails with a `insufficient_funds` code. |
| `GR8801101250130040130040130` | Payout fails with a `debit_not_authorized` code. |
| `GR7401101250130050130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Guatemala

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAGTGCXYZ` | `GT82TRAJ01020000001210029690` | Payout succeeds. |
| `AAAAGTGCXYZ` | `GT49TRAJ01000000000000123121` | Payout fails with a `no_account` code. |
| `AAAAGTGCXYZ` | `GT22TRAJ01000000000000123122` | Payout fails with an `account_closed` code. |
| `AAAAGTGCXYZ` | `GT92TRAJ01000000000000123123` | Payout fails with a `insufficient_funds` code. |
| `AAAAGTGCXYZ` | `GT65TRAJ01000000000000123124` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGTGCXYZ` | `GT38TRAJ01000000000000123125` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Guyana

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `AAAAGYGGXYZ` | `00000000` | `000123456789` | Payout succeeds. |
| `AAAAGYGGXYZ` | `00000000` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAGYGGXYZ` | `00000000` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAGYGGXYZ` | `00000000` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAGYGGXYZ` | `00000000` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGYGGXYZ` | `00000000` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Honduras

Use these details for payouts in HNL.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `BCCHHTTEXXX` | `006789000001` | Payout succeeds. |
| `BCCHHTTEXXX` | `006789000002` | Payout fails with a `no_account` code. |
| `BCCHHTTEXXX` | `006789000003` | Payout fails with an `account_closed` code. |
| `BCCHHTTEXXX` | `006789000004` | Payout fails with a `insufficient_funds` code. |
| `BCCHHTTEXXX` | `006789000005` | Payout fails with a `debit_not_authorized` code. |
| `BCCHHTTEXXX` | `006789000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Hong Kong

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `110` | `000` | `000123-456` | Payout succeeds. |
| `110` | `000` | `111111-116` | Payout fails with a `no_account` code. |
| `110` | `000` | `111111-113` | Payout fails with an `account_closed` code. |
| `110` | `000` | `222222-227` | Payout fails with a `insufficient_funds` code. |
| `110` | `000` | `333333-335` | Payout fails with a `debit_not_authorized` code. |
| `110` | `000` | `444444-440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Hungary

| IBAN | Behavior |
| --- | --- |
| `HU42117730161111101800000000` | Payout succeeds. |
| `HU38117730101300101300101300` | Payout fails with a `no_account` code. |
| `HU92117730101300201300201300` | Payout fails with an `account_closed` code. |
| `HU49117730101300301300301300` | Payout fails with a `insufficient_funds` code. |
| `HU06117730101300401300401300` | Payout fails with a `debit_not_authorized` code. |
| `HU60117730101300501300501300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Iceland

| IBAN | Behavior |
| --- | --- |
| `IS140159260076545510730339` | Payout succeeds. |
| `IS210159260130010130010130` | Payout fails with a `no_account` code. |
| `IS070159260130020130020130` | Payout fails with an `account_closed` code. |
| `IS900159260130030130030130` | Payout fails with a `insufficient_funds` code. |
| `IS760159260130040130040130` | Payout fails with a `debit_not_authorized` code. |
| `IS620159260130050130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - India

| Routing number | Account | Behavior |
| --- | --- | --- |
| `HDFC0000261` | `000123456789` | Payout succeeds. |
| `HDFC0000261` | `001111111116` | Payout fails with a `no_account` code. |
| `HDFC0000261` | `001111111113` | Payout fails with an `account_closed` code. |
| `HDFC0000261` | `002222222227` | Payout fails with an `insufficient_funds` code. |
| `HDFC0000261` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `HDFC0000261` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Indonesia

| Routing number | Account | Behavior |
| --- | --- | --- |
| `000` | `000123456789` | Payout succeeds. |
| `000` | `001111111116` | Payout fails with a `no_account` code. |
| `000` | `001111111113` | Payout fails with an `account_closed` code. |
| `000` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `000` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `000` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ireland

| IBAN | Behavior |
| --- | --- |
| `IE29AIBK93115212345678` | Payout succeeds. |
| `IE02AIBK93115212345679` | Payout fails with a `no_account` code. |
| `IE50AIBK93115201300201` | Payout fails with an `account_closed` code. |
| `IE10AIBK93115202222227` | Payout fails with a `insufficient_funds` code. |
| `IE82AIBK93115201300401` | Payout fails with a `debit_not_authorized` code. |
| `IE98AIBK93115201300501` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Israel

| IBAN | Behavior |
| --- | --- |
| `IL620108000000099999999` | Payout succeeds. |
| `IL090108000130010130010` | Payout fails with a `no_account` code. |
| `IL150108000130020130020` | Payout fails with an `account_closed` code. |
| `IL210108000130030130030` | Payout fails with a `insufficient_funds` code. |
| `IL270108000130040130040` | Payout fails with a `debit_not_authorized` code. |
| `IL330108000130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Italy

| IBAN | Behavior |
| --- | --- |
| `IT40S0542811101000000123456` | Payout succeeds. |
| `IT60X0542811101000000123456` | Payout fails with a `no_account` code. |
| `IT47X0542811101013002013002` | Payout fails with an `account_closed` code. |
| `IT67X0542811101013003013003` | Payout fails with a `insufficient_funds` code. |
| `IT87X0542811101013004013004` | Payout fails with a `debit_not_authorized` code. |
| `IT10X0542811101013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Jamaica

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `111` | `00000` | `000123456789` | Payout succeeds. |
| `111` | `00000` | `001111111116` | Payout fails with a `no_account` code. |
| `111` | `00000` | `001111111113` | Payout fails with an `account_closed` code. |
| `111` | `00000` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `111` | `00000` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `111` | `00000` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Japan

| Bank code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `1100` | `000` | `0001234` | Payout succeeds. |
| `1100` | `000` | `1111116` | Payout fails with a `no_account` code. |
| `1100` | `000` | `1111113` | Payout fails with an `account_closed` code. |
| `1100` | `000` | `2222227` | Payout fails with an `insufficient_funds` code. |
| `1100` | `000` | `3333335` | Payout fails with a `debit_not_authorized` code. |
| `1100` | `000` | `4444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Jordan

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAJOJOXXX` | `JO32ABCJ0010123456789012345678` | Payout succeeds. |
| `AAAAJOJOXXX` | `JO94CBJO0010000000000131000302` | Payout fails with a `no_account` code. |
| `AAAAJOJOXXX` | `JO67CBJO0010000000000131000303` | Payout fails with an `account_closed` code. |
| `AAAAJOJOXXX` | `JO60CBJO0010000000000131001302` | Payout fails with a `insufficient_funds` code. |
| `AAAAJOJOXXX` | `JO24CBJO0010000000000131000301` | Payout fails with a `debit_not_authorized` code. |
| `AAAAJOJOXXX` | `JO51CBJO0010000000000131000300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Kenya

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `TESTKENAXXX` | `000123456789` | Payout succeeds. |
| `TESTKENAXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `TESTKENAXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `TESTKENAXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `TESTKENAXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `TESTKENAXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Kuwait

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAKWKWXYZ` | `KW81CBKU0000000000001234560101` | Payout succeeds. |
| `AAAAKWKWXYZ` | `KW47CBKU1330011330011330011330` | Payout fails with a `no_account` code. |
| `AAAAKWKWXYZ` | `KW08CBKU1330021330021330021330` | Payout fails with an `account_closed` code. |
| `AAAAKWKWXYZ` | `KW66CBKU1330031330031330031330` | Payout fails with a `insufficient_funds` code. |
| `AAAAKWKWXYZ` | `KW27CBKU1330041330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `AAAAKWKWXYZ` | `KW85CBKU1330051330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Laos

Use these details for wire payouts in LAK.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAALALAXXX` | `000123456789` | Payout succeeds. |
| `AAAALALAXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAALALAXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAALALAXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAALALAXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAALALAXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Latvia

| IBAN | Behavior |
| --- | --- |
| `LV37HABA1230011230011` | Payout succeeds. |
| `LV43HABA1230021230021` | Payout fails with a `no_account` code. |
| `LV49HABA1230031230031` | Payout fails with an `account_closed` code. |
| `LV55HABA1230041230041` | Payout fails with an `insufficient_funds` code. |
| `LV61HABA1230051230051` | Payout fails with a `debit_not_authorized` code. |
| `LV67HABA1230061230061` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Liechtenstein

| IBAN | Behavior |
| --- | --- |
| `LI0508800636123378777` | Payout succeeds. |
| `LI1208800143823175626` | Payout fails with a `no_account` code. |
| `LI1008800013002013002` | Payout fails with an `account_closed` code. |
| `LI2408800000002222227` | Payout fails with a `insufficient_funds` code. |
| `LI5008800013004013004` | Payout fails with a `debit_not_authorized` code. |
| `LI7008800013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Lithuania

| IBAN | Behavior |
| --- | --- |
| `LT121000011101001000` | Payout succeeds. |
| `LT821000011101001001` | Payout fails with a `no_account` code. |
| `LT561000001300201300` | Payout fails with an `account_closed` code. |
| `LT591000000002222227` | Payout fails with a `insufficient_funds` code. |
| `LT461000001300401300` | Payout fails with a `debit_not_authorized` code. |
| `LT411000001300501300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Luxembourg

| IBAN | Behavior |
| --- | --- |
| `LU280019400644750000` | Payout succeeds. |
| `LU980019400644750001` | Payout fails with a `no_account` code. |
| `LU200010130020130020` | Payout fails with an `account_closed` code. |
| `LU900010000002222227` | Payout fails with a `insufficient_funds` code. |
| `LU320010130040130040` | Payout fails with a `debit_not_authorized` code. |
| `LU380010130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Macao

Use these details for payouts in MOP.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMOMXXXX` | `0000000001234567897` | Payout succeeds. |
| `AAAAMOMXXXX` | `0000000111111111117` | Payout fails with a `no_account` code. |
| `AAAAMOMXXXX` | `0000000111111111133` | Payout fails with an `account_closed` code. |
| `AAAAMOMXXXX` | `0000000222222222224` | Payout fails with a `insufficient_funds` code. |
| `AAAAMOMXXXX` | `0000000333333333331` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMOMXXXX` | `0000000444444444448` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Madagascar

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAMGMGXXX` | `MG4800005000011234567890123` | Payout succeeds. |
| `AAAAMGMGXXX` | `MG0200005000011330011330011` | Payout fails with a `no_account` code. |
| `AAAAMGMGXXX` | `MG0800005000011330021330021` | Payout fails with an `account_closed` code. |
| `AAAAMGMGXXX` | `MG1400005000011330031330031` | Payout fails with a `insufficient_funds` code. |
| `AAAAMGMGXXX` | `MG2000005000011330041330041` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMGMGXXX` | `MG2600005000011330051330051` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Malaysia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `TESTMYKLXXX` | `000123456000` | Payout succeeds. |
| `TESTMYKLXXX` | `111111111116` | Payout fails with a `no_account` code. |
| `TESTMYKLXXX` | `111111111113` | Payout fails with an `account_closed` code. |
| `TESTMYKLXXX` | `222222222227` | Payout fails with a `insufficient_funds` code. |
| `TESTMYKLXXX` | `333333333335` | Payout fails with a `debit_not_authorized` code. |
| `TESTMYKLXXX` | `444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Malta

| IBAN | Behavior |
| --- | --- |
| `MT84MALT011000012345MTLCAST001S` | Payout succeeds. |
| `MT41MALT01100013001013001013001` | Payout fails with a `no_account` code. |
| `MT69MALT01100013002013002013002` | Payout fails with an `account_closed` code. |
| `MT97MALT01100013003013003013003` | Payout fails with a `insufficient_funds` code. |
| `MT28MALT01100013004013004013004` | Payout fails with a `debit_not_authorized` code. |
| `MT56MALT01100013005013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mauritius

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMUMUXYZ` | `MU84BOMM0101000000000133001MUR` | Payout succeeds. |
| `AAAAMUMUXYZ` | `MU34BOMM0101000000000133002MUR` | Payout fails with a `no_account` code. |
| `AAAAMUMUXYZ` | `MU81BOMM0101000000000133003MUR` | Payout fails with an `account_closed` code. |
| `AAAAMUMUXYZ` | `MU31BOMM0101000000000133004MUR` | Payout fails with a `insufficient_funds` code. |
| `AAAAMUMUXYZ` | `MU78BOMM0101000000000133005MUR` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMUMUXYZ` | `MU28BOMM0101000000000133006MUR` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mexico

| Account number | Behavior |
| --- | --- |
| `012001123456789014` | Payout succeeds. |
| `012001222222222224` | Payout fails with a `no_account` code. |
| `012003987654321094` | Payout fails with an `account_closed` code. |
| `012456777777777777` | Payout fails with a `insufficient_funds` code. |
| `012999202312010012` | Payout fails with a `debit_not_authorized` code. |
| `012123555555555556` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Moldova

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMDMDXXX` | `MD07AG123456789012345678` | Payout succeeds. |
| `AAAAMDMDXXX` | `MD26BE133001133001133001` | Payout fails with a `no_account` code. |
| `AAAAMDMDXXX` | `MD54BE133002133002133002` | Payout fails with an `account_closed` code. |
| `AAAAMDMDXXX` | `MD82BE133003133003133003` | Payout fails with a `insufficient_funds` code. |
| `AAAAMDMDXXX` | `MD13BE133004133004133004` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMDMDXXX` | `MD41BE133005133005133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Monaco

| IBAN | Behavior |
| --- | --- |
| `MC5810096180790123456789085` | Payout succeeds. |
| `MC2912448610881330011330011` | Payout fails with a `no_account` code. |
| `MC3512448610881330021330021` | Payout fails with an `account_closed` code. |
| `MC4112448610881330031330031` | Payout fails with an `insufficient_funds` code. |
| `MC4712448610881330041330041` | Payout fails with a `debit_not_authorized` code. |
| `MC5312448610881330051330051` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mongolia

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAAMNUBXXX` | `0002222001` | Payout succeeds. |
| `AAAAMNUBXXX` | `0002222002` | Payout fails with a `no_account` code. |
| `AAAAMNUBXXX` | `0002222003` | Payout fails with an `account_closed` code. |
| `AAAAMNUBXXX` | `0002222004` | Payout fails with a `insufficient_funds` code. |
| `AAAAMNUBXXX` | `0002222005` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMNUBXXX` | `0002222006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Morocco

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAMAMAXXX` | `MA64011519000001205000534921` | Payout succeeds. |
| `AAAAMAMAXXX` | `MA87005133001133001133001133` | Payout fails with a `no_account` code. |
| `AAAAMAMAXXX` | `MA54005133002133002133002133` | Payout fails with an `account_closed` code. |
| `AAAAMAMAXXX` | `MA21005133003133003133003133` | Payout fails with a `insufficient_funds` code. |
| `AAAAMAMAXXX` | `MA85005133004133004133004133` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMAMAXXX` | `MA52005133005133005133005133` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mozambique

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMZMXXXX` | `001234567890123456789` | Payout succeeds. |
| `AAAAMZMXXXX` | `000000111111111111116` | Payout fails with a `no_account` code. |
| `AAAAMZMXXXX` | `000000111111111111113` | Payout fails with an `account_closed` code. |
| `AAAAMZMXXXX` | `000000222222222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAMZMXXXX` | `000000333333333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMZMXXXX` | `000000444444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Namibia

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAANANXXYZ` | `000123456789` | Payout succeeds. |
| `AAAANANXXYZ` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAANANXXYZ` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAANANXXYZ` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAANANXXYZ` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAANANXXYZ` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Netherlands

| IBAN | Behavior |
| --- | --- |
| `NL39RABO0300065264` | Payout succeeds. |
| `NL91ABNA0417164300` | Payout fails with a `no_account` code. |
| `NL10RABO0130020130` | Payout fails with an `account_closed` code. |
| `NL03RABO1330011330` | Payout fails with a `insufficient_funds` code. |
| `NL09RABO0130040130` | Payout fails with a `debit_not_authorized` code. |
| `NL57RABO0130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - New Zealand

| Account number | Behavior |
| --- | --- |
| `1100000000000010` | Payout succeeds. |
| `1100001111111016` | Payout fails with a `no_account` code. |
| `1100001111111013` | Payout fails with an `account_closed` code. |
| `1100002222222027` | Payout fails with a `insufficient_funds` code. |
| `1100003333333035` | Payout fails with a `debit_not_authorized` code. |
| `1100004444444040` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Nicaragua

Use these details for payouts in NIO.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `BBBONXXX` | `0012340001` | Payout succeeds. |
| `BBBONXXX` | `0012340002` | Payout fails with a `no_account` code. |
| `BBBONXXX` | `0012340003` | Payout fails with an `account_closed` code. |
| `BBBONXXX` | `0012340004` | Payout fails with a `insufficient_funds` code. |
| `BBBONXXX` | `0012340005` | Payout fails with a `debit_not_authorized` code. |
| `BBBONXXX` | `0012340006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Nigeria

Use these details for wire payouts in NGN.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAANGLAXXX` | `0000170001` | Payout succeeds. |
| `AAAANGLAXXX` | `0000170002` | Payout fails with a `no_account` code. |
| `AAAANGLAXXX` | `0000170003` | Payout fails with an `account_closed` code. |
| `AAAANGLAXXX` | `0000170004` | Payout fails with a `insufficient_funds` code. |
| `AAAANGLAXXX` | `0000170005` | Payout fails with a `debit_not_authorized` code. |
| `AAAANGLAXXX` | `0000170006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - North Macedonia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMK2XXXX` | `MK49250120000058907` | Payout succeeds. |
| `AAAAMK2XXXX` | `MK61320133001133001` | Payout fails with a `no_account` code. |
| `AAAAMK2XXXX` | `MK81320133002133002` | Payout fails with an `account_closed` code. |
| `AAAAMK2XXXX` | `MK04320133003133003` | Payout fails with a `insufficient_funds` code. |
| `AAAAMK2XXXX` | `MK24320133004133004` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMK2XXXX` | `MK44320133005133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Norway

| IBAN | Behavior |
| --- | --- |
| `NO9386011117947` | Payout succeeds. |
| `NO6686011117948` | Payout fails with a `no_account` code. |
| `NO9286010130020` | Payout fails with an `account_closed` code. |
| `NO2631081330011` | Payout fails with a `insufficient_funds` code. |
| `NO3786010130040` | Payout fails with a `debit_not_authorized` code. |
| `NO5886010130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Oman

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAOMOMXXX` | `000123456789` | Payout succeeds. |
| `AAAAOMOMXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAOMOMXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAOMOMXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAOMOMXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAOMOMXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Pakistan

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAPKKAXXX` | `PK36SCBL0000001123456702` | Payout succeeds. |
| `AAAAPKKAXXX` | `PK66SCBL0000000000123121` | Payout fails with a `no_account` code. |
| `AAAAPKKAXXX` | `PK39SCBL0000000000123122` | Payout fails with an `account_closed` code. |
| `AAAAPKKAXXX` | `PK12SCBL0000000000123123` | Payout fails with an `insufficient_funds` code. |
| `AAAAPKKAXXX` | `PK82SCBL0000000000123124` | Payout fails with a `debit_not_authorized` code. |
| `AAAAPKKAXXX` | `PK55SCBL0000000000123125` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Panama

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAPAPAXXX` | `000123456789` | Payout succeeds. |
| `AAAAPAPAXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAPAPAXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAPAPAXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAPAPAXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAPAPAXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Paraguay

Use these details for local bank payouts in PYG.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `0` | `0567890123000001` | Payout succeeds. |
| `0` | `0567890123000002` | Payout fails with a `no_account` code. |
| `0` | `0567890123000003` | Payout fails with an `account_closed` code. |
| `0` | `0567890123000004` | Payout fails with a `insufficient_funds` code. |
| `0` | `0567890123000005` | Payout fails with a `debit_not_authorized` code. |
| `0` | `0567890123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Peru

| Account number | Behavior |
| --- | --- |
| `99934500012345670024` | Payout succeeds. |
| `99934500012345670122` | Payout fails with a `no_account` code. |
| `99934500012345670220` | Payout fails with an `account_closed` code. |
| `99934500012345670328` | Payout fails with a `insufficient_funds` code. |
| `99934500012345670426` | Payout fails with a `debit_not_authorized` code. |
| `99934500012345670523` | Payout fails with an `invalid_currency` code. |

#### Recipient country - The Philippines

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `BCDEFGHI123` | `01567890123456789` | Payout succeeds. |
| `BCDEFGHI123` | `45111111111111116` | Payout fails with a `no_account` code. |
| `BCDEFGHI123` | `45111111111111113` | Payout fails with an `account_closed` code. |
| `BCDEFGHI123` | `45222222222222227` | Payout fails with a `insufficient_funds` code. |
| `BCDEFGHI123` | `45333333333333335` | Payout fails with a `debit_not_authorized` code. |
| `BCDEFGHI123` | `45444444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Poland

| IBAN | Behavior |
| --- | --- |
| `PL42167010431330001330001330` | Payout succeeds. |
| `PL28167010431330011330011330` | Payout fails with a `no_account` code. |
| `PL14167010431330021330021330` | Payout fails with an `account_closed` code. |
| `PL97167010431330031330031330` | Payout fails with a `insufficient_funds` code. |
| `PL83167010431330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `PL69167010431330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Portugal

| IBAN | Behavior |
| --- | --- |
| `PT03003203471330001330001` | Payout succeeds. |
| `PT09003203471330011330011` | Payout fails with a `no_account` code. |
| `PT15003203471330021330021` | Payout fails with an `account_closed` code. |
| `PT21003203471330031330031` | Payout fails with a `insufficient_funds` code. |
| `PT27003203471330041330041` | Payout fails with a `debit_not_authorized` code. |
| `PT33003203471330051330051` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Qatar

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAQAQAXXX` | `QA87CITI123456789012345678901` | Payout succeeds. |
| `AAAAQAQAXXX` | `QA13BNPA133001133001133001133` | Payout fails with a `no_account` code. |
| `AAAAQAQAXXX` | `QA77BNPA133002133002133002133` | Payout fails with an `account_closed` code. |
| `AAAAQAQAXXX` | `QA44BNPA133003133003133003133` | Payout fails with a `insufficient_funds` code. |
| `AAAAQAQAXXX` | `QA11BNPA133004133004133004133` | Payout fails with a `debit_not_authorized` code. |
| `AAAAQAQAXXX` | `QA75BNPA133005133005133005133` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Romania

| IBAN | Behavior |
| --- | --- |
| `RO15BACX1330001330001330` | Payout succeeds. |
| `RO98BACX1330011330011330` | Payout fails with a `no_account` code. |
| `RO84BACX1330021330021330` | Payout fails with an `account_closed` code. |
| `RO70BACX1330031330031330` | Payout fails with a `insufficient_funds` code. |
| `RO56BACX1330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `RO42BACX1330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Rwanda

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAARWRWXXX` | `000123456789` | Payout succeeds. |
| `AAAARWRWXXX` | `111111111116` | Payout fails with a `no_account` code. |
| `AAAARWRWXXX` | `111111111113` | Payout fails with an `account_closed` code. |
| `AAAARWRWXXX` | `222222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAARWRWXXX` | `333333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAARWRWXXX` | `444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Saint Lucia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAALCLCXYZ` | `000123456789` | Payout succeeds. |
| `AAAALCLCXYZ` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAALCLCXYZ` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAALCLCXYZ` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAALCLCXYZ` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAALCLCXYZ` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - San Marino

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAASMSMXXX` | `SM82X0326209800000000000001` | Payout succeeds. |
| `AAAASMSMXXX` | `SM55X0326209800000000000002` | Payout fails with a `no_account` code. |
| `AAAASMSMXXX` | `SM28X0326209800000000000003` | Payout fails with an `account_closed` code. |
| `AAAASMSMXXX` | `SM98X0326209800000000000004` | Payout fails with an `insufficient_funds` code. |
| `AAAASMSMXXX` | `SM71X0326209800000000000005` | Payout fails with a `debit_not_authorized` code. |
| `AAAASMSMXXX` | `SM44X0326209800000000000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Senegal

| IBAN | Behavior |
| --- | --- |
| `SN08SN0100152000048500003035` | Payout succeeds. |
| `SN44SN0100130010130010130010` | Payout fails with a `no_account` code. |
| `SN33SN0100130020130020130020` | Payout fails with an `account_closed` code. |
| `SN22SN0100130030130030130030` | Payout fails with a `insufficient_funds` code. |
| `SN11SN0100130040130040130040` | Payout fails with a `debit_not_authorized` code. |
| `SN97SN0100130050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Serbia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `TESTSERBXXX` | `RS35105008123123123173` | Payout succeeds. |
| `TESTSERBXXX` | `RS36105013001013001013` | Payout fails with a `no_account` code. |
| `TESTSERBXXX` | `RS54105013002013002013` | Payout fails with an `account_closed` code. |
| `TESTSERBXXX` | `RS72105013003013003013` | Payout fails with a `insufficient_funds` code. |
| `TESTSERBXXX` | `RS90105013004013004013` | Payout fails with a `debit_not_authorized` code. |
| `TESTSERBXXX` | `RS11105013005013005013` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Singapore

| Bank code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `1100` | `000` | `000123456` | Payout succeeds. |
| `1100` | `000` | `111111116` | Payout fails with a `no_account` code. |
| `1100` | `000` | `111111113` | Payout fails with an `account_closed` code. |
| `1100` | `000` | `222222227` | Payout fails with a `insufficient_funds` code. |
| `1100` | `000` | `333333335` | Payout fails with a `debit_not_authorized` code. |
| `1100` | `000` | `444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Slovakia

| IBAN | Behavior |
| --- | --- |
| `SK6383501330001330001330` | Payout succeeds. |
| `SK4983501330011330011330` | Payout fails with a `no_account` code. |
| `SK3583501330021330021330` | Payout fails with an `account_closed` code. |
| `SK2183501330031330031330` | Payout fails with a `insufficient_funds` code. |
| `SK0783501330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `SK9083501330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Slovenia

| IBAN | Behavior |
| --- | --- |
| `SI15290000000133000` | Payout succeeds. |
| `SI85290000000133001` | Payout fails with a `no_account` code. |
| `SI58290000000133002` | Payout fails with an `account_closed` code. |
| `SI31290000000133003` | Payout fails with a `insufficient_funds` code. |
| `SI04290000000133004` | Payout fails with a `debit_not_authorized` code. |
| `SI74290000000133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - South Africa

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `ZAZAZAZAXXX` | `000001234` | Payout succeeds. |
| `ZAZAZAZAXXX` | `000011116` | Payout fails with a `no_account` code. |
| `ZAZAZAZAXXX` | `000011113` | Payout fails with an `account_closed` code. |
| `ZAZAZAZAXXX` | `000022227` | Payout fails with a `insufficient_funds` code. |
| `ZAZAZAZAXXX` | `000033335` | Payout fails with a `debit_not_authorized` code. |
| `ZAZAZAZAXXX` | `000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Spain

| IBAN | Behavior |
| --- | --- |
| `ES5720590700133000133000` | Payout succeeds. |
| `ES7720590700133001133001` | Payout fails with a `no_account` code. |
| `ES9720590700133002133002` | Payout fails with an `account_closed` code. |
| `ES2020590700133003133003` | Payout fails with a `insufficient_funds` code. |
| `ES4020590700133004133004` | Payout fails with a `debit_not_authorized` code. |
| `ES6020590700133005133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Sri Lanka

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `AAAALKLXXXX` | `7010999` | `0000012345` | Payout succeeds. |
| `AAAALKLXXXX` | `7010999` | `0011111112` | Payout fails with a `no_account` code. |
| `AAAALKLXXXX` | `7010999` | `0022222223` | Payout fails with an `account_closed` code. |
| `AAAALKLXXXX` | `7010999` | `0033333334` | Payout fails with a `insufficient_funds` code. |
| `AAAALKLXXXX` | `7010999` | `0044444445` | Payout fails with a `debit_not_authorized` code. |
| `AAAALKLXXXX` | `7010999` | `0055555556` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Sweden

| IBAN | Behavior |
| --- | --- |
| `SE3550000000054910000003` | Payout succeeds. |
| `SE0850000000054910000004` | Payout fails with a `no_account` code. |
| `SE6750001300201300201300` | Payout fails with an `account_closed` code. |
| `SE0550013300113300113300` | Payout fails with a `insufficient_funds` code. |
| `SE7850001300401300401300` | Payout fails with a `debit_not_authorized` code. |
| `SE3550001300501300501300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Switzerland

| IBAN | Behavior |
| --- | --- |
| `CH7308827000000133000` | Payout succeeds. |
| `CH4608827000000133001` | Payout fails with a `no_account` code. |
| `CH1908827000000133002` | Payout fails with an `account_closed` code. |
| `CH8908827000000133003` | Payout fails with a `insufficient_funds` code. |
| `CH6208827000000133004` | Payout fails with a `debit_not_authorized` code. |
| `CH3508827000000133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Taiwan

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAATWTXXXX` | `0001234567` | Payout succeeds. |
| `AAAATWTXXXX` | `1111111116` | Payout fails with a `no_account` code. |
| `AAAATWTXXXX` | `1111111113` | Payout fails with an `account_closed` code. |
| `AAAATWTXXXX` | `2222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAATWTXXXX` | `3333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAATWTXXXX` | `4444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Tanzania

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAATZTXXXX` | `0000123456789` | Payout succeeds. |
| `AAAATZTXXXX` | `1111111111166` | Payout fails with a `no_account` code. |
| `AAAATZTXXXX` | `111111111133` | Payout fails with an `account_closed` code. |
| `AAAATZTXXXX` | `2222222222278` | Payout fails with a `insufficient_funds` code. |
| `AAAATZTXXXX` | `33333333333569` | Payout fails with a `debit_not_authorized` code. |
| `AAAATZTXXXX` | `4444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Thailand

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `999` | `0001` | `000123456789` | Payout succeeds. |
| `999` | `0001` | `001111111116` | Payout fails with a `no_account` code. |
| `999` | `0001` | `001111111113` | Payout fails with an `account_closed` code. |
| `999` | `0001` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `999` | `0001` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `999` | `0001` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Trinidad and Tobago

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `999` | `00001` | `00567890123456789` | Payout succeeds. |
| `999` | `00001` | `00111111111111116` | Payout fails with a `no_account` code. |
| `999` | `00001` | `00111111111111113` | Payout fails with an `account_closed` code. |
| `999` | `00001` | `00222222222222227` | Payout fails with a `insufficient_funds` code. |
| `999` | `00001` | `00333333333333335` | Payout fails with a `debit_not_authorized` code. |
| `999` | `00001` | `00444444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Tunisia

| IBAN | Behavior |
| --- | --- |
| `TN5904018104004942712345` | Payout succeeds. |
| `TN9604018013001013001013` | Payout fails with a `no_account` code. |
| `TN1704018013002013002013` | Payout fails with an `account_closed` code. |
| `TN3504018013003013003013` | Payout fails with a `insufficient_funds` code. |
| `TN5304018013004013004013` | Payout fails with a `debit_not_authorized` code. |
| `TN7104018013005013005013` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Turkey

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAATRISXXX` | `TR560020813300013300013300` | Payout succeeds. |
| `AAAATRISXXX` | `TR130020813300113300113300` | Payout fails with a `no_account` code. |
| `AAAATRISXXX` | `TR670020813300213300213300` | Payout fails with an `account_closed` code. |
| `AAAATRISXXX` | `TR240020813300313300313300` | Payout fails with a `insufficient_funds` code. |
| `AAAATRISXXX` | `TR780020813300413300413300` | Payout fails with a `debit_not_authorized` code. |
| `AAAATRISXXX` | `TR350020813300513300513300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - United Arab Emirates

| IBAN | Behavior |
| --- | --- |
| `AE070331234567890123456` | Payout succeeds. |
| `AE620260000000000121111` | Payout fails with a `no_account` code. |
| `AE350260000000000121112` | Payout fails with an `account_closed` code. |
| `AE080260000000000121113` | Payout fails with a `insufficient_funds` code. |
| `AE780260000000000121114` | Payout fails with a `debit_not_authorized` code. |
| `AE510260000000000121115` | Payout fails with an `invalid_currency` code. |

#### Recipient country - United Kingdom

| Sort code | Account number | Behavior |
| --- | --- | --- |
| `108800` | `00012345` | Payout succeeds. |
| `108800` | `11111116` | Payout fails with a `no_account` code. |
| `108800` | `11111113` | Payout fails with an `account_closed` code. |
| `108800` | `22222227` | Payout fails with a `insufficient_funds` code. |
| `108800` | `33333335` | Payout fails with a `debit_not_authorized` code. |
| `108800` | `44444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - United States

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `110000000` | `000123456789` | Creates a US bank account with local, instant, and wire outbound flows enabled (ACH, RTP, and Fedwire). `OutboundPayments` or `OutboundTransfers` to this account succeed, and PayoutIntents to this account succeed. Use the routing number listed here as the `fedwire_routing_number` to test wire payouts. |
| `110000000` | `000111111113` | `OutboundPayments` or `OutboundTransfers` to this account transition to `returned`. PayoutIntents to this account transition to `requires_action`, with `next_action.type` set to `handle_failure`. |
| `110000000` | `000111111112` | `OutboundPayments` or `OutboundTransfers` to this account transition to `failed`. PayoutIntents to this account transition to `requires_action`, with `next_action.type` set to `handle_failure`. |
| `110000000` | `000414141416` | Creates a US bank account that fails with an error code `blocked_payout_method`. |
| `110000000` | `007123456789` | Creates a US bank account with local and instant outbound flows enabled (ACH and RTP). `OutboundPayments` or `OutboundTransfers` to this account succeed, and PayoutIntents to this account succeed. |
| `110000000` | `000666666662` | Creates a US bank account with local and instant outbound flows enabled (ACH and RTP). `OutboundPayments` or `OutboundTransfers` to this account remain in `processing` state, and PayoutIntents to this account remain in `processing` state. |
| `110000000` | `000888888883` | Creates a US bank account that doesn’t support instant `OutboundPayments`. Instant `OutboundPayments` to this account fail with `delivery_option_not_supported`. This account also doesn’t support RTP, so PayoutIntents with `preferred_networks: ["rtp"]` to this account fail with `preferred_networks_not_available`. |

#### Recipient country - Uruguay

Use these details for payouts in UYU.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `999` | `000123000001` | Payout succeeds. |
| `999` | `000123000002` | Payout fails with a `no_account` code. |
| `999` | `000123000003` | Payout fails with an `account_closed` code. |
| `999` | `000123000004` | Payout fails with a `insufficient_funds` code. |
| `999` | `000123000005` | Payout fails with a `debit_not_authorized` code. |
| `999` | `000123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Uzbekistan

| SWIFT / BIC code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `AAAAUZUZXXX` | `00000` | `99934500012345670024` | Payout succeeds. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670122` | Payout fails with a `no_account` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670220` | Payout fails with an `account_closed` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670328` | Payout fails with an `insufficient_funds` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670426` | Payout fails with a `debit_not_authorized` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670523` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Vietnam

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `01101100` | `000123456789` | Payout succeeds. |
| `01101100` | `001111111116` | Payout fails with a `no_account` code. |
| `01101100` | `001111111113` | Payout fails with an `account_closed` code. |
| `01101100` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `01101100` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `01101100` | `004444444440` | Payout fails with an `invalid_currency` code. |

### Test Confirmation of Payee 

In a sandbox, Confirmation of Payee (CoP) checks return simulated results instead of contacting the recipient’s bank. The result depends on the name and business type that you check against the bank account. Names must match exactly, including capitalization and spacing. Select the recipient’s country to see its test bank account details and results.

#### Recipient country - United Kingdom

Use the following test details with sort code `108800` to simulate the corresponding result:

| Test type | Account number | Name and business type | Result |
| --- | --- | --- | --- |
| Successful check | `00012345` | - `Jenny Rosen` - `individual` | Match |
| - `Best Cookie Co` - `company` | Match |
| - `Jennifer Rosen` - `individual` | Partial match: the name is close to the bank’s records, which return `Jenny Rosen` as the matched name. |
| - `Jenny Rosen` - `company` | Partial match: the name matches, but the business type doesn’t. |
| - `Best Cookie Co` - `individual` | Partial match: the name matches, but the business type doesn’t. |
| Any other name | No match |
| Unsuccessful check | - `90012345` - `33333335` - `93333335` - `22222227` - `92222227` | Any name | Unavailable: Stripe couldn’t complete the check with the recipient’s bank. |
| Generic match | Any unlisted sort code and account number | Any name | Match |
| Error (don’t use) | `55555559` | Any name | Internal error |

A [GB bank account](https://docs.stripe.com/api/v2/core/vault/gb-bank-accounts/object.md?api-version=preview) reports the results in `confirmation_of_payee.result.match_result` as `match`, `partial_match`, `mismatch`, and `unavailable`. Some test bank account numbers that simulate payout failures, such as `22222227` and `33333335`, also return an unavailable CoP result. Acknowledge the result before you send a payout to these bank accounts.

#### Recipient country - Australia

Use any valid Australian bank account details, such as BSB `110000` and account number `000123456`. The BSB and account number don’t change the result.

| Name and business type | Result |
| --- | --- |
| - `Jenny Rosen` - `individual` | Match |
| - `Best Cookie Co` - `company` | Match |
| - `Jennifer Rosen` - `individual` | Close match: the matched name is `Jenny Rosen`. |
| `Verification Unavailable`, individual or company | Unavailable: for an individual, enter `Verification` as the first name and `Unavailable` as the last name. |
| Any other name, including `Jenny Rosen` for a company or `Best Cookie Co` for an individual | No match |

The Australian test bank account numbers that simulate payout failures don’t affect the CoP result.

A [RecipientVerification](https://docs.stripe.com/api/v2/money-management/recipient-verifications/object.md) reports these results in `match_result` as `match`, `close_match`, `no_match`, and `unavailable`. To create a RecipientVerification with a specific `match_result`, use the [test helper](https://docs.stripe.com/api/v2/money-management/recipient-verifications/test-helper-create.md).

### Test debit cards 

Only non-prepaid debit cards are supported. Use test debit cards to test different scenarios in your sandboxes. These test accounts don’t work in live mode.

#### United States

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000056655665556 | Any 3 digits | Any future date | Payout succeeds. |
| Mastercard (debit) | 5200828282828210 | Any 3 digits | Any future date | The payout succeeds. |
| Discover (debit) | 6011981111111113 | Any 3 digits | Any future date | The payout succeeds. |
| Visa (debit) | 4000056655665572 | Any 3 digits | Any future date | The OutboundPayment fails after being sent. Only works with test secret keys. |
| Visa (debit) | 4000058400000279 | Any 3 digits | Any future date | The OutboundPayment fails after being sent. |
| Visa (debit) | 4000058400000006 | Any 3 digits | Any future date | The OutboundPayment is returned after being sent. |
| Visa (credit) | 4242424242424242 | Any 3 digits | Any future date | The payout fails because the card isn’t eligible for a payout. |
| Mastercard (prepaid) | 5105105105105100 | Any 3 digits | Any future date | The payout fails because the card isn’t eligible for a payout. |

#### United Kingdom

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000058260000203 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000058260000211 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000058260000229 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555058260000100 | Any 3 digits | Any future date | Payout succeeds. |

#### Austria

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000050400000003 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000050400000011 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000050400000029 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555050400000009 | Any 3 digits | Any future date | Payout succeeds. |

#### Belgium

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000050560000009 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000050560000017 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000050560000025 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555050560000005 | Any 3 digits | Any future date | Payout succeeds. |

#### Croatia

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000051910000004 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000051910000012 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000051910000020 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555051910000000 | Any 3 digits | Any future date | Payout succeeds. |

#### Cyprus

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000051960000003 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000051960000011 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000051960000029 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555051960000009 | Any 3 digits | Any future date | Payout succeeds. |

#### Estonia

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000052330000004 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000052330000012 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000052330000020 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555052330000000 | Any 3 digits | Any future date | Payout succeeds. |

#### Finland

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000052460000006 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000052460000014 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000052460000022 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555052460000002 | Any 3 digits | Any future date | Payout succeeds. |

#### France

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000052500000008 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000052500000016 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000052500000024 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555052500000004 | Any 3 digits | Any future date | Payout succeeds. |

#### Germany

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000052760000037 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000052760000011 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000052760000029 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555052760000009 | Any 3 digits | Any future date | Payout succeeds. |

#### Greece

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000053000000001 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000053000000019 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000053000000027 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555053000000007 | Any 3 digits | Any future date | Payout succeeds. |

#### Ireland

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000053720000000 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000053720000018 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000053720000026 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555053720000006 | Any 3 digits | Any future date | Payout succeeds. |

#### Italy

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000053800000037 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000053800000011 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000053800000029 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555053800000009 | Any 3 digits | Any future date | Payout succeeds. |

#### Latvia

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000054280000000 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000054280000018 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000054280000026 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555054280000006 | Any 3 digits | Any future date | Payout succeeds. |

#### Lithuania

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000054400000005 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000054400000013 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000054400000021 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555054400000001 | Any 3 digits | Any future date | Payout succeeds. |

#### Luxembourg

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000054420000001 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000054420000019 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000054420000027 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555054420000007 | Any 3 digits | Any future date | Payout succeeds. |

#### Malta

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000054700000002 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000054700000010 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000054700000028 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555054700000008 | Any 3 digits | Any future date | Payout succeeds. |

#### Netherlands

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000055280000007 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000055280000015 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000055280000023 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555055280000003 | Any 3 digits | Any future date | Payout succeeds. |

#### Portugal

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000056200000002 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000056200000010 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000056200000028 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555056200000008 | Any 3 digits | Any future date | Payout succeeds. |

#### Slovakia

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000057030000006 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000057030000014 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000057030000022 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555057030000002 | Any 3 digits | Any future date | Payout succeeds. |

#### Slovenia

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000057050000001 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000057050000019 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000057050000027 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555057050000007 | Any 3 digits | Any future date | Payout succeeds. |

#### Spain

| Brand | Number | CVC | Date | Behavior |
| --- | --- | --- | --- | --- |
| Visa (debit) | 4000057240000036 | Any 3 digits | Any future date | Payout succeeds. |
| Visa (debit) | 4000057240000010 | Any 3 digits | Any future date | Payout fails. |
| Visa (debit) | 4000057240000028 | Any 3 digits | Any future date | Payout fails. Card creation on HRO fails. |
| Mastercard (debit) | 5555057240000008 | Any 3 digits | Any future date | Payout succeeds. |

### Test crypto wallet addresses 

> #### Crypto wallet payout availability
> 
> Crypto wallet payouts in public preview are available to businesses in the US, except businesses located in New York. See [Payouts with stablecoins](https://docs.stripe.com/global-payouts/send-money/stablecoins.md) for availability.

Before testing, [set up your sandbox](https://docs.stripe.com/global-payouts/testing.md#set-up-your-sandbox). For API integrations, follow the [crypto wallet payout setup steps](https://docs.stripe.com/global-payouts/send-money/stablecoins.md#send-the-payout-api) with your sandbox API key to check the recipient’s capability and payout method eligibility.

Use the network and wallet address pairs in the following table to trigger various scenarios when you create a payout. Some compatible networks intentionally reuse the same sandbox wallet address, and Stripe evaluates each network and wallet address pair independently.

| Scenario | Currency | Network | Wallet address |
| --- | --- | --- | --- |
| Payout succeeds | USDC | Base | 0xcDe7CE585799F1FCA8a37C7599935ea275819B9c |
| Payout succeeds | USDC | Solana | Qq9xJtibK4Jz4PCCjx5Mguq6UwRvj1YJcdRwbrTxcsh |
| Payout succeeds | USDC | Arbitrum | 0xEeE663Ea8640E63675fe8962D7CD622C26F3bF56 |
| Payout succeeds | USDC | Avalanche C-Chain | 0x1234567890abcdef1234567890abcdef12345678 |
| Payout succeeds | USDC | Ethereum | 0x1111111111111111111111111111111111111111 |
| Payout succeeds | USDC | Optimism | 0x1234567890123456789012345678901234567891 |
| Payout succeeds | USDC | Polygon | 0x0000000000000000000000000000000000000001 |
| Payout succeeds | USDC | Stellar | GBSZF4TEOPBAXKPZ765XVM5WXB6WNIVUFD47NEOJ234ZBDTDD6C3YD7U |
| Payout succeeds | USDC.e | Tempo | 0x1111111111111111111111111111111111111111 |
| Payout fails (wallet ineligible for payout) | USDC | Arbitrum | 0x194752AF8c5C1b107E71b8e185A9AaB502dCc5DC |
| Returned (Stripe error) | USDC | Solana | 9Ho4bGmeSpmp6feY2L6LGrpGfFDFfwetWAPu6Kmvcbz7 |
| Unsupported wallet | USDC | Polygon | 0xE80FDEC1535574FA687F9Bc26c47f3c2169121d2 |
| Unsupported wallet | USDC | Solana | 7XP9LMwrjN2bTY8S6V3ynFWcJhKBpGQfszxCE5UvH6Ld |
| Denylisted wallet | USDC | Base | 0x30C5B9D001D3D5C25F0A8e5BE60cD08315Ee33D5 |
| Denylisted wallet | USDC | Solana | 5AsSctz8sb1VzLgfW86XjT3Enxcwk27G9bhepD86CrqH |
| Denylisted wallet | USDC | Arbitrum | 0xEFf8eFdE49b74dc97b0E273Cc32C90BCEE72F321 |

### Test payout risk review

Use the following payout-method details in a sandbox to simulate payouts that Stripe rejects or holds for review. These details don’t work in live mode. The simulated review outcomes don’t predict how Stripe evaluates live payouts. Use a payout method that’s enabled for your account.

1. [Set up your sandbox](https://docs.stripe.com/global-payouts/testing.md#set-up-your-sandbox) and [fund it](https://docs.stripe.com/global-payouts/testing.md#fund-your-sandbox).
2. [Create a recipient and payout method](https://docs.stripe.com/global-payouts/recipient-creation.md) using the details for the scenario you want to test.
3. [Send a payout](https://docs.stripe.com/global-payouts/send-money.md) to that payout method using the Dashboard or API. Complete any required recipient-verification steps in the sending guide.
4. Inspect the payout in the Dashboard or [retrieve the OutboundPayment](https://docs.stripe.com/api/v2/money-management/outbound-payments/retrieve.md) to confirm the expected status and reason. If you use PayoutIntents, get the OutboundPayment ID from the PayoutIntent’s `latest_payout.outbound_payment` field.

For review scenarios, the payout starts with a status of `processing`, and `status_details.processing.reason` is set to `under_review`. If Stripe approves the payout, normal processing resumes. If Stripe rejects it, the payout’s status changes to `failed`, and `status_details.failed.reason` is set to `review_rejected`.

Immediate review scenarios resolve asynchronously without a simulated review delay. The review might finish before you retrieve the payout. Use a 24-hour scenario to inspect the held state.

See [Payout risk review](https://docs.stripe.com/global-payouts/manage-payouts.md#payout-risk-review) for details about live payouts.

| Scenario | Expected behavior |
| --- | --- |
| No review | Normal payout processing. |
| Rejected before creation | The API returns the `outbound_payment_cannot_be_processed` error code and doesn’t create an OutboundPayment. |
| Reviewed, then approved without a simulated delay | Stripe releases the review hold and resumes normal processing. |
| Reviewed, then rejected without a simulated delay | Payout changes to `failed` with `review_rejected`. |
| Reviewed, then approved after approximately 24 hours | Payout remains held during the simulated review, then resumes normal processing. |
| Reviewed, then rejected after approximately 24 hours | Payout remains held during the simulated review, then changes to `failed` with `review_rejected`. |

#### Bank accounts

Select the recipient’s country to find bank account details for each scenario. Use same-currency payouts to test review outcomes without exchange rate changes affecting the result.

#### Recipient country - United States

| Scenario | Account number | Routing number |
| --- | --- | --- |
| No review | `000123456789` | `110000000` |
| Rejected before creation | `006623456781` | `110000000` |
| Reviewed, then approved without a simulated delay | `006723456782` | `110000000` |
| Reviewed, then rejected without a simulated delay | `006823456783` | `110000000` |
| Reviewed, then approved after approximately 24 hours | `006923456784` | `110000000` |
| Reviewed, then rejected after approximately 24 hours | `006523456785` | `110000000` |

#### Recipient country - United Kingdom

| Scenario | Account number | Sort code |
| --- | --- | --- |
| No review | `00012345` | `108800` |
| Rejected before creation | `00012330` | `108800` |
| Reviewed, then approved without a simulated delay | `00012331` | `108800` |
| Reviewed, then rejected without a simulated delay | `00012332` | `108800` |
| Reviewed, then approved after approximately 24 hours | `00012333` | `108800` |
| Reviewed, then rejected after approximately 24 hours | `00012334` | `108800` |

#### Recipient country - Austria

| Scenario | IBAN |
| --- | --- |
| No review | `AT891400013300013300` |
| Rejected before creation | `AT121400013300010030` |
| Reviewed, then approved without a simulated delay | `AT821400013300010031` |
| Reviewed, then rejected without a simulated delay | `AT551400013300010032` |
| Reviewed, then approved after approximately 24 hours | `AT281400013300010033` |
| Reviewed, then rejected after approximately 24 hours | `AT981400013300010034` |

#### Recipient country - Belgium

| Scenario | IBAN |
| --- | --- |
| No review | `BE62510007547061` |
| Rejected before creation | `BE89063000120030` |
| Reviewed, then approved without a simulated delay | `BE62063000120031` |
| Reviewed, then rejected without a simulated delay | `BE35063000120032` |
| Reviewed, then approved after approximately 24 hours | `BE08063000120033` |
| Reviewed, then rejected after approximately 24 hours | `BE78063000120034` |

#### Recipient country - Bulgaria

| Scenario | IBAN |
| --- | --- |
| No review | `BG80BNBG96611020345678` |
| Rejected before creation | `BG92BNBG96611020340030` |
| Reviewed, then approved without a simulated delay | `BG65BNBG96611020340031` |
| Reviewed, then rejected without a simulated delay | `BG38BNBG96611020340032` |
| Reviewed, then approved after approximately 24 hours | `BG11BNBG96611020340033` |
| Reviewed, then rejected after approximately 24 hours | `BG81BNBG96611020340034` |

#### Recipient country - Cyprus

| Scenario | IBAN |
| --- | --- |
| No review | `CY17002001280000001200527600` |
| Rejected before creation | `CY28002001280000001200520030` |
| Reviewed, then approved without a simulated delay | `CY98002001280000001200520031` |
| Reviewed, then rejected without a simulated delay | `CY71002001280000001200520032` |
| Reviewed, then approved after approximately 24 hours | `CY44002001280000001200520033` |
| Reviewed, then rejected after approximately 24 hours | `CY17002001280000001200520034` |

#### Recipient country - Czech Republic

| Scenario | IBAN |
| --- | --- |
| No review | `CZ6508000000192000145399` |
| Rejected before creation | `CZ1308000000192000140030` |
| Reviewed, then approved without a simulated delay | `CZ8308000000192000140031` |
| Reviewed, then rejected without a simulated delay | `CZ5608000000192000140032` |
| Reviewed, then approved after approximately 24 hours | `CZ2908000000192000140033` |
| Reviewed, then rejected after approximately 24 hours | `CZ0208000000192000140034` |

#### Recipient country - Germany

| Scenario | IBAN |
| --- | --- |
| No review | `DE89370400440532013000` |
| Rejected before creation | `DE60370400440532010030` |
| Reviewed, then approved without a simulated delay | `DE33370400440532010031` |
| Reviewed, then rejected without a simulated delay | `DE06370400440532010032` |
| Reviewed, then approved after approximately 24 hours | `DE76370400440532010033` |
| Reviewed, then rejected after approximately 24 hours | `DE49370400440532010034` |

#### Recipient country - Denmark

| Scenario | IBAN |
| --- | --- |
| No review | `DK5000400440116243` |
| Rejected before creation | `DK8800400440110030` |
| Reviewed, then approved without a simulated delay | `DK6100400440110031` |
| Reviewed, then rejected without a simulated delay | `DK3400400440110032` |
| Reviewed, then approved after approximately 24 hours | `DK0700400440110033` |
| Reviewed, then rejected after approximately 24 hours | `DK7700400440110034` |

#### Recipient country - Estonia

| Scenario | IBAN |
| --- | --- |
| No review | `EE222200221020145682` |
| Rejected before creation | `EE452200221020140030` |
| Reviewed, then approved without a simulated delay | `EE182200221020140031` |
| Reviewed, then rejected without a simulated delay | `EE882200221020140032` |
| Reviewed, then approved after approximately 24 hours | `EE612200221020140033` |
| Reviewed, then rejected after approximately 24 hours | `EE342200221020140034` |

#### Recipient country - Spain

| Scenario | IBAN |
| --- | --- |
| No review | `ES5720590700133000133000` |
| Rejected before creation | `ES2820590700133000130030` |
| Reviewed, then approved without a simulated delay | `ES9820590700133000130031` |
| Reviewed, then rejected without a simulated delay | `ES7120590700133000130032` |
| Reviewed, then approved after approximately 24 hours | `ES4420590700133000130033` |
| Reviewed, then rejected after approximately 24 hours | `ES1720590700133000130034` |

#### Recipient country - Finland

| Scenario | IBAN |
| --- | --- |
| No review | `FI2112345600000785` |
| Rejected before creation | `FI3221123456000030` |
| Reviewed, then approved without a simulated delay | `FI0521123456000031` |
| Reviewed, then rejected without a simulated delay | `FI7521123456000032` |
| Reviewed, then approved after approximately 24 hours | `FI4821123456000033` |
| Reviewed, then rejected after approximately 24 hours | `FI2121123456000034` |

#### Recipient country - France

| Scenario | IBAN |
| --- | --- |
| No review | `FR1420041010050500013M02606` |
| Rejected before creation | `FR0220041010050500013000030` |
| Reviewed, then approved without a simulated delay | `FR7220041010050500013000031` |
| Reviewed, then rejected without a simulated delay | `FR4520041010050500013000032` |
| Reviewed, then approved after approximately 24 hours | `FR1820041010050500013000033` |
| Reviewed, then rejected after approximately 24 hours | `FR8820041010050500013000034` |

#### Recipient country - Greece

| Scenario | IBAN |
| --- | --- |
| No review | `GR1601101250000000012300695` |
| Rejected before creation | `GR2601101250000000012300030` |
| Reviewed, then approved without a simulated delay | `GR9601101250000000012300031` |
| Reviewed, then rejected without a simulated delay | `GR6901101250000000012300032` |
| Reviewed, then approved after approximately 24 hours | `GR4201101250000000012300033` |
| Reviewed, then rejected after approximately 24 hours | `GR1501101250000000012300034` |

#### Recipient country - Croatia

| Scenario | IBAN |
| --- | --- |
| No review | `HR7624020064583467589` |
| Rejected before creation | `HR8124020064583460030` |
| Reviewed, then approved without a simulated delay | `HR5424020064583460031` |
| Reviewed, then rejected without a simulated delay | `HR2724020064583460032` |
| Reviewed, then approved after approximately 24 hours | `HR9724020064583460033` |
| Reviewed, then rejected after approximately 24 hours | `HR7024020064583460034` |

#### Recipient country - Hungary

| Scenario | IBAN |
| --- | --- |
| No review | `HU42117730161111101800000000` |
| Rejected before creation | `HU41117730161111101800000309` |
| Reviewed, then approved without a simulated delay | `HU46117730161111101800000316` |
| Reviewed, then rejected without a simulated delay | `HU51117730161111101800000323` |
| Reviewed, then approved after approximately 24 hours | `HU56117730161111101800000330` |
| Reviewed, then rejected after approximately 24 hours | `HU82117730161111101800000347` |

#### Recipient country - Ireland

| Scenario | IBAN |
| --- | --- |
| No review | `IE29AIBK93115212345678` |
| Rejected before creation | `IE43AIBK93115212300030` |
| Reviewed, then approved without a simulated delay | `IE16AIBK93115212300031` |
| Reviewed, then rejected without a simulated delay | `IE86AIBK93115212300032` |
| Reviewed, then approved after approximately 24 hours | `IE59AIBK93115212300033` |
| Reviewed, then rejected after approximately 24 hours | `IE32AIBK93115212300034` |

#### Recipient country - Italy

| Scenario | IBAN |
| --- | --- |
| No review | `IT40S0542811101000000123456` |
| Rejected before creation | `IT24X0542811101000000120030` |
| Reviewed, then approved without a simulated delay | `IT94X0542811101000000120031` |
| Reviewed, then rejected without a simulated delay | `IT67X0542811101000000120032` |
| Reviewed, then approved after approximately 24 hours | `IT40X0542811101000000120033` |
| Reviewed, then rejected after approximately 24 hours | `IT13X0542811101000000120034` |

#### Recipient country - Lithuania

| Scenario | IBAN |
| --- | --- |
| No review | `LT121000011101001000` |
| Rejected before creation | `LT121000011101000030` |
| Reviewed, then approved without a simulated delay | `LT821000011101000031` |
| Reviewed, then rejected without a simulated delay | `LT551000011101000032` |
| Reviewed, then approved after approximately 24 hours | `LT281000011101000033` |
| Reviewed, then rejected after approximately 24 hours | `LT981000011101000034` |

#### Recipient country - Luxembourg

| Scenario | IBAN |
| --- | --- |
| No review | `LU440019400644750003` |
| Rejected before creation | `LU910019400644750030` |
| Reviewed, then approved without a simulated delay | `LU640019400644750031` |
| Reviewed, then rejected without a simulated delay | `LU370019400644750032` |
| Reviewed, then approved after approximately 24 hours | `LU100019400644750033` |
| Reviewed, then rejected after approximately 24 hours | `LU800019400644750034` |

#### Recipient country - Latvia

| Scenario | IBAN |
| --- | --- |
| No review | `LV89ABCR1330001330001` |
| Rejected before creation | `LV82ABCR1330001330030` |
| Reviewed, then approved without a simulated delay | `LV55ABCR1330001330031` |
| Reviewed, then rejected without a simulated delay | `LV28ABCR1330001330032` |
| Reviewed, then approved after approximately 24 hours | `LV98ABCR1330001330033` |
| Reviewed, then rejected after approximately 24 hours | `LV71ABCR1330001330034` |

#### Recipient country - Malta

| Scenario | IBAN |
| --- | --- |
| No review | `MT84MALT011000012345MTLCAST001S` |
| Rejected before creation | `MT68MALT011000012345MTLCA0030S0` |
| Reviewed, then approved without a simulated delay | `MT34MALT011000012345MTLCA0031S0` |
| Reviewed, then rejected without a simulated delay | `MT97MALT011000012345MTLCA0032S0` |
| Reviewed, then approved after approximately 24 hours | `MT63MALT011000012345MTLCA0033S0` |
| Reviewed, then rejected after approximately 24 hours | `MT29MALT011000012345MTLCA0034S0` |

#### Recipient country - Netherlands

| Scenario | IBAN |
| --- | --- |
| No review | `NL39RABO0300065264` |
| Rejected before creation | `NL90RABO0000060030` |
| Reviewed, then approved without a simulated delay | `NL63RABO0000060031` |
| Reviewed, then rejected without a simulated delay | `NL36RABO0000060032` |
| Reviewed, then approved after approximately 24 hours | `NL09RABO0000060033` |
| Reviewed, then rejected after approximately 24 hours | `NL79RABO0000060034` |

#### Recipient country - Poland

| Scenario | IBAN |
| --- | --- |
| No review | `PL42167010431330001330001330` |
| Rejected before creation | `PL76109010140000071219000035` |
| Reviewed, then approved without a simulated delay | `PL49109010140000071219000036` |
| Reviewed, then rejected without a simulated delay | `PL22109010140000071219000037` |
| Reviewed, then approved after approximately 24 hours | `PL92109010140000071219000038` |
| Reviewed, then rejected after approximately 24 hours | `PL65109010140000071219000039` |

#### Recipient country - Portugal

| Scenario | IBAN |
| --- | --- |
| No review | `PT03003203471330001330001` |
| Rejected before creation | `PT93003203471330001330030` |
| Reviewed, then approved without a simulated delay | `PT66003203471330001330031` |
| Reviewed, then rejected without a simulated delay | `PT39003203471330001330032` |
| Reviewed, then approved after approximately 24 hours | `PT12003203471330001330033` |
| Reviewed, then rejected after approximately 24 hours | `PT82003203471330001330034` |

#### Recipient country - Romania

| Scenario | IBAN |
| --- | --- |
| No review | `RO15BACX1330001330001330` |
| Rejected before creation | `RO51RNCB1B31007593800350` |
| Reviewed, then approved without a simulated delay | `RO72RNCB1B31007593800360` |
| Reviewed, then rejected without a simulated delay | `RO93RNCB1B31007593800370` |
| Reviewed, then approved after approximately 24 hours | `RO17RNCB1B31007593800380` |
| Reviewed, then rejected after approximately 24 hours | `RO38RNCB1B31007593800390` |

#### Recipient country - Sweden

| Scenario | IBAN |
| --- | --- |
| No review | `SE5150000000054910000006` |
| Rejected before creation | `SE8250000000054910000030` |
| Reviewed, then approved without a simulated delay | `SE5550000000054910000031` |
| Reviewed, then rejected without a simulated delay | `SE2850000000054910000032` |
| Reviewed, then approved after approximately 24 hours | `SE9850000000054910000033` |
| Reviewed, then rejected after approximately 24 hours | `SE7150000000054910000034` |

#### Recipient country - Slovenia

| Scenario | IBAN |
| --- | --- |
| No review | `SI15290000000133000` |
| Rejected before creation | `SI83290000000130030` |
| Reviewed, then approved without a simulated delay | `SI56290000000130031` |
| Reviewed, then rejected without a simulated delay | `SI29290000000130032` |
| Reviewed, then approved after approximately 24 hours | `SI02290000000130033` |
| Reviewed, then rejected after approximately 24 hours | `SI72290000000130034` |

#### Recipient country - Slovakia

| Scenario | IBAN |
| --- | --- |
| No review | `SK6383501330001330001330` |
| Rejected before creation | `SK4983501330001330000030` |
| Reviewed, then approved without a simulated delay | `SK2283501330001330000031` |
| Reviewed, then rejected without a simulated delay | `SK9283501330001330000032` |
| Reviewed, then approved after approximately 24 hours | `SK6583501330001330000033` |
| Reviewed, then rejected after approximately 24 hours | `SK3883501330001330000034` |

#### Crypto wallets

Use these wallet addresses with USDC on the Base network.

| Scenario | Wallet address |
| --- | --- |
| No review | 0xcDe7CE585799F1FCA8a37C7599935ea275819B9c |
| Rejected before creation | 0x0000000000000000000000000000000000000030 |
| Reviewed, then approved without a simulated delay | 0x0000000000000000000000000000000000000031 |
| Reviewed, then rejected without a simulated delay | 0x0000000000000000000000000000000000000032 |
| Reviewed, then approved after approximately 24 hours | 0x0000000000000000000000000000000000000033 |
| Reviewed, then rejected after approximately 24 hours | 0x0000000000000000000000000000000000000034 |

#### Pix

Use these phone-number Pix keys for a Brazilian recipient with payout currency BRL.

| Scenario | Pix key |
| --- | --- |
| No review | `+5511999998888` |
| Rejected before creation | `+5511999990030` |
| Reviewed, then approved without a simulated delay | `+5511999990031` |
| Reviewed, then rejected without a simulated delay | `+5511999990032` |
| Reviewed, then approved after approximately 24 hours | `+5511999990033` |
| Reviewed, then rejected after approximately 24 hours | `+5511999990034` |

### Test recipient emails

Stripe emails a recipient when a payout posts only if you allow it in your [communication preferences](https://docs.stripe.com/global-payouts/manage-payouts.md#set-your-communication-preference-optional) and turn on email for the payout. In the Dashboard, select the option to email the recipient when you send the payout. If you use the API, set `recipient_notification.setting` to `configured`.

In a sandbox, use a recipient email address that belongs to a user on your sandbox, such as your own. Stripe doesn’t deliver recipient emails to other addresses, but the payout still completes.
