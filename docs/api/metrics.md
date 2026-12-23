---
id: metrics
title: Metrics APIs (Legacy)
sidebar_label: Metrics
description: Use HTTP endpoints to access your metric data.
toc_max_heading_level: 3
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import ApiEndpoints from '../reuse/api-endpoints.md';
import ApiErrors from '../reuse/api-errors.md';
import RateLimit from '../reuse/api-rate-limit.md';

<img src={useBaseUrl('img/icons/metrics.png')} alt="Metrics icon" width="50"/>

The legacy version of the Metrics Query API lets you execute Metrics queries from third-party scripts and applications so that you can reformat the results as desired.

:::note
While this legacy API is still supported, we recommend using the newer [Metrics Query Management API](/docs/api/metrics-query/) for Metrics queries.
:::

## Prerequisites

You will need:

* An Enterprise account. For more information, see [Sumo Logic Credits accounts](/docs/manage/manage-subscription/sumo-logic-credits-accounts) or [Cloud Flex (Legacy) Accounts](/docs/manage/manage-subscription/cloud-flex-legacy-accounts), depending on the Sumo Logic package you have.
* An access key/access ID for authentication. Username/password are not supported.


## Endpoints for API access

Sumo Logic has deployments that are assigned depending on the geographic location and the date an account is created. For API access, you must manually direct your API client to the correct Sumo Logic API URL.

See [Sumo Logic Endpoints](/docs/api/about-apis/authentication-and-endpoints#sumo-logic-endpoints-by-deployment-and-firewall-security) for the list of the URLs.

An `HTTP 301 Moved` error suggests that the wrong endpoint was specified.

<details>
<summary>Which API endpoint should I use?</summary>

<ApiEndpoints/>

</details>

## Rate limiting

<RateLimit/>

## Errors

<ApiErrors/>

## POST methods

### Executing a query

<details>
<summary><span className="api post">POST</span><code>/v1/metrics/results</code></summary>
<p/>

To execute a metrics query, send a JSON request to the endpoint.

#### Parameters

**Request headers**

| Header | Value |
|:--|:--|
| `Content-Type` | `application/json` |
| `Accept` | `application/json` |

**Request body parameters**

| Parameter | Type | Required | Description |
|:--|:--|:--|:--|
| `query` | [QueryWithRowId] | Yes | The actual query expressions. |
| `startTime` | long | Yes | Start of the query time range, in milliseconds since epoch. |
| `endTime` | long | Yes | End of the query time range, in milliseconds since epoch. |
| `requestedDataPoints` | int | No | Desired number of data points returned per series. |
| `maxDataPoints` | Int | No | Upper bound on number of data points returned per series |
| `maxTotalDataPoints` | Int | No | Upper bound on sum total number of data points returned across all series. |
| `desiredQuantizationInSec` | Int | No | Desired granularity of temporal quantization in seconds. Note that this may be overridden by the backend in order to satisfy constraints on the number of data points returned. |

**QueryWithRowId object**

| Parameter | Type | Required | Description |
|:--|:--|:--|:--|
| `query` | String | Yes | The actual metrics search expression. |
| `rowId` | String | Yes | Name or alias for this “row” of the query. |

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X POST \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json' \
  -T metrics_query.json \
  https://api.sumologic.com/api/v1/metrics/results
```

```json title="Sample request JSON (metrics_query.json)"
{
  "query": [
    {
      "query": "metric=CPU_Idle",
      "rowId": "A"
    }
  ],
  "startTime": 1767225600000,
  "endTime": 1767229200000
}
```

#### Responses

**Status codes**

| Code | Text | Description |
|:--|:--|:--|
| `200` | Success | The query has been successfully executed. |
| `400` | Bad Request | Generic request error by the client. |
| `415` | Unsupported Media Type | Content-Type was not set to `application/json`. |

**Query result**

The result will be a JSON document containing results (or an error) for each query row in the “query” argument.

| Parameter | Type | Description |
|:--|:--|:--|
| `response` | [MetricsErrorsOrResults] | Results (or error) for each row-query. |
| `queryInfo` | MetricsQueryInfo | Information about the original user query. |

**MetricsQueryInfo object**

| Parameter | Type | Description |
|:--|:--|:--|
| `startTime` | long | Start of the query time range, in milliseconds since epoch. |
| `endTime` | long | End of the query time range, in milliseconds since epoch. |
| `desiredQuantizationInSecs` | int | Original user-supplied desired granularity of temporal quantization (if supplied). |
| `actualQuantizationInSecs` | int | Actual granularity of temporal quantization used by the back-end for query. |

**MetricsDatapointsError object** (extends MetricsErrorsOrResults)

| Parameter | Type | Description |
|:--|:--|:--|
| `rowId` | String | Name or alias for this “row” of the query. |
| `messageType` | String | Error type. |
| `message` | String | Error message. |

**MetricsDataPointsResult object** (extends MetricsErrorsOrResults)

| Parameter | Type | Description |
|:--|:--|:--|
| `rowId` | String | Name or alias for this “row” of the query. |
| `results` | [MetricsRowResult] | Actual retrieved and computed values for series returned by this row’s query. |

**MetricsRowResult**

| Parameter | Type | Description |
|:--|:--|:--|
| `metric` | MetricDef | Full metric definition for this result. |
| `datapoints` | MetricsDataPoints | The actual results. |

**MetricDef**

| Parameter | Type | Description |
|:--|:--|:--|
| `dimensions` | [MetricDim] | Identifying dimensions for this metric. |
| `algoId` | long | Internal identifier for the outlier detection algorithm used in these results. |

**MetricDim**

| Parameter | Type | Description |
|:--|:--|:--|
| `key` | string | Key name for this dimension. |
| `value` | string | Associated value for this key. |

**MetricsDataPoints**

| Parameter | Type | Description |
|:--|:--|:--|
| `timestamp` | [long] | Timestamps (milliseconds since epoch) for each data point. |
| `value` | [float] | Actual numerical values for each data point. |
| `outlierParams` |  | Internal parameters for outlier detection. |
| `Max` | [float] | Maximum aggregate. |
| `Min` | [float] | Minimum aggregate. |
| `Avg` | [float] | Average aggregate. |
| `Count` | [int] | Count of raw observations |

</details>

---

## Example use

Example use of this API can be seen in [this Python script](https://gist.github.com/davidandrzej/60df21aaad0c868456ce422fb56d3e09), which queries the API and reformats the results into a [pandas time series DataFrame](http://pandas.pydata.org/pandas-docs/stable/timeseries.html).

To use this script, set the `(user, pw)` variables and run these commands from an IPython or Jupyter notebook:

```python
df = exampleQuery(user, pw, query)
df.fillna(method='backfill').plot()
plt.show()
```

You should get a resulting plot, and `df` should contain your data nicely formatted as a time series pandas DataFrame.
