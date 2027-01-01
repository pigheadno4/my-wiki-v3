# GitHub Repository Update Inventory

Refreshed: 2027-01-01 (Asia/Shanghai) from published wiki commit [`d7b3101c1`](https://github.com/pigheadno4/my-wiki-v3/commit/d7b3101c1a053855493cddbc14148b2939b97436).

**75 registered, 73 ingested, 2 disabled without a separate ingest.** All 401 work items are ingested. 19 repositories are due for recheck (1 Tier 1, 13 Tier 2, 5 Tier 3), 46 are not due yet and 8 are on demand. A due date is not evidence of an upstream change.

## Coverage

| Provider | Registered | Ingested | Remaining | Due for recheck | Latest ingest |
| --- | ---: | ---: | ---: | ---: | --- |
| [PayPal](#paypal-22) | 22 | 22 | 0 | 0 | 2026-12-31 |
| [Braintree](#braintree-17) | 17 | 17 | 0 | 5 | 2027-01-01 |
| [Stripe](#stripe-15) | 15 | 15 | 0 | 4 | 2027-01-01 |
| [Adyen](#adyen-16) | 16 | 16 | 0 | 8 | 2026-12-30 |
| [Metronome](#metronome-3) | 5 | 3 | 2 | 2 | 2026-12-30 |
| **Total** | 75 | 73 | 2 | 19 | 2027-01-01 |

## January 1 Updates

[Stripe AI](../../wiki/sources/stripe/github/source-github-ai.md) was updated on 2027-01-01 with the full additive `main@335fe82` snapshot, including 89 retained files. The [changelog](../../wiki/sources/stripe/github/changelog-github-ai.md) preserves both earlier baselines and records the Express guidance conflict, payment review changes and benchmark removal. The next scheduled check is 2027-02-01.

[Braintree Web](../../wiki/sources/braintree/github/source-github-braintree-web.md) was updated on 2027-01-01 with the separately pinned `braintree-web@4.0.0-alpha.0` preview (`9672fcf`) and the same-commit [migration guide](../../raw/github/braintree/braintree-web/supplements/2027-01-01-9672fcf-df525189/files/MIGRATION.md). The stable baseline remains `braintree-web@3.148.0`. Periodic checks exclude prereleases. The next scheduled check is 2027-01-08.

## Next Recheck

[adyen/adyen-pos-mobile-ios](../../wiki/sources/adyen/github/source-github-adyen-pos-mobile-ios.md) is the only Tier 1 repository due. Last ingest: 2026-10-30. Accepted ref: `AdyenPOS@3.22.0`. Due since 2026-11-06. Check for a newer stable major before comparing reader connectivity, offline payments and refunds with Stripe Terminal 6.2.0.

Repository names link to cumulative sources and ingest dates link to changelogs. All 73 dates (`date_updated`, falling back to `date_ingested`) agree across both pages. Last recorded check, due date and accepted ref come from the [published collection index](https://github.com/pigheadno4/my-wiki-v3/blob/d7b3101c1a053855493cddbc14148b2939b97436/tracking/github/collection-index.json). **Bold dates** are due as of 2027-01-01. A supplement, prerelease or unreleased commit can change the ingest date without changing the accepted release. This report does not recheck upstream repositories.

The index still records a packet-size error for `braintree/restricted-input` and a manual-review flag for `metronome-industries/ai`. Both have ingested evidence and no pending work items.

## PayPal (22)

| Repository | Last Ingest | Last Recorded Check | Next Due | Last Accepted Ref |
| --- | --- | --- | --- | --- |
| [`paypal-examples/paypal-android-sdk-demo-app`](../../wiki/sources/paypal/github/source-github-paypal-android-sdk-demo-app.md) | [2026-08-16](../../wiki/sources/paypal/github/changelog-github-paypal-android-sdk-demo-app.md) | 2026-12-28 | 2027-01-28 | `default-branch@d1137d5` |
| [`paypal-examples/paypal-ios-sdk-demo-app`](../../wiki/sources/paypal/github/source-github-paypal-ios-sdk-demo-app.md) | [2026-08-16](../../wiki/sources/paypal/github/changelog-github-paypal-ios-sdk-demo-app.md) | 2026-12-28 | 2027-01-28 | `default-branch@047a50e` |
| [`paypal-examples/paypal-sdk-server-side-integration`](../../wiki/sources/paypal/github/source-github-paypal-sdk-server-side-integration.md) | [2026-08-05](../../wiki/sources/paypal/github/changelog-github-paypal-sdk-server-side-integration.md) | 2026-12-28 | On demand | `default-branch@5409a3b` |
| [`paypal-examples/v6-web-sdk-sample-integration`](../../wiki/sources/paypal/github/source-github-v6-web-sdk-sample-integration.md) | [2026-12-30](../../wiki/sources/paypal/github/changelog-github-v6-web-sdk-sample-integration.md) | 2026-12-30 | 2027-01-30 | `default-branch@54e132e` |
| [`paypal-examples/v6-web-sdk-with-braintree-sdk-sample-integration`](../../wiki/sources/paypal/github/source-github-v6-web-sdk-with-braintree-sdk-sample-integration.md) | [2026-12-21](../../wiki/sources/paypal/github/changelog-github-v6-web-sdk-with-braintree-sdk-sample-integration.md) | 2026-12-28 | 2027-01-28 | `default-branch@cd61bc4` |
| [`paypal/ai-toolkit`](../../wiki/sources/paypal/github/source-github-ai-toolkit.md) | [2026-12-31](../../wiki/sources/paypal/github/changelog-github-ai-toolkit.md) | 2026-12-31 | 2027-01-31 | `default-branch@89ac03f` |
| [`paypal/developer-cli`](../../wiki/sources/paypal/github/source-github-developer-cli.md) | [2026-12-31](../../wiki/sources/paypal/github/changelog-github-developer-cli.md) | 2026-12-31 | 2027-01-31 | `default-branch@2124108` |
| [`paypal/paypal-android`](../../wiki/sources/paypal/github/source-github-paypal-android.md) | [2026-11-15](../../wiki/sources/paypal/github/changelog-github-paypal-android.md) | 2027-01-01 | 2027-01-08 | `paypal-android@3.2.0` |
| [`paypal/paypal-checkout-components`](../../wiki/sources/paypal/github/source-github-paypal-checkout-components.md) | [2026-12-19](../../wiki/sources/paypal/github/changelog-github-paypal-checkout-components.md) | 2026-12-30 | 2027-01-06 | `@paypal/checkout-components@5.0.442` |
| [`paypal/paypal-ios`](../../wiki/sources/paypal/github/source-github-paypal-ios.md) | [2026-12-13](../../wiki/sources/paypal/github/changelog-github-paypal-ios.md) | 2027-01-01 | 2027-01-08 | `paypal-ios@3.2.0` |
| [`paypal/paypal-js`](../../wiki/sources/paypal/github/source-github-paypal-js.md) | [2026-12-17](../../wiki/sources/paypal/github/changelog-github-paypal-js.md) | 2026-12-31 | 2027-01-07 | `@paypal/paypal-js@12.0.0, @paypal/react-paypal-js@11.0.0` |
| [`paypal/paypal-messages-android`](../../wiki/sources/paypal/github/source-github-paypal-messages-android.md) | [2026-10-07](../../wiki/sources/paypal/github/changelog-github-paypal-messages-android.md) | 2026-12-27 | 2027-01-27 | `paypal-messages-android@1.3.0` |
| [`paypal/paypal-messages-ios`](../../wiki/sources/paypal/github/source-github-paypal-messages-ios.md) | [2026-10-07](../../wiki/sources/paypal/github/changelog-github-paypal-messages-ios.md) | 2026-12-27 | 2027-01-27 | `paypal-messages-ios@2.0.0` |
| [`paypal/paypal-messaging-components`](../../wiki/sources/paypal/github/source-github-paypal-messaging-components.md) | [2026-12-27](../../wiki/sources/paypal/github/changelog-github-paypal-messaging-components.md) | 2026-12-27 | 2027-01-03 | `@paypal/messaging-components@1.101.0` |
| [`paypal/paypal-php-server-sdk`](../../wiki/sources/paypal/github/source-github-paypal-php-server-sdk.md) | [2026-08-24](../../wiki/sources/paypal/github/changelog-github-paypal-php-server-sdk.md) | 2026-12-28 | 2027-01-28 | `paypal/paypal-server-sdk@2.4.0` |
| [`paypal/paypal-rest-api-specifications`](../../wiki/sources/paypal/github/source-github-paypal-rest-api-specifications.md) | [2026-12-28](../../wiki/sources/paypal/github/changelog-github-paypal-rest-api-specifications.md) | 2026-12-28 | 2027-01-28 | `default-branch@1d6f9b9` |
| [`paypal/paypal-sdk-client`](../../wiki/sources/paypal/github/source-github-paypal-sdk-client.md) | [2026-12-27](../../wiki/sources/paypal/github/changelog-github-paypal-sdk-client.md) | 2026-12-30 | 2027-01-06 | `@paypal/sdk-client@4.0.206` |
| [`paypal/paypal-sdk-logos`](../../wiki/sources/paypal/github/source-github-paypal-sdk-logos.md) | [2026-12-30](../../wiki/sources/paypal/github/changelog-github-paypal-sdk-logos.md) | 2026-12-30 | 2027-01-30 | `default-branch@49d83f9` |
| [`paypal/paypal-sdk-release`](../../wiki/sources/paypal/github/source-github-paypal-sdk-release.md) | [2026-12-27](../../wiki/sources/paypal/github/changelog-github-paypal-sdk-release.md) | 2026-12-30 | 2027-01-30 | `@paypal/sdk-release@5.0.588` |
| [`paypal/paypal-typescript-server-sdk`](../../wiki/sources/paypal/github/source-github-paypal-typescript-server-sdk.md) | [2026-09-21](../../wiki/sources/paypal/github/changelog-github-paypal-typescript-server-sdk.md) | 2026-12-28 | 2027-01-28 | `@paypal/paypal-server-sdk@2.5.0` |
| [`paypal/postman-collections`](../../wiki/sources/paypal/github/source-github-postman-collections.md) | [2026-08-12](../../wiki/sources/paypal/github/changelog-github-postman-collections.md) | 2026-12-28 | 2027-01-28 | `default-branch@7f7240a` |
| [`paypal/ruleshub`](../../wiki/sources/paypal/github/source-github-ruleshub.md) | [2026-12-31](../../wiki/sources/paypal/github/changelog-github-ruleshub.md) | 2026-12-31 | 2027-01-31 | `default-branch@f46b10a` |

## Braintree (17)

| Repository | Last Ingest | Last Recorded Check | Next Due | Last Accepted Ref |
| --- | --- | --- | --- | --- |
| [`braintree/braintree-android-drop-in`](../../wiki/sources/braintree/github/source-github-braintree-android-drop-in.md) | [2026-12-28](../../wiki/sources/braintree/github/changelog-github-braintree-android-drop-in.md) | 2026-12-28 | 2027-01-04 | `drop-in@6.17.0` |
| [`braintree/braintree-ios-drop-in`](../../wiki/sources/braintree/github/source-github-braintree-ios-drop-in.md) | [2026-12-28](../../wiki/sources/braintree/github/changelog-github-braintree-ios-drop-in.md) | 2026-12-28 | 2027-01-04 | `BraintreeDropIn@9.14.0` |
| [`braintree/braintree-web`](../../wiki/sources/braintree/github/source-github-braintree-web.md) | [2027-01-01](../../wiki/sources/braintree/github/changelog-github-braintree-web.md) | 2027-01-01 | 2027-01-08 | `braintree-web@3.148.0` |
| [`braintree/braintree-web-drop-in`](../../wiki/sources/braintree/github/source-github-braintree-web-drop-in.md) | [2026-09-20](../../wiki/sources/braintree/github/changelog-github-braintree-web-drop-in.md) | 2026-12-28 | 2027-01-04 | `braintree-web-drop-in@1.48.0` |
| [`braintree/braintree_android`](../../wiki/sources/braintree/github/source-github-braintree-android.md) | [2026-12-26](../../wiki/sources/braintree/github/changelog-github-braintree-android.md) | 2026-12-26 | 2027-01-02 | `braintree-android@5.35.0` |
| [`braintree/braintree_ios`](../../wiki/sources/braintree/github/source-github-braintree-ios.md) | [2026-12-27](../../wiki/sources/braintree/github/changelog-github-braintree-ios.md) | 2026-12-27 | 2027-01-03 | `braintree-ios@7.14.0` |
| [`braintree/braintree_node`](../../wiki/sources/braintree/github/source-github-braintree-node.md) | [2026-12-26](../../wiki/sources/braintree/github/changelog-github-braintree-node.md) | 2026-12-26 | 2027-01-26 | `braintree@3.41.1` |
| [`braintree/braintree_php`](../../wiki/sources/braintree/github/source-github-braintree-php.md) | [2026-12-26](../../wiki/sources/braintree/github/changelog-github-braintree-php.md) | 2026-12-26 | 2027-01-26 | `braintree_php@6.40.1` |
| [`braintree/braintree_ruby`](../../wiki/sources/braintree/github/source-github-braintree-ruby.md) | [2026-10-29](../../wiki/sources/braintree/github/changelog-github-braintree-ruby.md) | 2026-12-26 | 2027-01-26 | `braintree@4.42.0` |
| [`braintree/credit-card-type`](../../wiki/sources/braintree/github/source-github-credit-card-type.md) | [2026-11-07](../../wiki/sources/braintree/github/changelog-github-credit-card-type.md) | 2026-11-07 | **2026-12-07** | `credit-card-type@10.3.1` |
| [`braintree/graphql-api`](../../wiki/sources/braintree/github/source-github-graphql-api.md) | [2026-12-28](../../wiki/sources/braintree/github/changelog-github-graphql-api.md) | 2026-12-28 | 2027-01-28 | `default-branch@eb3aaef` |
| [`braintree/mobile-sdk-tooling`](../../wiki/sources/braintree/github/source-github-mobile-sdk-tooling.md) | [2026-11-30](../../wiki/sources/braintree/github/changelog-github-mobile-sdk-tooling.md) | 2026-08-27 | On demand | `default-branch@42661bf` |
| [`braintree/popup-bridge-android`](../../wiki/sources/braintree/github/source-github-popup-bridge-android.md) | [2026-08-27](../../wiki/sources/braintree/github/changelog-github-popup-bridge-android.md) | 2026-08-27 | **2026-09-27** | `popup-bridge@5.3.0` |
| [`braintree/popup-bridge-ios`](../../wiki/sources/braintree/github/source-github-popup-bridge-ios.md) | [2026-08-27](../../wiki/sources/braintree/github/changelog-github-popup-bridge-ios.md) | 2026-08-27 | **2026-09-27** | `PopupBridge@3.1.0` |
| [`braintree/restricted-input`](../../wiki/sources/braintree/github/source-github-restricted-input.md) | [2026-08-30](../../wiki/sources/braintree/github/changelog-github-restricted-input.md) | 2026-08-30 | **2026-09-30** | `default-branch@8dcc6ea` |
| [`braintree/uuid`](../../wiki/sources/braintree/github/source-github-uuid.md) | [2026-08-31](../../wiki/sources/braintree/github/changelog-github-uuid.md) | 2026-08-31 | **2026-09-30** | `@braintree/uuid@2.0.0` |
| [`braintree/web-sdk-github-actions`](../../wiki/sources/braintree/github/source-github-web-sdk-github-actions.md) | [2026-09-29](../../wiki/sources/braintree/github/changelog-github-web-sdk-github-actions.md) | 2026-09-29 | On demand | `default-branch@e9c8ae9` |

## Stripe (15)

| Repository | Last Ingest | Last Recorded Check | Next Due | Last Accepted Ref |
| --- | --- | --- | --- | --- |
| [`stripe/ai`](../../wiki/sources/stripe/github/source-github-ai.md) | [2027-01-01](../../wiki/sources/stripe/github/changelog-github-ai.md) | 2027-01-01 | 2027-02-01 | `default-branch@335fe82` |
| [`stripe/link-cli`](../../wiki/sources/stripe/github/source-github-link-cli.md) | [2026-08-15](../../wiki/sources/stripe/github/changelog-github-link-cli.md) | 2026-08-15 | **2026-09-15** | `@stripe/link-cli@0.13.0` |
| [`stripe/react-stripe-js`](../../wiki/sources/stripe/github/source-github-react-stripe-js.md) | [2026-12-29](../../wiki/sources/stripe/github/changelog-github-react-stripe-js.md) | 2026-12-29 | 2027-01-05 | `@stripe/react-stripe-js@8.0.1` |
| [`stripe/stripe-android`](../../wiki/sources/stripe/github/source-github-stripe-android.md) | [2026-12-29](../../wiki/sources/stripe/github/changelog-github-stripe-android.md) | 2026-12-28 | 2027-01-04 | `stripe-android@24.3.0` |
| [`stripe/stripe-apps`](../../wiki/sources/stripe/github/source-github-stripe-apps.md) | [2026-11-30](../../wiki/sources/stripe/github/changelog-github-stripe-apps.md) | 2026-11-30 | **2026-12-30** | `default-branch@696d0d9` |
| [`stripe/stripe-cli`](../../wiki/sources/stripe/github/source-github-stripe-cli.md) | [2026-11-30](../../wiki/sources/stripe/github/changelog-github-stripe-cli.md) | 2026-11-30 | **2026-12-30** | `stripe-cli@1.55.15` |
| [`stripe/stripe-ios`](../../wiki/sources/stripe/github/source-github-stripe-ios.md) | [2026-12-28](../../wiki/sources/stripe/github/changelog-github-stripe-ios.md) | 2026-12-28 | 2027-01-04 | `stripe-ios@27.2.0` |
| [`stripe/stripe-ios-spm`](../../wiki/sources/stripe/github/source-github-stripe-ios-spm.md) | [2026-11-30](../../wiki/sources/stripe/github/changelog-github-stripe-ios-spm.md) | 2026-11-30 | On demand | `stripe-ios-spm@26.16.1` |
| [`stripe/stripe-js`](../../wiki/sources/stripe/github/source-github-stripe-js.md) | [2026-12-29](../../wiki/sources/stripe/github/changelog-github-stripe-js.md) | 2026-12-29 | 2027-01-05 | `@stripe/stripe-js@10.5.1` |
| [`stripe/stripe-node`](../../wiki/sources/stripe/github/source-github-stripe-node.md) | [2026-12-05](../../wiki/sources/stripe/github/changelog-github-stripe-node.md) | 2026-12-05 | 2027-01-05 | `stripe@23.2.0` |
| [`stripe/stripe-php`](../../wiki/sources/stripe/github/source-github-stripe-php.md) | [2026-12-06](../../wiki/sources/stripe/github/changelog-github-stripe-php.md) | 2026-12-05 | 2027-01-05 | `stripe-php@23.1.0` |
| [`stripe/stripe-react-native`](../../wiki/sources/stripe/github/source-github-stripe-react-native.md) | [2026-12-28](../../wiki/sources/stripe/github/changelog-github-stripe-react-native.md) | 2026-12-28 | 2027-01-04 | `@stripe/stripe-react-native@0.88.1` |
| [`stripe/stripe-terminal-android`](../../wiki/sources/stripe/github/source-github-stripe-terminal-android.md) | [2026-12-30](../../wiki/sources/stripe/github/changelog-github-stripe-terminal-android.md) | 2026-12-29 | 2027-01-05 | `stripeterminal@6.2.0` |
| [`stripe/stripe-terminal-ios`](../../wiki/sources/stripe/github/source-github-stripe-terminal-ios.md) | [2026-12-29](../../wiki/sources/stripe/github/changelog-github-stripe-terminal-ios.md) | 2026-12-29 | 2027-01-05 | `StripeTerminal@6.2.0` |
| [`stripe/sync-engine`](../../wiki/sources/stripe/github/source-github-sync-engine.md) | [2026-11-30](../../wiki/sources/stripe/github/changelog-github-sync-engine.md) | 2026-11-30 | **2026-12-30** | `default-branch@559fc8e` |

## Adyen (16)

| Repository | Last Ingest | Last Recorded Check | Next Due | Last Accepted Ref |
| --- | --- | --- | --- | --- |
| [`adyen/adyen-3ds2-android`](../../wiki/sources/adyen/github/source-github-adyen-3ds2-android.md) | [2026-08-19](../../wiki/sources/adyen/github/changelog-github-adyen-3ds2-android.md) | 2026-10-07 | **2026-11-07** | `adyen-3ds2-android@2.2.27` |
| [`adyen/adyen-3ds2-ios`](../../wiki/sources/adyen/github/source-github-adyen-3ds2-ios.md) | [2026-08-19](../../wiki/sources/adyen/github/changelog-github-adyen-3ds2-ios.md) | 2026-10-07 | **2026-11-07** | `adyen-3ds2-ios@2.4.4` |
| [`adyen/adyen-3ds2-ios-swift`](../../wiki/sources/adyen/github/source-github-adyen-3ds2-ios-swift.md) | [2026-08-29](../../wiki/sources/adyen/github/changelog-github-adyen-3ds2-ios-swift.md) | 2026-10-07 | **2026-11-07** | `adyen-3ds2-ios-swift@3.0.1` |
| [`adyen/adyen-android`](../../wiki/sources/adyen/github/source-github-adyen-android.md) | [2026-12-27](../../wiki/sources/adyen/github/changelog-github-adyen-android.md) | 2026-12-27 | 2027-01-03 | `adyen-android@5.23.0` |
| [`adyen/adyen-ios`](../../wiki/sources/adyen/github/source-github-adyen-ios.md) | [2026-12-27](../../wiki/sources/adyen/github/changelog-github-adyen-ios.md) | 2026-12-27 | 2027-01-03 | `adyen-ios@5.28.0` |
| [`adyen/adyen-magento2`](../../wiki/sources/adyen/github/source-github-adyen-magento2.md) | [2026-08-25](../../wiki/sources/adyen/github/changelog-github-adyen-magento2.md) | 2026-08-25 | **2026-09-25** | `adyen/module-payment@11.0.0` |
| [`adyen/adyen-node-api-library`](../../wiki/sources/adyen/github/source-github-adyen-node-api-library.md) | [2026-12-30](../../wiki/sources/adyen/github/changelog-github-adyen-node-api-library.md) | 2026-12-30 | 2027-01-30 | `@adyen/api-library@32.3.0` |
| [`adyen/adyen-php-api-library`](../../wiki/sources/adyen/github/source-github-adyen-php-api-library.md) | [2026-10-29](../../wiki/sources/adyen/github/changelog-github-adyen-php-api-library.md) | 2026-10-29 | **2026-11-29** | `adyen-php-api-library@30.1.0` |
| [`adyen/adyen-pos-mobile-ios`](../../wiki/sources/adyen/github/source-github-adyen-pos-mobile-ios.md) | [2026-10-30](../../wiki/sources/adyen/github/changelog-github-adyen-pos-mobile-ios.md) | 2026-10-30 | **2026-11-06** | `AdyenPOS@3.22.0` |
| [`adyen/adyen-pos-mobile-ios-test`](../../wiki/sources/adyen/github/source-github-adyen-pos-mobile-ios-test.md) | [2026-10-30](../../wiki/sources/adyen/github/changelog-github-adyen-pos-mobile-ios-test.md) | 2026-10-30 | On demand | `AdyenPOS@3.22.0` |
| [`adyen/adyen-postman`](../../wiki/sources/adyen/github/source-github-adyen-postman.md) | [2026-10-07](../../wiki/sources/adyen/github/changelog-github-adyen-postman.md) | 2026-10-07 | **2026-11-07** | `default-branch@78874d7` |
| [`adyen/adyen-react-native`](../../wiki/sources/adyen/github/source-github-adyen-react-native.md) | [2026-12-27](../../wiki/sources/adyen/github/changelog-github-adyen-react-native.md) | 2026-12-27 | 2027-01-03 | `@adyen/react-native@2.15.2` |
| [`adyen/adyen-sdk-automation`](../../wiki/sources/adyen/github/source-github-adyen-sdk-automation.md) | [2026-11-30](../../wiki/sources/adyen/github/changelog-github-adyen-sdk-automation.md) | 2026-11-30 | On demand | `default-branch@ae7e576` |
| [`adyen/adyen-web`](../../wiki/sources/adyen/github/source-github-adyen-web.md) | [2026-12-27](../../wiki/sources/adyen/github/changelog-github-adyen-web.md) | 2026-12-27 | 2027-01-03 | `@adyen/adyen-web@6.51.0` |
| [`adyen/adyen-wechatpay-ios`](../../wiki/sources/adyen/github/source-github-adyen-wechatpay-ios.md) | [2026-08-26](../../wiki/sources/adyen/github/changelog-github-adyen-wechatpay-ios.md) | 2026-08-26 | **2026-09-26** | `AdyenWeChatPayInternal@2.2.0` |
| [`adyen/release-automation-action`](../../wiki/sources/adyen/github/source-github-release-automation-action.md) | [2026-11-30](../../wiki/sources/adyen/github/changelog-github-release-automation-action.md) | 2026-11-30 | On demand | `default-branch@3a1c5cb` |

## Metronome (3)

| Repository | Last Ingest | Last Recorded Check | Next Due | Last Accepted Ref |
| --- | --- | --- | --- | --- |
| [`metronome-industries/ai`](../../wiki/sources/metronome/github/source-github-ai.md) | [2026-12-30](../../wiki/sources/metronome/github/changelog-github-ai.md) | 2026-08-15 | **2026-09-15** | `default-branch@0519b4b` |
| [`metronome-industries/metronome-node`](../../wiki/sources/metronome/github/source-github-metronome-node.md) | [2026-10-31](../../wiki/sources/metronome/github/changelog-github-metronome-node.md) | 2026-10-31 | **2026-11-30** | `@metronome/sdk@3.11.0` |
| [`metronome-industries/terraform-provider-metronome`](../../wiki/sources/metronome/github/source-github-terraform-provider-metronome.md) | [2026-08-15](../../wiki/sources/metronome/github/changelog-github-terraform-provider-metronome.md) | 2026-10-31 | On demand | `terraform-provider-metronome@0.1.0-alpha.3` |

## Remaining Repositories (2)

Both are [disabled in the registry](https://github.com/pigheadno4/my-wiki-v3/blob/d7b3101c1a053855493cddbc14148b2939b97436/tracking/github/repo-registry.toml). The [November 30 review](ingest-inventory-2026-11-30.md) records the exclusions. Neither repository has a pending item.

| Repository | Registry Status | Previous Review |
| --- | --- | --- |
| [`metronome-industries/ai-eval`](https://github.com/Metronome-Industries/ai-eval) | Disabled | Archived fork at `59193aa`. The [parent AI source](../../wiki/sources/metronome/github/source-github-ai.md) covers the scenarios, testing guide and scorecard. |
| [`metronome-industries/mintlify-docs`](https://github.com/Metronome-Industries/mintlify-docs) | Disabled | `85941ce` contained a generic Mintlify starter, not Metronome product documentation. |
