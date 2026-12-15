---
id: source-info
title: Cloud-to-Cloud Info
slug: /c2c/info
keywords:
  - cloud-to-cloud
---

## States

When you create a C2C source, it goes through the following states:
1. **Pending**. Once the source is submitted, it is validated, stored, and placed in a **Pending** state.
1. **Started**. A collection task is created on the Sumo Logic hosted collector.
1. **Initialized**. The task configuration is complete in Sumo Logic.
1. **Authenticated**. The source is successfully authenticated with the vendor API(s).
1. **Collecting**. The source is actively collecting data from the vendor API(s).

If the source has any issues during any one of these states, it is placed in an **Error** state.

When you delete the source, it is placed in a **Stopping** state. When it has successfully stopped, it is deleted from your hosted collector.

On the [Collection page](/docs/manage/health-events#view-health-events-in-collection-page), the Health and Status for sources is displayed. Use [Health Events](/docs/manage/health-events) to investigate issues with collection.

Hover your mouse over the status icon to view a tooltip with a count of the detected errors and warnings. You can click the status icon to open a Health Events panel with details on each detected issue.

## Metadata fields

**Forward to SIEM**. Check the checkbox to forward your data to [Cloud SIEM](/docs/cse/).

:::note
The **Forward to SIEM** checkbox is only available if Cloud SIEM is installed and if the C2C already has Cloud SIEM content like parsers and rules.
:::

| Field | Value | Description |
| :--- | :--- | :--- |
| `_siemForward` | <code>(true \| false)</code> | Set to `true` when **Forward To SIEM** is checked. |

:::note
- For C2C sources where the checkbox is already provided, there's no need to manually add `_siemForward=true` (case-sensitive), since the checkbox alone handles forwarding to SIEM.
:::

## Error types

When Sumo Logic detects an issue it is tracked by Health Events. The following table shows the three possible error types, the reason the error would occur, if the source attempts to retry, and the name of the event log in the Health Event Index.

| Type | Reason | Retries | Retry Behavior | Health Event Name |
|:--|:--|:--|:--|:--|
| VendorConfig  | Normally due to an invalid configuration. You'll need to review your Source configuration and make an update. | No retries are attempted until the Source is updated. | Not applicable | VendorConfigError  |
| VendorGeneric | Normally due to an error communicating with the vendor generic APIs. | Yes | The Source will retry indefinitely. | VendorGenericError |
| SumoLogicGeneric | Normally due to an error communicating with the internal Sumo Logic APIs. | Yes | The Source will retry indefinitely. | SumoLogicGenericError |

## Restarting your source

import RestartC2C from '../../../reuse/restart-c2c-source.md';

<RestartC2C/>

## JSON configuration

Sources can be configured using UTF-8 encoded JSON files with the Collector Management API. See [How to use JSON to configure sources](/docs/send-data/use-json-configure-sources), or [Sumo Logic Terraform Resource](https://registry.terraform.io/providers/SumoLogic/sumologic/latest/docs/resources/cloud_to_cloud_source) if you are using Terraform,for more details.
