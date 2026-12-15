---
id: carbon-black-cloud-source
title: Carbon Black Cloud Source
sidebar_label: Carbon Black Cloud
keywords:
    - carbon-black-cloud
    - cloud-to-cloud
description: The Carbon Black Cloud Source provides a secure endpoint to receive data from the Carbon Black Cloud, Enriched Event Search, and Alerts APIs.
---

import ForwardToSiem from '/docs/reuse/forward-to-siem.md';
import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/integrations/security-threat-detection/vmcarecb.png')} alt="VMware Carbon Black Cloud icon" width="55"/>

The Carbon Black Cloud source provides a secure endpoint to receive data from the Carbon Black Cloud, Observations Search, Processes Search, and Alerts APIs. It securely stores the required authentication, scheduling, and state tracking information.

:::tip
The Event Forwarder is recommended by VMWare Carbon Black over APIs for obtaining large amounts of data from Carbon Black Cloud in real time. Sumo Logic recommends using the Event Forwarder in combination with a Sumo Logic Amazon S3 source instead of a Carbon Black Cloud source. For details, see [how to collect logs for Carbon Black](/docs/integrations/security-threat-detection/vmware-carbon-black).
:::

## Data collected

| Polling Interval | Data |
| :--- | :--- |
| 5 min |  Events data |

## Setup

### Vendor configuration

To grant access to your data you'll need to provide credentials from Carbon Black. There are three APIs this source collects from and you need to ensure the API Key you provide has permissions to access them. Set your permissions exactly as the following list, do not provide any additional permissions:

* **org.alerts.notes** - create, read
* **org.alerts** - read
* **org.alerts.dismiss** - execute
* **livequery.manage** - create, read
* **org.search.events** - create, read

See the following Carbon Black documents for details on how to authenticate to each API:

* [Carbon Black Cloud API](https://developer.carbonblack.com/reference/carbon-black-cloud/authentication/#creating-an-api-key)
* [Observations Search API](https://developer.carbonblack.com/reference/carbon-black-cloud/platform/latest/observations-api/)
* [Processes Search API](https://developer.carbonblack.com/reference/carbon-black-cloud/platform/latest/platform-search-api-processes/)
* [Alerts API](https://developer.carbonblack.com/reference/carbon-black-cloud/platform/latest/alerts-api/)

### Source configuration

When you create a Carbon Black Cloud source, you add it to a Sumo Logic hosted collector. Before creating the source, identify the hosted collector you want to use or create a new hosted collector. For instructions, see [Configure a Hosted Collector](/docs/send-data/hosted-collectors/configure-hosted-collector).

To configure a Carbon Black Cloud source:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**.  <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. On the Collectors page, find your hosted collector and click **Add Source**.
1. Search for and select **Carbon Black Cloud**.
1. Enter a **Name** for the source. The description is optional.
1. (Optional) For **Source Category**, enter any string to tag the output collected from the source. Category [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata.md) is stored in a searchable field called `_sourceCategory`.
1. **Forward to SIEM**. Check the checkbox to forward your data to [Cloud SIEM](/docs/cse/). <br/><ForwardToSiem/>
1. (Optional) **Fields.** Click the **+Add Field** link to define the [fields](/docs/manage/fields) you want to associate. Each field needs a name (key) and value.
   * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
   * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.
1. **CB Cloud Domain**. Enter your Carbon Black Cloud domain, such as `dev-prod05.conferdeploy.net`. See [this knowledge base article](https://community.carbonblack.com/t5/Knowledge-Base/Carbon-Black-Cloud-What-URLs-are-used-to-access-the-api/ta-p/67346) to determine which domain to use.
1. **API Key**. Enter the Carbon Black Cloud API Key you want to use to authenticate requests. Ensure the key is granted the required permissions for all the APIs listed in the [Vendor configuration](#vendor-configuration) section.
1. **API ID**. Enter your Carbon Black Cloud API ID correlated to your API key.
1. **Org Key**. Enter your Carbon Black Cloud Org key, found in your Carbon Black product console under **Settings > API Access > API Keys.**
1. (Optional) The **Polling Interval** is set to 300 seconds by default, you can adjust it based on your needs.
1. When you are finished configuring the source, click **Submit**.

:::info
After configuring the Carbon Black Cloud source, consider installing the Sumo Logic app for [Carbon Black Cloud](/docs/integrations/security-threat-detection/carbon-black-cloud/) to visualize and analyze the collected data using prebuilt dashboards and monitor alerts.
:::

## Metadata fields

| Field | Value | Description |
| :--- | :--- | :--- |
| `_siemVendor` | `CarbonBlack` | Set when **Forward To SIEM** is checked. |
| `_siemProduct` | `Cloud` | Set when **Forward To SIEM** is checked. |
| `_siemFormat` | `JSON` | Set when **Forward To SIEM** is checked. |
| `_siemEventID` | `event_type` | For Alerts API, enter the value of field `id`. For Searches API, enter the value of any of these fields `event_id`, `alert_id`, `process`, `unknown`. Set when **Forward To SIEM** is checked. |

## JSON configuration

Sources can be configured using UTF-8 encoded JSON files with the [Collector Management API](/docs/api/collector-management). See [how to use JSON to configure Sources](/docs/send-data/use-json-configure-sources) for details. 

| Parameter | Type | Value | Required | Description |
|:--|:--|:--|:--|:--|
| schemaRef | JSON Object  | `{"type":"Carbon Black Cloud"}` | Yes | Define the specific schema type. |
| sourceType | String | `"Universal"` | Yes | Type of source. |
| config | JSON Object | [Configuration object](#configuration-object) | Yes | Source type specific values. |

### Configuration object

| Parameter | Type | Required | Default | Description | Example |
|:--|:--|:--|:--|:--|:--|
| name | String | Yes | `null` | Type a desired name of the source. The name must be unique per Collector. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_source`. | `"mySource"` |
| description | String | No | `null` | Type a description of the source. | `"Testing source"`
| category | String | No | `null` | Type a category of the source. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_sourceCategory`. See [best practices](/docs/send-data/best-practices) for details. | `"mySource/test"`
| fields | JSON Object | No | `null` | JSON map of key-value fields (metadata) to apply to the Collector or Source. Use the boolean field _siemForward to enable forwarding to SIEM.|`{"_siemForward": false, "fieldA": "valueA"}` |
| domain | String | Yes | `null` | Enter your Carbon Black Cloud domain, such as: `dev-prod05.conferdeploy.net`. See this [knowledge base article](https://community.carbonblack.com/t5/Knowledge-Base/Carbon-Black-Cloud-What-URLs-are-used-to-access-the-api/ta-p/67346) to determine which domain to use. |  |
| api_key | String | Yes | `null` | The Carbon Black Cloud API Key you want to use to authenticate requests. Ensure the key is granted the required permissions for all the APIs listed in the above [Vendor configuration](#vendor-configuration) section. |  |
| api_id | String | Yes | `null` | The Carbon Black Cloud API ID correlated to your API key. |  |
| org_key | String | Yes | `null` | Your Carbon Black Cloud Org key, found in your Carbon Black product console under Settings > API Access > API Keys. |  |
| pollingInterval | Integer | No | 300 | This sets how many seconds the Source checks for new data. The default is 60 seconds. |  |

### JSON example

```json reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/carbon-black-cloud/example.json
```

### Terraform example

```sh reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/carbon-black-cloud/example.tf
```

## Troubleshooting

### Authentication error

**Error**: `{"error_code":"UNAUTHENTICATED\","message":"Principal is not authenticated","id":"549b3c5965ab3ecfa935eb92ed4f1a5e"}`. This error usually indicates that the request is not able to authenticate with the server.

**Solution**: To resolve this error:
- Verify that the **API Key**, **API ID**, and **Org Key** values are correct and match the credentials in your Carbon Black Cloud console under **Settings > API Access > API Keys**.
- Confirm that the **CB Cloud Domain** is correct for your environment.
- Ensure the API key has all [required permissions](#vendor-configuration) assigned. The key needs access to Alerts, Observations Search, and Processes Search APIs.
- Check that the API key has not been revoked or expired in the Carbon Black Cloud console.
- If the issue persists, generate a new API key with the required permissions and update the source configuration with the new credentials.


## FAQ

:::info
Click [here](/docs/c2c/info) for more information about Cloud-to-Cloud sources.
:::
