<!-- Source URL: https://docs.stripe.com/api/crypto/consumer_wallets/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Crypto Consumer Wallet object

### The Crypto Consumer Wallet object

```json
{
  "id": "ccw_1ABC2DEF3ghi4jkl5",
  "object": "crypto.consumer_wallet",
  "livemode": false,
  "network": "ethereum",
  "wallet_address": "{{WALLET_ADDRESS}}"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "crypto.consumer_wallet")
  String representing the object’s type. Objects of the same type share the same value.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `network` (enum)
  The blockchain network for this wallet
Possible enum values:
  - `aptos`
    Aptos network.

  - `avalanche`
    Avalanche network.

  - `base`
    Base network.

  - `bitcoin`
    Bitcoin network.

  - `celo`
    Celo network.

  - `ethereum`
    Ethereum network.

  - `optimism`
    Optimism network.

  - `polygon`
    Polygon network.

  - `solana`
    Solana network.

  - `stellar`
    Stellar network.

  - `sui`
    Sui network.

  - `tempo`
    Tempo network.

  - `worldchain`
    Worldchain network.

- `verified_ownership` (boolean)
  Whether ownership of this wallet has been verified

- `wallet_address` (string)
  The wallet address
