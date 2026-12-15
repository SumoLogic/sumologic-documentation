---
id: snowflake-logs-source
title: Snowflake Logs Source
sidebar_label: Snowflake Logs
keywords:
  - cloud-to-cloud
  - snowflake-logs
description: Learn how to collect the row data from the supported global tables (QUERY_HISTORY, LOGIN_HISTORY, SESSIONS, GRANTS_TO_USERS, DATA_TRANSFER_HISTORY, STAGES, GRANTS_TO_ROLES, USERS and Custom Events) and send it to Sumo Logic.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/integrations/security-threat-detection/snowflake.png')} alt="logo" width="150" />

Snowflake is a leading cloud data platform known for its scalable, innovative data warehousing and analytics solutions. It provides organizations with reliable and flexible tools to support data-driven decision-making. Snowflake enables seamless access to essential tables, allowing you to efficiently retrieve data, monitor key metrics, optimize data management processes, and enhance visibility and control over your Snowflake environment.

:::note
Upgrade the Snowflake Logs source to the latest version 2.x.x for seamless data collection experience. Older versions may be discontinued, so upgrading ensures continued support and the latest improvements. For upgrade instructions, see [Cloud-to-Cloud Source Versions](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/cloud-to-cloud-source-versions/)
:::

## Data collected

The data will be collected from Snowflake's database using the connection string from the following log types and their respective tables:

| Polling Interval | Data |
| :--- | :--- |
| 5 minutes | [Query History Logs](https://docs.snowflake.com/en/sql-reference/account-usage/query_history) |
| 5 minutes | [Security Logs](https://docs.snowflake.com/en/sql-reference/account-usage) |
| 5 minutes | [Custom Event Logs](https://docs.snowflake.com/en/developer-guide/logging-tracing/event-table-setting-up) |

:::info
* Ensure you have the Snowflake custom role with the necessary permissions to collect the Snowflake logs from its database.
* There is an expected data latency of up to 3 hours when retrieving data from the Snowflake database. [Learn more](https://docs.snowflake.com/en/sql-reference/account-usage#data-latency).
* Permissions required for custom user role:
  * USAGE on the database(s) and schema(s) containing the logs/views you want to ingest.
  * SELECT on the specific tables/views to be read.
  * USAGE on the compute warehouse to be used for queries.
  * USAGE on the integration object (if using external stages).
:::

## Setup

### Vendor configuration

The Snowflake Logs source requires you to provide the following data to set up the integration:

- **Account Identifier**. An account identifier uniquely identifies a Snowflake account within your organization, as well as throughout the global network of Snowflake-supported cloud platforms and cloud regions. For more information, see [Account identifiers](https://docs.snowflake.com/en/user-guide/admin-account-identifier).
- **Username**. Snowflake account's login username. For example, `SUMOLOGIC`.
- **Password**. Snowflake account's login password. For example, `yufncixxxxxxxxxp55hbdy7`.
- **Programmatic Access Token**. Collect your Snowflake Programmatic Access Token following the instructions in the [Snowflake Documentation](https://docs.snowflake.com/en/user-guide/programmatic-access-tokens).
  :::note
  Starting November 2025, Snowflake will block single-factor authentication (password-only sign-ins) as part of their enhanced security protocols. Sumo Logic recommends that you update your integration to [Programmatic Access Tokens (PATs)](https://docs.snowflake.com/en/user-guide/programmatic-access-tokens) before 1st November 2025 to ensure continued access.
  :::

Once you have all the required values, set up the source configuration to collect your desired log types available in the configuration section.

### Source configuration

When you create a Snowflake Logs source, you add it to a Sumo Logic hosted collector. Before creating the source, identify the hosted collector you want to use or create a new hosted collector. For instructions, see [Configure a Hosted Collector and Source](/docs/send-data/hosted-collectors/configure-hosted-collector).

To configure a Snowflake source:
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. On the Collection page, find your hosted collector and click **Add Source**.
1. Search for and select **Snowflake**.
1. Enter a **Name** for the source. The description is optional.
1. (Optional) For **Source Category**, enter any string to tag the output collected from the source. Category metadata is stored in a searchable field called `_sourceCategory`.
1. (Optional) **Fields**. Click the **+Add** button to define the fields you want to associate. Each field needs a name (key) and value.
   * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
   * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic that does not exist in the Fields schema it is ignored, known as dropped.
1. **Snowflake Account Identifier**. Enter your Snowflake account [name](#vendor-configuration).
1. **Authentication Configuration**. Sumo Logic provides two different ways to configure: **Basic** and **Programmatic Access Token**.
    - **Basic**:
      1. In **Snowflake Username**, enter your Snowflake login [username](#vendor-configuration).
      1. In **Snowflake Password**, enter your Snowflake login [password](#vendor-configuration).
    - **Programmatic Access Token**:
      1. In **Snowflake Programmatic Access Token**, enter your Programmatic Access Token collected from the [Snowflake platform](#vendor-configuration).
1. **Log Types**. Select the types of logs you want to collect data from:
    - **Collect Query History Logs**. This configuration option will collect data from `SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY`.
    - **Collect Security Logs**. This configuration option will collect data from `SNOWFLAKE.ACCOUNT_USAGE.LOGIN_HISTORY`, `SNOWFLAKE.ACCOUNT_USAGE.SESSIONS`, `SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_USERS`, `SNOWFLAKE.ACCOUNT_USAGE.DATA_TRANSFER_HISTORY`, `SNOWFLAKE.ACCOUNT_USAGE.STAGES`,`SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_ROLES`, and `SNOWFLAKE.ACCOUNT_USAGE.USERS` tables.
    - **Collect Custom Event Logs (Format: DATABASE.SCHEMA.TABLE)**. Your custom event tables. The custom event tables should have the table schema as mentioned in [Snowflake's event table schema documentation](https://docs.snowflake.com/en/developer-guide/logging-tracing/event-table-columns#label-event-table-schema). For example, `SNOWFLAKE_LEARNING_DATABASE.MY_DATABASE_SCHEMA.MY_CUSTOM_EVENT_TABLE`.
        :::note
        * The Snowflake Custom Events feature does not support timestamps with time zones when storing generated data in custom tables. Consequently, data is stored according to the Snowflake account's current time zone. Changing the account's time zone after a source has been configured to collect custom events can lead to data duplication or loss. Therefore, it is recommended not to change the time zone setting once the source has been configured to collect custom events.
        * The custom event table should have a column with the name `TIMESTAMP`.
        :::
1. **Polling Interval**. The polling interval is set for 5 minutes by default and can be configured to a maximum of 60 minutes. You can adjust it based on your needs. This sets how often the source checks for new data.
1. **Processing Rules for Logs**. Configure any desired filters, such as allowlist, denylist, hash, or mask, as described in [Create a Processing Rule](/docs/send-data/collection/processing-rules/create-processing-rule).
1. When you are finished configuring the source, click **Save**.

:::info
After configuring the Snowflake Logs source, consider installing the Sumo Logic app for [Snowflake Logs](/docs/integrations/saas-cloud/snowflake-logs/) to visualize and analyze the collected data using prebuilt dashboards and monitor alerts.
:::

## JSON schema

Sources can be configured using UTF-8 encoded JSON files with the Collector Management API. See [Use JSON to Configure Sources](/docs/send-data/use-json-configure-sources) for details. 

| Parameter | Type | Value | Required | Description |
|:--|:--|:--|:--|:--|
| schemaRef | JSON Object  | `{"type":"Snowflake Logs"}` | Yes | Define the specific schema type. |
| sourceType | String | `"Universal"` | Yes | Type of source. |
| config | JSON Object | [Configuration object](#configuration-object) | Yes | Source type specific values. |

### Configuration object

| Parameter | Type | Required | Default | Description | Example |
|:--|:--|:--|:--|:--|:--|
| name | String | Yes | `null` | Type a desired name of the source. The name must be unique per Collector. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_source`. | `"mySource"` |
| description | String | No | `null` | Type a description of the source. | `"Testing source"`
| category | String | No | `null` | Type a category of the source. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_sourceCategory`. See [best practices](/docs/send-data/best-practices) for details. | `"mySource/test"`
| fields | JSON Object | No | `null` | JSON map of key-value fields (metadata) to apply to the Collector or source. Use the boolean field _siemForward to enable forwarding to SIEM.|`{"_siemForward": false, "fieldA": "valueA"}` |
| userName | String | Yes | `null` | Snowflake account login username. | `SUMOLOGIC` |
| password | String | Yes | `null` | Snowflake account login password. | `yufncixxxxxxxxxp55hbdy7` |
| patToken | String | Yes | `null` | Your Snowflake programmatic access token. | |
| accountIdentifier | String | Yes | `null` | Snowflake account name. | `qabbxxr-hj65789` |
| collectQueryHistory | Boolean | No | `false` | The boolean value to collect the query history tables. | `SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY` |
| collectSecurity | Boolean | No | `false` | The boolean value to collect the security tables. | <ul><li>`SNOWFLAKE.ACCOUNT_USAGE.LOGIN_HISTORY`</li><li>`SNOWFLAKE.ACCOUNT_USAGE.SESSIONS`</li><li>`SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_USERS`</li><li>`SNOWFLAKE.ACCOUNT_USAGE.DATA_TRANSFER_HISTORY`</li><li>`SNOWFLAKE.ACCOUNT_USAGE.STAGES`</li><li>`SNOWFLAKE.ACCOUNT_USAGE.USERS`</li><li>`SNOWFLAKE.ACCOUNT_USAGE.GRANTS_TO_ROLES`</li></ul> |
| collectEventTable | Boolean | No | `false` | The boolean value to collect the custom event tables. | `DATABASE.SCHEMA.TABLE` |
| customEventTables | String | No | `null` | List of custom table names from which the data should be collected. |  |
| pollingInterval | Integer | Yes | `5 minutes` | Time interval (in minutes) after which the source will check for new data. |  |

### JSON example

```json reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/snowflake-logs/example.json
```

### Terraform example

```sh reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/snowflake-logs/example.tf
```

## FAQ

:::info
Learn more about [Cloud-to-Cloud sources](/docs/c2c/info).
:::
