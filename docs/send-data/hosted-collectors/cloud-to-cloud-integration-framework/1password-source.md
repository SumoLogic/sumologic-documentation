---
id: 1password-source
title: 1Password Source
sidebar_label: 1Password
image: 'https://app_icons.s3.amazonaws.com/1Password.png'
keywords:
  - cloud-to-cloud
  - 1password
description: The 1Password Source provides a secure endpoint to receive audit events, sign-in attempts, and item usage from the 1Password Events API.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src="https://app_icons.s3.amazonaws.com/1Password.png" alt="1Password icon" width="80"/>

The 1Password source provides a secure endpoint to receive audit events, sign-in attempts, and item usage from the [1Password Events API](https://www.1password.dev/events-api/v3/reference). It securely stores the required authentication, scheduling, and state tracking information.

:::note
Upgrade the 1Password source to the latest version 2.x.x for seamless data collection experience. Older versions may be discontinued, so upgrading ensures continued support and the latest improvements. For upgrade instructions, see [Cloud-to-Cloud Source Versions](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/cloud-to-cloud-source-versions/)
:::

:::info
1Password is discontinuing Events API v1 and v2 on **June 30, 2027**, and source versions **1.x.x** will stop collecting data. To avoid any interruption, **upgrade to version 2.x.x before that date**. Version 2.x.x uses Events API v3 with an OAuth client ID and client secret instead of an API token, so [create an OAuth application](#vendor-configuration) first. For more information, see the [1Password Events API v2 reference](https://www.1password.dev/events-api/v2/reference) and the [migration guide](https://www.1password.dev/events-api/v3/migrate-from-v2).
:::

## Data collected

| Polling interval | Data |
| :--- | :--- |
| 5 min (configurable, 5 to 60 min) | [Audit events](https://www.1password.dev/events-api/v3/reference/retrieve-audit-events), which include sign-in attempts and item usage |

All event types come from one endpoint. Use the `category` field to tell them apart, for example `sign-in` or `vault-item-usage`. See [legacy event mappings](https://www.1password.dev/events-api/v3/data-availability#legacy-event-mappings). The log timestamp is `create_time`.

A new source collects events starting one polling interval before it starts, with no backfill.

## Setup

### Vendor configuration

You'll need a <a id="OAuthCredentials"></a> 1Password OAuth client ID and client secret. A legacy API token is not accepted. For more information, see the [1Password Events API reference](https://www.1password.dev/events-api/v3/reference). To create the OAuth application:

1. [Sign in](https://start.1password.com/signin) to your 1Password account as an owner or administrator.
1. Go to **Integrations** > **Events reporting**, and click **Continue with OAuth**.
1. Enter a name, keep the **View audit events** scope selected, and click **Next**.
1. Copy and save the **Client ID** and **Client secret**. The secret is shown only once.

Use the Events API endpoint that matches your account:

| Account | Events API endpoint |
| :--- | :--- |
| 1Password Business | `api.1password.com` |
| 1Password Enterprise | `api.ent.1password.com` |
| Canada | `api.1password.ca` |
| Europe | `api.1password.eu` |

### Source configuration

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also use the search bar at the top of the screen and enter **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. On the Collectors page, find your Sumo Logic hosted collector and click **Add Source**.
1. Search for and select **1Password**.
1. Enter a **Name** for the source. The **description** is optional.
1. (Optional) For **Source Category**, enter any string to tag the output collected from the source. Category [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) is stored in a searchable field called `_sourceCategory`.
1. (Optional) **Fields**. Click the **+Add** link to add custom log metadata [Fields](/docs/manage/fields).
   * Define the fields you want to associate, each field needs a name (key) and value.
      * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
      * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist, or is disabled in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.
1. **Events API Endpoint**. Select the endpoint for your account, as listed in [Vendor configuration](#vendor-configuration).
1. **Client ID**. Enter the client ID of the [OAuth application](#vendor-configuration).
1. **Client Secret**. Enter the client secret of the OAuth application.
1. (Optional) **Polling interval for audit events (minutes)**. From 5 to 60 minutes. The default is 5.
1. **Processing Rules**. Configure any desired filters, such as allowlist, denylist, hash, or mask, as described in [Create a Processing Rule](/docs/send-data/collection/processing-rules/create-processing-rule).
1. When you are finished configuring the source, click **Submit**.

:::tip
After configuring the 1Password source, consider installing the Sumo Logic app for [1Password](/docs/integrations/saas-cloud/1password) to visualize and analyze the collected data using prebuilt dashboards and monitor alerts.
:::

## JSON schema

Sources can be configured using UTF-8 encoded JSON files with the Collector Management API. See [how to use JSON to configure Sources](/docs/send-data/use-json-configure-sources) for more details.

| Parameter | Type | Value | Required | Description |
|:--|:--|:--|:--|:--|
| schemaRef | JSON Object  | `{"type":"1Password"}` | Yes | Define the specific schema type. |
| sourceType | String | `"Universal"` | Yes | Type of source. |
| config | JSON Object | [Configuration object](#configuration-object) | Yes | Source type specific values. |

### Configuration object

| Parameter | Type | Required | Default | Description | Example |
|:--|:--|:--|:--|:--|:--|
| name | String | Yes | `null` | Type a desired name of the source. The name must be unique per Collector. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_source`. | `"mySource"` |
| description | String | No | `null` | Type a description of the source. | `"Testing source"`
| category | String | No | `null` | Type a category of the source. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_sourceCategory`. See [best practices](/docs/send-data/best-practices) for details. | `"mySource/test"`
| fields | JSON Object | No | `null` | JSON map of key-value fields (metadata) to apply to the Collector or Source. |`{"fieldA": "valueA"}` |
| requestEndpoint | String | Yes | `api.1password.com` | Events API endpoint of your account, host name only: `api.1password.com`, `api.ent.1password.com`, `api.1password.ca`, or `api.1password.eu`. | `"api.1password.com"` |
| clientId | String | Yes | `null` | Client ID of the [OAuth application](#vendor-configuration). | `"<oauth-client-id>"` |
| clientSecret | String | Yes | `null` | Client secret of the [OAuth application](#vendor-configuration). It is write-only and never returned. | `"********"` |
| pollingIntervalAuditEventsMin | Integer | No | `5` | Polling interval in minutes, from 5 to 60. | `5` |

### JSON example

```json reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/1password/example.json
```

### Terraform example

```sh reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/1password/example.tf
```

## Limits

* The Events API allows 600 requests per minute and 30,000 per hour, shared with the other integrations of your account. See [rate limits](https://www.1password.dev/events-api/v3/conventions#rate-limits).
* Events older than 120 days can't be retrieved. See [`start_time`](https://www.1password.dev/events-api/v3/reference/retrieve-audit-events#parameter-start-time).

## Troubleshooting

After configuring your source, you should check the status of the source in the **Collectors** page >  **Status** column. If the source is not functioning as expected, you may see an error next to the Source Category column as shown below: 

<img src={useBaseUrl('img/send-data/1password-troubleshooting.jpg')} alt="Troubleshooting" style={{border: '1px solid gray'}} width="800" />

To resolve these errors:
- Make sure the **Events API Endpoint** matches your account. It starts with `api.`.
- Make sure the client ID and client secret are correct. A legacy API token is not accepted.
- If you see `401 Unauthorized` in the **Status** column, the credentials are invalid or revoked. Create a new OAuth application by following [these steps](#vendor-configuration), and update the source.
- If you see a `403` error, the OAuth application lacks the **View audit events** permission. See [permissions](https://www.1password.dev/events-api/v3/conventions).

## FAQ

:::info
Learn more about [Cloud-to-Cloud sources](/docs/c2c/info).
:::

## Additional resources

- Use the [1Password Automation Service Integration](/docs/integrations/outbound/integrations-via-api/1password/) to automate response actions directly from Cloud SOAR playbooks.