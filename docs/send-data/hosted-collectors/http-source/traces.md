---
id: traces
title: HTTP Traces Source
description: An HTTP Traces Source is an endpoint for receiving traces.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/send-data/http-traces.png')} alt="HTTP Traces icon" width="60"/>

An HTTP Traces source is an endpoint for receiving trace data. The URL securely encodes the collector and source information. You can add as many HTTP Traces sources as you'd like to a single Sumo Logic hosted collector.

When you set up an HTTP Traces source, a unique URL is assigned to that source. The generated URL is a long string of letters and numbers. You can generate a new URL at any time.

:::info
See also: [RUM Traces Source](/docs/apm/real-user-monitoring/configure-data-collection).
:::

## Limitations

* [Zipkin JSON v2](https://zipkin.io/zipkin-api/) and [OTLP/HTTP](https://github.com/open-telemetry/opentelemetry-specification/blob/master/specification/protocol/otlp.md#otlphttp) are the only supported formats.
* Traces up to 1,000 spans are supported, this includes metadata. Traces above 1,000 spans per trace may be throttled and/or the critical path by service may be inaccurate.

## Create an HTTP Traces source

To configure an HTTP Traces source:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. On the Collection page, find your hosted collector and click **Add Source**.
1. Select **HTTP Traces**.<br/><img src={useBaseUrl('img/send-data/http-traces-icon.png')} alt="Select HTTP Traces" style={{border: '1px solid gray'}} width="100" />
1. Enter a Name for the source. A description is optional.<br/><img src={useBaseUrl('img/send-data/traces-source-no-fields.png')} alt="Enter a Name for the Source" style={{border: '1px solid gray'}} width="600" />
1. (Optional) For **Source Host** and **Source Category**, enter any string to tag the output collected from the source. These are [built-in metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) fields that allow you to organize your data.
1. When you are finished configuring the source, click **Save**.

## View the endpoint URL
If you need to access the source's URL again, click **Show URL**.

<img src={useBaseUrl('img/send-data/show-url-traces.png')} alt="Show URL link" style={{border: '1px solid gray'}} width="700" />
