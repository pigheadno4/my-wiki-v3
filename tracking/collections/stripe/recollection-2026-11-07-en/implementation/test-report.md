# Collector validation

28 focused tests PASS. Full unit suite: 836 tests, four failures in GitHub registry expectations unrelated to the Stripe collector:

- `test_adyen_postman_has_reviewed_checkout_terminal_policy (test_github_registry.RegistryTests.test_adyen_postman_has_reviewed_checkout_terminal_policy)`
- `test_braintree_graphql_api_has_reviewed_commit_policy (test_github_registry.RegistryTests.test_braintree_graphql_api_has_reviewed_commit_policy)`
- `test_paypal_messages_ios_uses_the_reviewed_release_capsule (test_github_registry.RegistryTests.test_paypal_messages_ios_uses_the_reviewed_release_capsule)`
- `test_registry_matches_appendix_a_inventory_and_collection_cadence (test_github_registry.RegistryTests.test_registry_matches_appendix_a_inventory_and_collection_cadence)`

These same four registry failures were observed in the first full-suite run. Registry policy, tests and other providers were not changed by this task. Full final output: [log](full-unit-suite-final.txt).
