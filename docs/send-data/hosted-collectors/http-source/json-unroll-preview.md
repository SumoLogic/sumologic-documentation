---
id: json-unroll-preview
title: JSON Unroll for HTTP Log Sources
sidebar_label: JSON Unroll
description: Learn how to configure an HTTP Logs source to split a JSON array in each request into individual log messages while preserving top-level metadata.
keywords:
  - JSON Unroll
  - unroll JSON array
  - split JSON array into log messages
  - HTTP Logs source
  - JSON path
  - hosted collector
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<head>
  <meta name="robots" content="noindex" />
</head>

<p><a href={useBaseUrl('docs/preview')}><span className="preview-private">Private Preview</span></a></p>

:::info
This feature is in Private Preview. For more information, contact your Sumo Logic account representative.
:::

JSON Unroll lets an [HTTP Logs source](/docs/send-data/hosted-collectors/http-source/logs-metrics) split a JSON array in an incoming payload into individual log messages. Each resulting message keeps the top-level metadata fields from the original payload.

## Limitations

* JSON Unroll is available only for HTTP log sources.
* HTTP POST payloads larger than 1MB are not guaranteed to unroll correctly.
* The request payload needs to be a single JSON object. The object can span multiple lines, for example pretty-printed JSON. Newline-delimited JSON (NDJSON) and multiple separate JSON objects in one payload are not supported.

## Configure JSON Unroll

To configure JSON Unroll on an HTTP Logs source:

1. Create or edit an [HTTP Logs source](/docs/send-data/hosted-collectors/http-source/logs-metrics#configure-an-httplogs-and-metrics-source).
1. Expand **Advanced Options for Logs (Optional)**.<br/><img src={useBaseUrl('img/send-data/json-unroll-advanced-options-for-logs.png')} alt="Advanced Options for Logs section showing the JSON Unroll check box under Message Processing" style={{border: '1px solid gray'}} width="400"/>
1. Under **Message Processing**, select **JSON Unroll**.
1. Choose how to unroll the payload:
   * **Default**. Uses the JSON path `$` to unroll an array at the root of the JSON payload.<br/><img src={useBaseUrl('img/send-data/default-JSON-unroll.png')} alt="Default JSON Unroll configuration" style={{border: '1px solid gray'}} width="600"/>
   * **Custom Unrolling**. Specify the JSON path of the array you want to unroll.
     * **JSON Path**. Enter the [JSON path](https://github.com/json-path/jsonpath) of the array, such as `$.Records`. If you leave this field blank, `$` is used, which refers to the root of the JSON payload.
     * (Optional) **New Field Name**. Enter a field name to wrap each unrolled item, such as `record`. If you leave this field blank, the field name is derived from the JSON path. For example, `$.Records` uses `Records` as the field name. If the JSON path is `$`, no wrapper field is added.<br/><img src={useBaseUrl('img/send-data/custom-json-unroll.png')} alt="Custom JSON Unroll configuration" style={{border: '1px solid gray'}} width="600"/>
1. (Optional) Use the **JSON Unroll Tester** to preview how your configuration processes JSON data before you save the source. Paste a sample JSON payload to see the resulting unrolled messages based on the configured JSON path and field name.
1. Click **Save**.
