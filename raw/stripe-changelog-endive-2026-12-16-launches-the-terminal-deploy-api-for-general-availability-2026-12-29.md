<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/launches-the-terminal-deploy-api-for-general-availability -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Makes Terminal app deployment by API generally available

## What’s new

Makes [API deployment of Terminal apps](https://docs.stripe.com/terminal/features/apps-on-devices/deploy-with-api.md) generally available. It includes four API resources and five webhook events for managing [Apps on Devices](https://docs.stripe.com/terminal/features/apps-on-devices/overview.md) deployments on compatible Terminal readers.

The resources are:

- **[Device Deploy Groups](https://docs.stripe.com/api/terminal/device_deploy_groups.md?api-version=2026-12-16.endive):** Organize readers into groups that share the same app deployment configuration.
- **[Deploy Plans](https://docs.stripe.com/api/terminal/deploy_plans.md?api-version=2026-12-16.endive):** Define and control progressive rollouts of app versions to a Device Deploy Group, with support for [activating](https://docs.stripe.com/api/terminal/deploy_plans/activate.md?api-version=2026-12-16.endive), [pausing](https://docs.stripe.com/api/terminal/deploy_plans/pause.md?api-version=2026-12-16.endive), and [advancing](https://docs.stripe.com/api/terminal/deploy_plans/advance.md?api-version=2026-12-16.endive) deployments. Rollouts can also uninstall app versions.
- **[Device Assets](https://docs.stripe.com/api/terminal/device_assets.md?api-version=2026-12-16.endive):** Represent Android apps that you can deploy to readers.
- **[Device Asset Versions](https://docs.stripe.com/api/terminal/device_asset_versions.md?api-version=2026-12-16.endive):** Represent specific versions of a Device Asset, subject to app review before deployment.

Also adds properties to existing resources:

- The [Reader](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.endive) resource now includes [deployment_details](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.endive#terminal_reader_object-deployment_details), [device_deploy_group](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.endive#terminal_reader_object-device_deploy_group), and [software](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.endive#terminal_reader_object-software) properties.
- The [Location](https://docs.stripe.com/api/terminal/locations/object.md?api-version=2026-12-16.endive) resource now includes [device_deploy_groups](https://docs.stripe.com/api/terminal/locations/object.md?api-version=2026-12-16.endive#terminal_location_object-device_deploy_groups) and [device_deploy_group_details](https://docs.stripe.com/api/terminal/locations/object.md?api-version=2026-12-16.endive#terminal_location_object-device_deploy_group_details) properties.

Five webhook events report app review outcomes and provide deployment status updates:

- [terminal.device_asset_version.app_review_approved](https://docs.stripe.com/api/events/types.md?api-version=2026-12-16.endive#event_types-terminal.device_asset_version.app_review_approved)
- [terminal.device_asset_version.app_review_rejected](https://docs.stripe.com/api/events/types.md?api-version=2026-12-16.endive#event_types-terminal.device_asset_version.app_review_rejected)
- [terminal.reader.deployment_deferred](https://docs.stripe.com/api/events/types.md?api-version=2026-12-16.endive#event_types-terminal.reader.deployment_deferred)
- [terminal.reader.deployment_failed](https://docs.stripe.com/api/events/types.md?api-version=2026-12-16.endive#event_types-terminal.reader.deployment_failed)
- [terminal.reader.deployment_succeeded](https://docs.stripe.com/api/events/types.md?api-version=2026-12-16.endive#event_types-terminal.reader.deployment_succeeded)

## Impact

You can now use the API to [deploy and uninstall Terminal reader apps](https://docs.stripe.com/terminal/features/apps-on-devices/deploy-with-api.md). You need to have [Apps on Devices](https://docs.stripe.com/terminal/features/apps-on-devices/overview.md) access.

This change doesn’t affect [Dashboard app deployment](https://docs.stripe.com/terminal/features/apps-on-devices/deploy-in-dashboard.md).

If you used API app deployment in preview, you no longer need to use the Deploy API beta flag, but you do still need Apps on Devices access. Before upgrading to `2026-12-16.endive`, check how your integration handles these responses:

- **Device Asset Versions:** Always have a [status](https://docs.stripe.com/api/terminal/device_asset_versions/object.md?api-version=2026-12-16.endive#terminal_device_asset_version_object-status), which can be `awaiting_review`, `approved`, `rejected`, `archived`, `ready_for_upload`, `validating`, `failed`, or `expired`. If your integration validates status values against a fixed list, make sure it accepts these values.
- **Deploy Plans:** Always have a [current_rollout_stage](https://docs.stripe.com/api/terminal/deploy_plans/object.md?api-version=2026-12-16.endive#terminal_deploy_plan_object-current_rollout_stage). Older non-progressive plans without recorded stage statistics now include current stage data in both `current_rollout_stage` and the [activated_rollout_stages](https://docs.stripe.com/api/terminal/deploy_plans/object.md?api-version=2026-12-16.endive#terminal_deploy_plan_object-activated_rollout_stages) list. If your integration uses an omitted current stage or an empty activated stage list to identify those plans, update that logic.

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Endpoints | Change | Resources |
| --- | --- | --- |
| `activate`, `advance`, `create`, `list`, `pause`, `retrieve` | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive`, `update` | Added | [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `create`, `delete`, `list`, `retrieve`, `update` | Added | [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `device_deploy_group_details`, `device_deploy_groups` | Added | [Terminal.Location](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `device_deploy_groups` | Added | [Terminal.Location#update](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `device_deploy_group` | Added | [Terminal.Location#list](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `deployment_details`, `device_deploy_group`, `software` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `deployment_details`, `device_deploy_group` | Added | [Terminal.Reader#list](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

| Values | Change | Enums |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected`, `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | [Event.type](/api/events/object?api-version=2026-12-16.endive#event_object-type), [WebhookEndpoint#update.enabled_events](/api/webhook_endpoints/update?api-version=2026-12-16.endive#update_webhook_endpoint-enabled_events), [WebhookEndpoint#create.enabled_events](/api/webhook_endpoints/create?api-version=2026-12-16.endive#create_webhook_endpoint-enabled_events) |

|  | Change | Event types |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected` | Added | `Terminal.DeviceAssetVersion` |
| `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | `Terminal.Reader` |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal::DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [Terminal::DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [Terminal::DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [Terminal::DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `advance`, `create`, `list`, `pause`, `retrieve` | Added | [Terminal::DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive`, `update` | Added | [Terminal::DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [Terminal::DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `create`, `delete`, `list`, `retrieve`, `update` | Added | [Terminal::DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_deploy_group_details`, `device_deploy_groups` | Added | [Terminal::Location](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `device_deploy_groups` | Added | [Terminal::LocationUpdateParams](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `device_deploy_group` | Added | [Terminal::LocationListParams](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `deployment_details`, `device_deploy_group`, `software` | Added | [Terminal::Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `deployment_details`, `device_deploy_group` | Added | [Terminal::ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `advance`, `create`, `list`, `pause`, `retrieve` | Added | [terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `archive`, `create`, `list`, `modify`, `retrieve`, `unarchive` | Added | [terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `create`, `delete`, `list`, `modify`, `retrieve` | Added | [terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_deploy_group_details`, `device_deploy_groups` | Added | [Terminal.Location](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `device_deploy_groups` | Added | [terminal.LocationModifyParams](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `deployment_details`, `device_deploy_group`, `software` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `device_deploy_group` | Added | [terminal.LocationListParams](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `deployment_details`, `device_deploy_group` | Added | [terminal.ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

| Values | Change | Enums |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected`, `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | [Event.type](/api/events/object?api-version=2026-12-16.endive#event_object-type), [WebhookEndpointModifyParams.enabled_events](/api/webhook_endpoints/update?api-version=2026-12-16.endive#update_webhook_endpoint-enabled_events), [WebhookEndpointCreateParams.enabled_events](/api/webhook_endpoints/create?api-version=2026-12-16.endive#create_webhook_endpoint-enabled_events) |

|  | Change | Event types |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected` | Added | `terminal.DeviceAssetVersion` |
| `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | `terminal.Reader` |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `advance`, `all`, `create`, `pause`, `retrieve` | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `all`, `archive`, `create`, `retrieve`, `unarchive`, `update` | Added | [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `all`, `archive`, `create`, `retrieve`, `unarchive` | Added | [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `all`, `create`, `delete`, `retrieve`, `update` | Added | [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_deploy_group_details`, `device_deploy_groups` | Added | [Terminal.Location](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `device_deploy_groups` | Added | [Terminal\Location.update().$params](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `deployment_details`, `device_deploy_group`, `software` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `device_deploy_group` | Added | [Terminal\Location.all().$params](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `deployment_details`, `device_deploy_group` | Added | [Terminal\Reader.all().$params](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

| Values | Change | Enum |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected`, `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | [Event.type](/api/events/object?api-version=2026-12-16.endive#event_object-type) |

|  | Change | Event types |
| --- | --- | --- |
| `TERMINAL_DEVICE_ASSET_VERSION_APP_REVIEW_APPROVED`, `TERMINAL_DEVICE_ASSET_VERSION_APP_REVIEW_REJECTED` | Added | `Terminal.DeviceAssetVersion` |
| `TERMINAL_READER_DEPLOYMENT_DEFERRED`, `TERMINAL_READER_DEPLOYMENT_FAILED`, `TERMINAL_READER_DEPLOYMENT_SUCCEEDED` | Added | `Terminal.Reader` |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `advance`, `create`, `list`, `pause`, `retrieve` | Added | [terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive`, `update` | Added | [terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `create`, `delete`, `list`, `retrieve`, `update` | Added | [terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `deviceDeployGroupDetails`, `deviceDeployGroups` | Added | [terminal.Location](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `deviceDeployGroups` | Added | [terminal.LocationUpdateParams](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `deviceDeployGroup` | Added | [terminal.LocationListParams](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `deploymentDetails`, `deviceDeployGroup`, `software` | Added | [terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `deploymentDetails`, `deviceDeployGroup` | Added | [terminal.ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

| Values | Change | Enums |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected`, `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | [WebhookEndpointUpdateParams.enabledEvents](/api/webhook_endpoints/update?api-version=2026-12-16.endive#update_webhook_endpoint-enabled_events), [WebhookEndpointCreateParams.enabledEvents](/api/webhook_endpoints/create?api-version=2026-12-16.endive#create_webhook_endpoint-enabled_events) |

|  | Change | Event types |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected` | Added | `terminal.DeviceAssetVersion` |
| `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | `terminal.Reader` |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `advance`, `create`, `list`, `pause`, `retrieve` | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive`, `update` | Added | [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `archive`, `create`, `list`, `retrieve`, `unarchive` | Added | [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `create`, `del`, `list`, `retrieve`, `update` | Added | [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_deploy_group_details`, `device_deploy_groups` | Added | [Terminal.Location](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `device_deploy_groups` | Added | [Terminal.LocationUpdateParams](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `device_deploy_group` | Added | [Terminal.LocationListParams](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `deployment_details`, `device_deploy_group`, `software` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `deployment_details`, `device_deploy_group` | Added | [Terminal.ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

| Values | Change | Enums |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected`, `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | [Event.type](/api/events/object?api-version=2026-12-16.endive#event_object-type), [WebhookEndpointUpdateParams.enabled_events](/api/webhook_endpoints/update?api-version=2026-12-16.endive#update_webhook_endpoint-enabled_events), [WebhookEndpointCreateParams.enabled_events](/api/webhook_endpoints/create?api-version=2026-12-16.endive#create_webhook_endpoint-enabled_events) |

|  | Change | Event types |
| --- | --- | --- |
| `TerminalDeviceAssetVersionAppReviewApprovedEvent`, `TerminalDeviceAssetVersionAppReviewRejectedEvent` | Added | `Terminal.DeviceAssetVersion` |
| `TerminalReaderDeploymentDeferredEvent`, `TerminalReaderDeploymentFailedEvent`, `TerminalReaderDeploymentSucceededEvent` | Added | `Terminal.Reader` |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [TerminalDeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [TerminalDeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [TerminalDeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [TerminalDeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Activate`, `Advance`, `Get`, `List`, `New`, `Pause` | Added | [TerminalDeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `Archive`, `Get`, `List`, `New`, `Unarchive`, `Update` | Added | [TerminalDeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `Archive`, `Get`, `List`, `New`, `Unarchive` | Added | [TerminalDeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `Del`, `Get`, `List`, `New`, `Update` | Added | [TerminalDeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DeviceDeployGroupDetails`, `DeviceDeployGroups` | Added | [TerminalLocation](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `DeviceDeployGroups` | Added | [TerminalLocationParams](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `DeviceDeployGroup` | Added | [TerminalLocationListParams](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `DeploymentDetails`, `DeviceDeployGroup`, `Software` | Added | [TerminalReader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `DeploymentDetails`, `DeviceDeployGroup` | Added | [TerminalReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

| Values | Change | Enum |
| --- | --- | --- |
| `terminal.device_asset_version.app_review_approved`, `terminal.device_asset_version.app_review_rejected`, `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed`, `terminal.reader.deployment_succeeded` | Added | [Event.Type](/api/events/object?api-version=2026-12-16.endive#event_object-Type) |

|  | Change | Event types |
| --- | --- | --- |
| `EventTypeTerminalDeviceAssetVersionAppReviewApproved`, `EventTypeTerminalDeviceAssetVersionAppReviewRejected` | Added | `TerminalDeviceAssetVersion` |
| `EventTypeTerminalReaderDeploymentDeferred`, `EventTypeTerminalReaderDeploymentFailed`, `EventTypeTerminalReaderDeploymentSucceeded` | Added | `TerminalReader` |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object), [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object), [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object), [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Activate`, `Advance`, `Create`, `Get`, `List`, `Pause` | Added | [Terminal.DeployPlan](/api/terminal/deploy_plans/object?api-version=2026-12-16.endive#terminal_deploy_plan_object) |
| `Archive`, `Create`, `Get`, `List`, `Unarchive`, `Update` | Added | [Terminal.DeviceAssetVersion](/api/terminal/device_asset_versions/object?api-version=2026-12-16.endive#terminal_device_asset_version_object) |
| `Archive`, `Create`, `Get`, `List`, `Unarchive` | Added | [Terminal.DeviceAsset](/api/terminal/device_assets/object?api-version=2026-12-16.endive#terminal_device_asset_object) |
| `Create`, `Delete`, `Get`, `List`, `Update` | Added | [Terminal.DeviceDeployGroup](/api/terminal/device_deploy_groups/object?api-version=2026-12-16.endive#terminal_device_deploy_group_object) |

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DeviceDeployGroupDetails`, `DeviceDeployGroups` | Added | [Terminal.Location](/api/terminal/locations/object?api-version=2026-12-16.endive#terminal_location_object) |
| `DeviceDeployGroups` | Added | [Terminal.LocationUpdateOptions](/api/terminal/locations/update?api-version=2026-12-16.endive#update_terminal_location) |
| `DeviceDeployGroup` | Added | [Terminal.LocationListOptions](/api/terminal/locations/list?api-version=2026-12-16.endive#list_terminal_locations) |
| `DeploymentDetails`, `DeviceDeployGroup`, `Software` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |
| `DeploymentDetails`, `DeviceDeployGroup` | Added | [Terminal.ReaderListOptions](/api/terminal/readers/list?api-version=2026-12-16.endive#list_terminal_reader) |

|  | Change | Event types |
| --- | --- | --- |
| `TerminalDeviceAssetVersionAppReviewApproved`, `TerminalDeviceAssetVersionAppReviewRejected` | Added | `Terminal.DeviceAssetVersion` |
| `TerminalReaderDeploymentDeferred`, `TerminalReaderDeploymentFailed`, `TerminalReaderDeploymentSucceeded` | Added | `Terminal.Reader` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds a seconds-based timestamp for when a Terminal reader last reported to Stripe](https://docs.stripe.com/changelog/endive/2026-12-16/terminal-reader-last-reported-at.md)
