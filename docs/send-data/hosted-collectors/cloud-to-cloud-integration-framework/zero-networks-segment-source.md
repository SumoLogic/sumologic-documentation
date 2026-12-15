---
id: zero-networks-segment-source
title: Zero Networks Segment Source
sidebar_label: Zero Networks Segment
keywords:
  - cloud-to-cloud
  - zero-networks-segment
description: Learn how to collect audit logs and network activity data from Zero Networks Segment.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/send-data/zero-networks-icon.png')} alt="Zero Networks icon" width="40" />

Zero Networks is a cybersecurity company that provides cloud-based security solutions for your networks and endpoints. Segment is a solution that aims to provide comprehensive network security by implementing zero-trust principles. With Segment, Zero Networks provides a cloud-based platform that allows you to create micro-segments across the network. These micro-segments are small, isolated portions of the network that are tightly controlled and can only be accessed by authorized users and devices.

## Data collected

| Polling Interval | Data |
| :--- | :--- |
| 5 min |  Audit Logs |
| 5 min |  Network Activities|

## Setup

### Vendor configuration

The Zero Networks Segment source requires you to provide the API key and Network Activity Filters (optional) to access the data.

- Sign in to the Zero Networks platform and create an API Key.
- (Optional) Follow the below steps to create Network Activity Filters:
  1. Go to **Activities** page.
  1. Under **Network** tab, apply the required filters.
  1. Copy the filters from the URL.<br/><img src={useBaseUrl('img/send-data/filters.png')} alt="Zero networks filters" width="700" />

### Source configuration

When you create an Zero Networks Segment source, you add it to a Sumo Logic hosted collector. Before creating the source, identify the hosted collector you want to use or create a new hosted collector. For instructions, see [Configure a Hosted Collector](/docs/send-data/hosted-collectors/configure-hosted-collector).

To configure a Zero Networks Segment source:
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**.
1. On the Collection page, find your hosted collector and click **Add Source**.
1. Search for and select **Zero Networks Segment**.
1. Enter a **Name** for the source. The description is optional.
1. (Optional) For **Source Category**, enter any string to tag the output collected from the source. Category metadata is stored in a searchable field called `_sourceCategory`.
1. (Optional) **Fields**. Click the **+Add** button to define the fields you want to associate. Each field needs a name (key) and value.
   * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
   * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic that does not exist in the Fields schema it is ignored, known as dropped.
1. Enter the **API Key** for authorization collected from the Zero Networks platform.
1. Select **Collect Network Activity Data**, to collect network activity data.
1. (Optional) For **Network Activity Filters**, enter the filters you want to apply for network activity data collected from the Zero Networks platform.
:::note
You can only use 256 characters for the network activity filters field.
:::

:::info
After configuring the Zero Networks Segment source, consider installing the Sumo Logic app for [Zero Networks Segment](/docs/integrations/saas-cloud/zero-networks-segment/) to visualize and analyze the collected data using prebuilt dashboards and monitor alerts.
:::

## Metadata field

| Field | Value | Description |
| :--- | :--- | :--- |
| `_siemParser` | `/Parsers/System/Zero Networks/Zero Networks Segment` | Set when **Forward To SIEM** is checked. |

## JSON schema

Sources can be configured using UTF-8 encoded JSON files with the Collector Management API. See [how to use JSON to configure Sources](/docs/send-data/use-json-configure-sources) for details. 

| Parameter | Type | Value | Required | Description |
|:--|:--|:--|:--|:--|
| schemaRef | JSON Object  | `{"type":"ZeroNetworksSegment"}` | Yes | Define the specific schema type. |
| sourceType | String | `"Universal"` | Yes | Type of source. |
| config | JSON Object | [Configuration object](#configuration-object) | Yes | Source type specific values. |

### Configuration object

| Parameter | Type | Required | Default | Description | Example |
|:---|:---|:---|:---|:---|:---|
| name | String | Yes | `null` | Type a desired name of the source. The name must be unique per Collector. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_source`. | `"mySource"` |
| description | String | No | `null` | Type a description of the source. | `"Testing source"`
| category | String | No | `null` | Type a category of the source. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_sourceCategory`. See [best practices](/docs/send-data/best-practices) for details. | `"mySource/test"`
| fields | JSON Object | No | `null` | JSON map of key-value fields (metadata) to apply to the Collector or Source. Use the boolean field `_siemForward` to enable forwarding to SIEM.|`{"_siemForward": false, "fieldA": "valueA"}` |
| `apiKey` | String | Yes | `null` | API Key to used for Authorization.  |  |
| `collectNetworkActivities` | Boolean | No | |Check if you want to collect network activity data. |  |
| `networkActivityFilters` | String | No | `null` | Optional filters that can be applied for network activity data. |  |

### JSON example

```json reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/zero-networks-segment/example.json
```

### Terraform example

```sh reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/zero-networks-segment/example.tf
```

## FAQ

:::info
Click [here](/docs/c2c/info) for more information about Cloud-to-Cloud sources.
:::

## Limitations

- This C2C can process 400 records with the same timestamp, and the remaining will be skipped.
