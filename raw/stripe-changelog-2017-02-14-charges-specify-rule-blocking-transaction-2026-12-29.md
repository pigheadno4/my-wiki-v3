<!-- Source URL: https://docs.stripe.com/changelog/2017-02-14/charges-specify-rule-blocking-transaction -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Charges now specify the ID for the rule blocking a transaction, which can be expanded

## What’s new

Updates the `outcome[rule]` property on the `Charge` object to contain the ID of the rule that blocked the charge. Previously, `outcome[rule]` contained the entire `Rule` object. You can [expand this property](https://docs.stripe.com/api.md?api-version=2024-06-20#expanding_objects) when retrieving charges to render the full `Rule` object as before.

## Impact

The `Charge` object `outcome[rule]` and `dispute` properties now contain IDs instead of full objects, supporting expandable fields.

## Changes

#### REST API

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.outcome.rule` | Changed | `nullable(map(string: string)) → expandable($Radar.Rule)` |
| `Charge.outcome.ruleset` | Changed | `nullable(map(string: string)) → expandable($Ruleset)` |

#### Ruby

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge::Outcome.rule` | Changed | `nullable(map(string: string)) → expandable($Radar.Rule)` |
| `Charge::Outcome.ruleset` | Changed | `nullable(map(string: string)) → expandable($Ruleset)` |

#### Python

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.Outcome.rule` | Changed | `nullable(map(string: string)) → expandable($Radar.Rule)` |
| `Charge.Outcome.ruleset` | Changed | `nullable(map(string: string)) → expandable($Ruleset)` |

#### PHP

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.outcome.rule` | Changed | `nullable(map(string: string)) → expandable($Radar.Rule)` |
| `Charge.outcome.ruleset` | Changed | `nullable(map(string: string)) → expandable($Ruleset)` |

#### Java

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.outcome.rule` | Changed | `nullable(map(string: string)) → expandable($Radar.Rule)` |
| `Charge.outcome.ruleset` | Changed | `nullable(map(string: string)) → expandable($Ruleset)` |

#### Node.js

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Fields | Change | From → to |
| --- | --- | --- |
| `Charge.outcome.rule` | Changed | `map(string: string) \| null → expandable(Radar.Rule)` |
| `Charge.outcome.ruleset` | Changed | `map(string: string) \| null → expandable(Ruleset)` |

#### Go

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Fields | Change | From → to |
| --- | --- | --- |
| `ChargeOutcome.Rule` | Changed | `nullable(map(string: string)) → expandable($Radar.Rule)` |
| `ChargeOutcome.Ruleset` | Changed | `nullable(map(string: string)) → expandable($Ruleset)` |

#### .NET

|  | Change | Resource |
| --- | --- | --- |
|  | Added | `Ruleset` |

| Field | Change | From → to |
| --- | --- | --- |
| `Charge.Outcome.Ruleset` | Changed | `nullable(map(string: string)) → expandable($Ruleset)` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2017-02-14`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
