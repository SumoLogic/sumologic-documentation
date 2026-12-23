---
id: search-job-legacy
title: Legacy Search Job API
sidebar_label: Legacy Search Job
description: Use the legacy Search Job API, which requires session cookies, to create search jobs, check their status, page through results, and delete them.
toc_max_heading_level: 3
---

import ApiEndpoints from '../reuse/api-endpoints.md';

The legacy Search Job API requires session cookies to keep a search job alive between requests, and is slower than the [Search Job Management API](/docs/api/search-job/#search-job-management-api).

You need to enable cookies for subsequent requests to the search job. A 404 status (Page Not Found) on a follow-up request may be due to a cookie not accompanying the request.

Before you begin, see the [prerequisites and required permissions](/docs/api/search-job/#prerequisites), [rate limits](/docs/api/search-job/#rate-limit-throttling), [process flow](/docs/api/search-job/#process-flow), and [error codes](/docs/api/search-job/#errors) for the Search Job APIs.

## Endpoints for API access

Sumo Logic has deployments that are assigned depending on the geographic location and the date an account is created. For API access, you need to manually direct your API client to the correct Sumo Logic API URL.

See [Sumo Logic Endpoints](/docs/api/about-apis/authentication-and-endpoints#sumo-logic-endpoints-by-deployment-and-firewall-security) for the list of the URLs.

<details>
<summary>Which API endpoint should I use?</summary>

<ApiEndpoints/>

</details>

An `HTTP 301 Moved error` suggests that the wrong endpoint was specified.

## GET methods

### Get the current search job status

<details>
<summary><span className="api get">GET</span><code>/v1/search/jobs/&#123;SEARCH_JOB_ID&#125;</code></summary>
<p/>

Use the search job ID to obtain the current status of a search job (step 4 in the [process flow](/docs/api/search-job/#process-flow)).

#### Parameters

| Parameter | Type | Required | Description |
|:--|:--|:--|:--|
| `searchJobId` | String | Yes | The ID of the search job. |

```bash title="Sample request"
curl -v --trace-ascii - -b cookies.txt -c cookies.txt \
  -H 'Accept: application/json' \
  --user <ACCESSID>:<ACCESSKEY> \
  https://api.sumologic.com/api/v1/search/jobs/37589506F194FC80
```

#### Responses

The result is a JSON document containing the search job state, the number of messages found so far, the number of records produced so far, any pending warnings and errors, and any histogram buckets so far.

This is the formatted result document:

```json title="Sample response"
{
   "warning":"",
   "state":"DONE GATHERING RESULTS",
   "messageCount":90,
   "histogramBuckets":[
      {
         "length":60000,
         "count":1,
         "startTimestamp":1359404820000
      },
      {
         "length":60000,
         "count":1,
         "startTimestamp":1359405480000
      },
      {
         "length":60000,
         "count":1,
         "startTimestamp":1359404340000
      }
   ],
   "pendingErrors":[
   ],
   "pendingWarnings":[
   ],
   "recordCount":1,
   "usageDetails":{
      "dataScannedInBytes":0
      }
}
```

Notice that the state of the sample search job is DONE GATHERING RESULTS. The following table includes possible states.

| State | Description |
| :-- | :-- |
| NOT STARTED	| Search job has not been started yet.|
| GATHERING RESULTS	| Search job is still gathering more results, however results might already be available.|
| GATHERING RESULTS FROM SUBQUERIES | Search job is gathering results from the subqueries, before executing the main query.|
| FORCE PAUSED	| Query that is paused by the system. It is true only for non-aggregate queries that are paused at the limit of 100k. This limit is dynamic and may vary from customer to customer.|
| DONE GATHERING RESULTS	| Search job is done gathering results; the entire specified time range has been covered.|
| DONE GATHERING HISTOGRAM | Search job is done gathering results needed to build a histogram; the entire specified time range needed to build the histogram has been covered. |
| CANCELLED	| The search job has been canceled. Note the spelling has two L letters.|

#### More about results

The **warnings** value contains the detailed information about the warning while obtaining the current status of a search job.

The **messageCount** and **recordCount** values indicate the number of messages and records found or produced so far. Messages are raw log messages and records are aggregated data.

For queries that do not contain an aggregation operator, only messages are returned. If the query contains an aggregation, for example, **count by _sourceCategory**, then the messages are returned along with records resulting from the aggregation (similar to what a SQL database would return).

The **pendingErrors** and **pendingWarnings** values contain any pending error or warning strings that have accumulated since the last time the status was requested.

The **usageDetails** value contains the amount of data scanned in bytes details.

Errors and warnings are not cumulative. If you need to retain the errors and warnings, store them locally.

The **histogramBuckets** value returns a list of histogram buckets. A histogram bucket is defined by its timestamp, which is the start timestamp (in milliseconds) of the bucket, and a length, also in milliseconds, that expresses the width of the bucket. The **timestamp** plus **length** is the end timestamp of the bucket, so the count is the number of messages in the bucket.

The histogram buckets correspond to the histogram display in the Sumo Logic interactive analytics API. The histogram buckets are not cumulative. Because the status API will return only the new buckets discovered since the last status call, the buckets need to be remembered by the client, if they are to be used. A search job in the Sumo Logic backend will always execute a query by finding and processing matching messages starting at the end of the specified time range, and moving to the beginning. During this process, histogram buckets are discovered and returned.

Fields are not returned in the specified order and are all lowercase.

#### Handle pending errors

Treat the search job status response as the source of truth for what is happening with your query. Check `pendingErrors` each time you request the status, and stop the workflow if it contains any errors. Do not continue to request results.

A search job can report a `state` of `DONE GATHERING RESULTS` and still have failed. For example, if the query references a lookup table that does not exist or that you do not have permission to access, the job finishes with zero results and puts the cause in `pendingErrors`:

```json
{
   "warning":"",
   "state":"DONE GATHERING RESULTS",
   "histogramBuckets":[],
   "messageCount":0,
   "recordCount":0,
   "pendingWarnings":[],
   "pendingErrors":[
      "Either the path path://\"/Library/Users/<username>/<lookup_table>\" does not exist or you don't have the right permissions. (520)"
   ],
   "usageDetails":{
      "dataScannedInBytes":0
   }
}
```

If you only check `state`, `messageCount`, and `recordCount`, this response looks like a search that matched nothing. Use the following practices to avoid missing the failure:

* Check `pendingErrors` on every status request, not only the last one. `pendingErrors` returns only the errors since your previous status request, so an error in one response does not repeat in the next.
* If `pendingErrors` is not empty, stop polling, record the errors, and [delete the search job](#delete-a-search-job).
* Do not request messages or records until the status shows no pending errors.

</details>

---

### Page through the messages found by a search job

<details>
<summary><span className="api get">GET</span><code>/v1/search/jobs/&#123;SEARCH_JOB_ID&#125;/messages?offset=&#123;OFFSET&#125;&limit=&#123;LIMIT&#125;</code></summary>
<p/>

The search job status shows the number of found messages. The messages can be requested using a paging API call (step 6 in the [process flow](/docs/api/search-job/#process-flow)). Messages are always ordered by the latest `_messageTime` value.

#### Parameters

| Parameter | Type | Required | Description |
|:--|:--|:--|:--|
| `searchJobId` | String | Yes | The ID of the search job. |
| `offset` | Int | Yes | Return message starting at this offset. |
| `limit` | Int | Yes | The number of messages starting at offset to return. The maximum value for limit is 10,000 messages or 100 MB in total message size, which means the query may return less than 10,000 messages if you exceed the size limit. |



```bash title="Sample request"
curl -b cookies.txt -c cookies.txt \
  -H 'Accept: application/json' \
  --user <ACCESSID>:<ACCESSKEY> \
  'https://api.sumologic.com/api/v1/search/jobs/37589506F194FC80/messages?offset=0&limit=10'
```

#### Responses

<details>
<summary>This is the formatted result document (click to expand)</summary>

```json title="Sample response"
{
   "warning": "",
   "fields":[
      {
         "name":"_messageid",
         "fieldType":"long",
         "keyField":false
      },
      {
         "name":"_sourceid",
         "fieldType":"long",
         "keyField":false
      },
      {
         "name":"_sourceName",
         "fieldType":"string",
         "keyField":false
      },
      {
         "name":"_sourceHost",
         "fieldType":"string",
         "keyField":false
      },
      {
         "name":"_sourceCategory",
         "fieldType":"string",
         "keyField":false
      },
      {
         "name":"_format",
         "fieldType":"string",
         "keyField":false
      },
      {
         "name":"_size",
         "fieldType":"long",
         "keyField":false
      },
      {
         "name":"_messagetime",
         "fieldType":"long",
         "keyField":false
      },
      {
         "name":"_receipttime",
         "fieldType":"long",
         "keyField":false
      },
      {
         "name":"_messagecount",
         "fieldType":"int",
         "keyField":false
      },
      {
         "name":"_raw",
         "fieldType":"string",
         "keyField":false
      },
      {
         "name":"_source",
         "fieldType":"string",
         "keyField":false
      },
      {
         "name":"_collectorId",
         "fieldType":"long",
         "keyField":false
      },
      {
         "name":"_collector",
         "fieldType":"string",
         "keyField":false
      },
      {
         "name":"_blockid",
         "fieldType":"long",
         "keyField":false
      }
   ],
   "messages":[
      {
         "map":{
            "_receipttime":"1359407350899",
            "_source":"service",
            "_collector":"local",
            "_format":"plain:atp:o:0:l:29:p:yyyy-MM-dd HH:mm:ss,SSS ZZZZ",
            "_blockid":"-9223372036854775669",
            "_messageid":"-9223372036854773763",
            "_messagetime":"1359407350333",
            "_collectorId":"1579",
            "_sourceName":"/Users/christian/Development/sumo/ops/assemblies/latest/service-20.1-SNAPSHOT/logs/service.log",
            "_sourceHost":"Chiapet.local",
            "_raw":"2013-01-28 13:09:10,333 -0800 INFO  [module=SERVICE] [logger=util.scala.zk.discovery.AWSServiceRegistry] [thread=pool-1-thread-1] FINISHED findRunningInstances(ListBuffer((Service: name: elasticache-1, defaultProps: Map()), (Service: name: userAndOrgCache, defaultProps: Map()), (Service: name: rds_cloudcollector, defaultProps: Map()))) returning Map((Service: name: elasticache-1, defaultProps: Map()) -> [], (Service: name: userAndOrgCache, defaultProps: Map()) -> [], (Service: name: rds_cloudcollector, defaultProps: Map()) -> []) after 1515 ms",
            "_size":"549",
            "_sourceCategory":"service",
            "_sourceid":"1640",
            "_messagecount":"2044"
         }
      },
      ...
      {
         "map":{
            "_receipttime":"1359407051885",
            "_source":"service",
            "_collector":"local",
            "_format":"plain:atp:o:0:l:29:p:yyyy-MM-dd HH:mm:ss,SSS ZZZZ",
            "_blockid":"-9223372036854775674",
            "_messageid":"-9223372036854773772",
            "_messagetime":"1359407049529",
            "_collectorId":"1579",
            "_sourceName":"/Users/christian/Development/sumo/ops/assemblies/latest/service-20.1-SNAPSHOT/logs/service.log",
            "_sourceHost":"Chiapet.local",
            "_raw":"2013-01-28 13:04:09,529 -0800 INFO  [module=SERVICE] [logger=com.netflix.config.sources.DynamoDbConfigurationSource] [thread=pollingConfigurationSource] Successfully polled Dynamo for a new configuration based on table:raychaser-chiapetProperties",
            "_size":"246",
            "_sourceCategory":"service",
            "_sourceid":"1640",
            "_messagecount":"2035"
         }
      }
   ]
}
```

</details>

#### More about results

The result contains two lists, **fields** and **messages**.

* **warnings** contains the detailed information about the warning while paging through the messages found by a search job.
* **fields** contains a list of all the fields defined for each of the messages returned. For each field, the field name and field type are returned.
* **messages** contains a list of maps, one map per message. Each **map** maps from the fields described in the fields list to the actual value for the message.

For example, the field `_raw` contains the raw collected log message.

`_messageTime` is the number of milliseconds since the epoch of the timestamp extracted from the message itself.

`_receipttime` is the number of milliseconds since the epoch of the timestamp of arrival of the message in the Sumo Logic system.

The metadata fields `_sourceHost`, `_sourceName`, and `_sourceCategory`, which are also featured in Sumo Logic, are available here.

</details>

---

### Page through the records found by a search job

<details>
<summary><span className="api get">GET</span><code>/v1/search/jobs/&#123;SEARCH_JOB_ID&#125;/records?offset=&#123;OFFSET&#125;&limit=&#123;LIMIT&#125;</code></summary>
<p/>

The search job status shows the number of records produced when the query performs an aggregation. Those records can be requested using a paging API call (step 6 in the [process flow](/docs/api/search-job/#process-flow)), just as the messages can be requested.

#### Parameters

| Parameter | Type | Required | Description |
|:--|:--|:--|:--|
| `searchJobId` | String | Yes | The ID of the search job. |
| `offset` | Int | Yes | Return records starting at this offset. |
| `limit` | Int | Yes | The number of records starting at offset to return. The maximum value for limit is 10,000 records. |

```bash title="Sample request"
curl -b cookies.txt -c cookies.txt \
  -H 'Accept: application/json' \
  --user <ACCESSID>:<ACCESSKEY> \
  'https://api.sumologic.com/api/v1/search/jobs/37589506F194FC80/records?offset=0&limit=1'
```

#### Responses

This is the formatted result document:

```json title="Sample response"
{
   "warning": "",
   "fields":[
      {
         "name":"_sourceCategory",
         "fieldType":"string",
         "keyField":true
      },
      {
         "name":"_count",
         "fieldType":"int",
         "keyField":false
      }
   ],
   "records":[
      {
         "map":{
            "_count":"90",
            "_sourceCategory":"service"
         }
      }
   ]
}
```

The returned document is similar to the one returned for the message paging API. The schema of the records returned is described by the list of fields as part of the fields element. The records themselves are a list of maps.

The **warnings** contains the detailed information about the warning while paging through the records found by a Search Job.

</details>

---

## POST methods

### Create a search job

<details>
<summary><span className="api post">POST</span><code>/v1/search/jobs</code></summary>
<p/>

To create a search job (step 1 in the [process flow](/docs/api/search-job/#process-flow)), send a JSON request to the search job endpoint. JSON files need to be UTF-8 encoded following [RFC 8259](https://tools.ietf.org/html/rfc8259).

#### Parameters

**Request headers**

| Header | Value |
|:--|:--|
| `Content-Type` | `application/json` |
| `Accept` | `application/json` |


**Request body parameters**

| Parameter | Type | Required | Description |
|:--|:--|:--|:--|
| `query` | String | Yes | The actual search expression. Make sure your query is valid JSON format following [RFC 8259](https://tools.ietf.org/html/rfc8259), you may need to escape certain characters. |
| `from` | String | Yes | The [ISO 8601](https://www.w3.org/TR/NOTE-datetime) date and time of the time range to start the search.<br/>For example, to specify July 16, 2017, use the form `YYYY-MM-DDTHH:mm:ss`, or `2017-07-16T00:00:00`.<br/>Can also be milliseconds since epoch. |
| `to` | String | Yes | The [ISO 8601](https://www.w3.org/TR/NOTE-datetime) date and time of the time range to end the search.<br/>For example, to specify July 26, 2017, use the form `YYYY-MM-DDTHH:mm:ss`, or `2017-07-26T00:00:00`.<br/>Can also be milliseconds since epoch. |
| `timeZone` | String | Yes | The time zone if from/to is not in milliseconds. See this [Wikipedia article](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) for a list of time zone codes. <br/><br/>**Note** Alternatively, you can use the parameter timezone instead of timeZone. |
| `byReceiptTime` | Boolean | No | Define as `true` to run the search using [receipt time](/docs/search/get-started-with-search/build-search/use-receipt-time). By default, searches do not run by receipt time. |
| `bySearchableTime` | Boolean | No | Define as `true` to run the search using [searchable time](/docs/search/get-started-with-search/build-search/use-searchable-time). By default, searches do not run by searchable time. |
| `autoParsingMode` | String | No | This enables [dynamic parsing](/docs/search/get-started-with-search/build-search/dynamic-parsing). Values are: <br/><br/>`AutoParse` - Sumo Logic will perform field extraction on JSON log messages when you run a search.<br/><br/>`Manual` - (Default value) Sumo Logic will not autoparse JSON logs at search time. <br/><br/>**Note** Previously, the supported values for this parameter were `performance`, `intelligent`, and `verbose`. These values still function, but are deprecated. Sumo Logic recommends the use of the new supported values: `AutoParse` and `Manual`. |
| `requiresRawMessages` | Boolean | No | By default, the parameter value is set to `false` to improve the performance of aggregate queries as raw messages will not be generated. |



The following sample session uses cURL. The Search Job API requires cookies to be honored by the client. Use `curl -b cookies.txt -c cookies.txt` options to receive, store, and send back the cookies set by the API.

```bash title="Sample request"
curl -b cookies.txt -c cookies.txt \
  -H 'Content-type: application/json' \
  -H 'Accept: application/json' \
  -X POST -T createSearchJob.json \
  --user <ACCESSID>:<ACCESSKEY> \
  https://api.sumologic.com/api/v1/search/jobs
```

The **createSearchJob.json** file looks like this:

```json title="Sample request JSON (createSearchJob.json)"
{
  "query": "| count _sourceCategory",
  "from": "2019-05-03T12:00:00",
  "to": "2019-05-03T12:05:00",
  "timeZone": "IST",
  "byReceiptTime": true
}
```

#### Responses

**Status codes**

| Code | Text | Description |
|:--|:--|:--|
| `202` | Accepted | The search job has been successfully created. |
| `400` | Bad Request | Generic request error by the client. |
| `415` | Unsupported Media Type | Content-Type was not set to `application/json`. |



**Response headers**

| Header | Value |
|:--|:--|
| `Location` | `https://api.sumologic.com/api/v1/search/jobs/<SEARCH_JOB_ID>` |



**Result**

A JSON document containing the ID of the newly created search job. The ID is a string to use for all API interactions relating to the search job.

Example error response:

```json
{
  "warning": "A 404 status (Page Not Found) on a follow-up request may be due to a cookie not accompanying the request",
  "id": "IUUQI-DGH5I-TJ045",
  "link": {
    "rel": "self",
    "href": "https://api.sumologic.com/api/v1/search/jobs/IUUQI-DGH5I-TJ045"
  }
}
```

The response from Sumo Logic returns the Search Job ID as the “Location” header in the format: `https://api.sumologic.com/api/v1/search/jobs/[SEARCH_JOB_ID]`.

</details>

---

## DELETE methods

### Delete a search job

<details>
<summary><span className="api delete">DELETE</span><code>/v1/search/jobs/&#123;SEARCH_JOB_ID&#125;</code></summary>
<p/>

Although search jobs ultimately time out in the Sumo Logic backend, it's a good practice to explicitly cancel a search job when it is not needed anymore.

#### Parameters

| Parameter | Type | Required | Description |
|:--|:--|:--|:--|
| `searchJobId` | String | Yes | The ID of the search job. |

```bash title="Sample request"
curl -b cookies.txt -c cookies.txt -X DELETE \
  -H 'Accept: application/json' \
  --user <ACCESSID>:<ACCESSKEY> \
  https://api.sumologic.com/api/v1/search/jobs/37589506F194FC80
```

</details>

---

## Run a search job with a Bash script

You can use the following script to exercise the API.

:::note
Send the access ID and access key even if you also send cookies.
:::

```bash
#!/bin/bash

# Variables.
PROTOCOL=$1    # HTTPS is the only acceptable PROTOCOL
HOST=$2        # Use your Sumo endpoint as the HOST
ACCESSID=$3    # Authenticate with an access id and key
ACCESSKEY=$4
OPTIONS="--silent -b cookies.txt -c cookies.txt"
# For debugging, use one of these instead.
# OPTIONS="-v -b cookies.txt -c cookies.txt"
# OPTIONS="-v --trace-ascii - -b cookies.txt -c cookies.txt"

# Create a search job from a JSON file.
#
RESULT=$(curl $OPTIONS  \
          -H "Content-type: application/json"   \
          -H "Accept: application/json"   \
          -d @createSearchJob.json   \
          --user $ACCESSID:$ACCESSKEY    \
          "$PROTOCOL://$HOST/api/v1/search/jobs")
JOB_ID=$(echo $RESULT | perl -pe 's|.*"id":"(.*?)"[,}].*|\1|')
echo Search job created, id: $JOB_ID

# Wait until the search job is done.

STATE=""
until [ "$STATE" = "DONE GATHERING RESULTS" ]; do
  sleep 5
  RESULT=$(curl $OPTIONS  \
            -H "Accept: application/json"  \
            --user $ACCESSID:$ACCESSKEY \
            "$PROTOCOL://$HOST/api/v1/search/jobs/$JOB_ID")
  STATE=$(echo $RESULT | sed 's/.*"state":"\(.*\)"[,}].*/\1/')
  MESSAGES=$(echo $RESULT | perl -pe 's|.*"messageCount":(.*?)[,}].*|\1|')
  RECORDS=$(echo $RESULT | perl -pe 's|.*"recordCount":(.*?)[,}].*|\1|')
  echo Search job state: $STATE, message count: $MESSAGES, record count: $RECORDS
done

# Get the first ten messages.

RESULT=$(curl $OPTIONS  \
          -H "Accept: application/json"   \
          --user $ACCESSID:$ACCESSKEY  \
          "$PROTOCOL://$HOST/api/v1/search/jobs/$JOB_ID/messages?offset=0&limit=10")
echo Messages:
echo $RESULT

# Get the first 2 records.

RESULT=$(curl $OPTIONS  \
          -H "Accept: application/json"  \
          --user $ACCESSID:$ACCESSKEY   \
          "$PROTOCOL://$HOST/api/v1/search/jobs/$JOB_ID/records?offset=0&limit=1")
echo Records:
echo $RESULT

# Delete the search job.

RESULT=$(curl $OPTIONS    \
          -X DELETE  \
          -H "Accept: application/json"  \
          --user $ACCESSID:$ACCESSKEY  \
          "$PROTOCOL://$HOST/api/v1/search/jobs/$JOB_ID")
JOB_ID=$(echo $RESULT | sed 's/^.*"id":"\(.*\)".*$/\1/')
echo Search job deleted, id: $JOB_ID
```
