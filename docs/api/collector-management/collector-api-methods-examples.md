---
id: collector-api-methods-examples
title: Collector API Methods and Examples
toc_max_heading_level: 3
---

import useBaseUrl from '@docusaurus/useBaseUrl';

The Collector Management API gives you the ability to manage Collectors and Sources from HTTP endpoints. This topic describes the Collector API parameters, methods, and error codes.

:::warning
Collector Management APIs are not yet built with OpenAPI specifications and therefore not included in our [Swagger docs](https://api.sumologic.com/docs/). Instead, see the documentation below.
:::

## Prerequisites

:::info Required permissions
You need the [Manage or View Collectors role capability](/docs/manage/users-roles/roles/role-capabilities/#data-management) to manage or view Collection configurations.
:::

See the following topics for additional information:

* [API Authentication](/docs/api/about-apis/authentication-and-endpoints#authentication) for information on API authentication options.
* [Sumo Logic Endpoints](/docs/api/about-apis/authentication-and-endpoints#sumo-logic-endpoints-by-deployment-and-firewall-security) for a list of API endpoints to use to connect your API client to the Sumo Logic API.
* [Use JSON to Configure Sources](/docs/send-data/use-json-configure-sources) for a description of Source parameters.
* [View or Download Collector or Source JSON Configuration](/docs/send-data/use-json-configure-sources/local-configuration-file-management/view-download-source-json-configuration) for instructions on viewing or downloading the current JSON configuration file for a collector or source from the web application.
* [Troubleshooting APIs](/docs/api/about-apis/troubleshooting) for information on troubleshooting Sumo Logic API errors.

There is a community-supported script available on GitHub that allows you to conduct bulk actions to Collectors. See [Collector Management Script](https://github.com/SumoLogic/collector-management-client).

import ApiEndpoints from '../../reuse/api-endpoints.md';

<ApiEndpoints/>

## Rate limiting

import RateLimit from '../../reuse/api-rate-limit.md';

<RateLimit/>

## Response fields

The following table lists the API response fields for installed and hosted Collectors.

| Parameter | Type | Required? | Default | Description | Access |
|:--|:--|:--|:--|:--|:--|
| `alive` | Boolean | Yes |  | When a Collector is running, it sends Sumo Logic a heartbeat message every 15 seconds. If no heartbeat message is received after 30 minutes, this becomes `false`. | Transient |
| `category` | String | No | Null | The Category of the Collector, used as metadata when searching data. | Modifiable |
| `collectorType` | String |  |  | The Collector type: `Installable` or `Hosted` | Not modifiable |
| `collectorVersion` | String | Yes |  | Version of the Collector software installed. | Transient |
| `cutoffRelativeTime` | String | No |  | Can be specified instead of `cutoffTimestamp` to provide a relative offset with respect to the current time. Example: use `"-1h"`, `"-1d"`, or `"-1w"` to collect data that's less than one hour, one day, or one week old, respectively. (Note that if you set this property to a relative time that overlaps with data that was previously ingested on a source, it may result in duplicated data being ingested into Sumo Logic.) | Not modifiable |
| `cutoffTimestamp` | Long | No | 0 (collects all data) | Only collect data from files with a modified date more recent than this timestamp, specified as milliseconds since epoch. (Note that if you set this property to a timestamp that overlaps with data that was previously ingested on a source, it may result in duplicated data being ingested into Sumo Logic.) | Modifiable |
| `description` | String | No | Null | Description of the Collector. | Modifiable |
| `ephemeral` | Boolean | Yes |  | When true, the collector will be deleted after 12 hours of inactivity. For more information, see [Setting a Collector as Ephemeral](/docs/send-data/installed-collectors/collector-installation-reference/set-collector-as-ephemeral). | Modifiable |
| `fields` | JSON Object | No |  | JSON map of key-value [fields](/docs/manage/fields) (metadata) to apply to the Collector. To assign an [Ingest Budget](/docs/manage/ingestion-volume/ingest-budgets) to the Collector, use the field `_budget` with the Field Value of the Ingest Budget to assign. For example, if you have a budget with a Field Value of `Dev_20GB`, you would add:<br/>`fields=_budget=Dev_20GB` | Modifiable |
| `hostName` | String | No | Null | Host name of the Collector. The hostname can be a maximum of 128 characters. | Modifiable |
| `id` | Long | Yes |  | Identifier | Not modifiable |
| `lastSeenAlive` | Long | No |  | The last time the Sumo Logic service received an active heartbeat from the Collector, specified as milliseconds since epoch. | Transient |
| `name` | String | Yes |  | Name of the Collector. It needs to be unique on your account. | Modifiable |
| `sourceSyncMode` | String | No | UI | For installed Collectors, whether the Collector is using local source configuration management (using a `JSON` file), or cloud management (using the `UI`) | Modifiable<br/>To assign to `JSON`, [learn more](/docs/send-data/use-json-configure-sources/local-configuration-file-management/existing-collectors-and-sources). |
| `timeZone` | String | No | Null | Time zone of the Collector. For a list of possible values, see the "TZ" column in [this Wikipedia article](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). | Modifiable |
| `targetCpu` | Long | No | Null | When CPU utilization exceeds this threshold, the Collector will slow down its rate of ingestion to lower its CPU utilization. Currently only Local and Remote File Sources are supported. The value needs to be expressed as a whole number percentage. The Collector will adjust resources to attempt to limit the CPU usage to at most 20%. For more information, see [Set the Collector CPU Usage Target](/docs/send-data/collection/set-collector-cpu-usage-target). | Modifiable |

The following table lists additional response fields for Installed Collectors only.

| Parameter | Type | Required? | Description | Access |
|:--|:--|:--|:--|:--|
| `osName` | String | Yes | Name of the OS on which the Collector is installed. | Not modifiable |
| `osVersion` | String | Yes | Version of the OS that Collector is installed on. | Not modifiable |
| `osArch` | | Yes | Architecture of the OS on which Collector is installed. | Not modifiable |
| `osTime` | Long |Yes | Time that the Collector has been running, in milliseconds. | Not modifiable |

## GET methods

### Get a list of collectors

<details>
<summary><span className="api get">GET</span><code>/collectors</code></summary>
<p/>

Get a list of Collectors with an optional limit and offset.

#### Parameters

| Parameter | Type | Required? | Default | Description |
|:--|:--|:--|:--|:--|
| `filter` | String | No | All Collectors | Filter the returned Collectors using one of the available filter types: `installed`, `hosted`, `dead`, or `alive`. |
| `limit` | Integer | No | 1000 | Max number of Collectors to return. |
| `offset` | Integer | No | 0 | Offset into the list of Collectors. |

In this example, setting `limit=10` limits the responses to 10.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X GET \
  'https://api.sumologic.com/api/v1/collectors?limit=10'
```

#### Responses

```json title="Sample response"
{  
   "collectors":[  
      {  
         "id":2,
         "name":"OtherCollector",
         "collectorType":"Installable",
         "alive":true,
         "links":[  
            {  
               "rel":"sources",
               "href":"/v1/collectors/2/sources"
            }
         ],
         "collectorVersion":"19.33-28",
         "ephemeral":false,
         "description":"Local Windows Collection",
         "osName":"Windows 7",
         "osArch":"amd64",
         "osVersion":"6.1",
         "category":"local"
      },
      ...
   ]
}
```

</details>

---

### Get a list of offline collectors

<details>
<summary><span className="api get">GET</span><code>/collectors/offline</code></summary>
<p/>

Get a list of Installed Collectors last seen alive before a specified number of days, with an optional limit and offset.

#### Parameters

| Parameter | Type | Required? | Default | Description |
|:--|:--|:--|:--|:--|
| `aliveBeforeDays` | Integer | No | 100 | Minimum number of days the Collectors have been offline. Must be at least 1 day. |
| `limit` | Integer | No | 1000 | Max number of Collectors to return. |
| `offset` | Integer | No | 0 | Offset into the list of Collectors. |

In this example, setting `aliveBeforeDays=10` returns a list of Installed Collectors that have been offline for at least 10 days.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X GET \
  'https://api.sumologic.com/api/v1/collectors/offline?aliveBeforeDays=10'
```

#### Responses

```json title="Sample response"
{
  "collectors":[{
    "id":101622144,
    "name":"My Installed Collector",
    "timeZone":"Etc/UTC",
    "fields":{
      "_budget":"test_budget"
    },
    "links":[{
      "rel":"sources",
      "href":"/v1/collectors/101622144/sources"
    }],
    "ephemeral":false,
    "targetCpu":-1,
    "sourceSyncMode":"UI",
    "collectorType":"Installable",
    "collectorVersion":"19.162-12",
    "osVersion":"10.12.6",
    "osName":"Mac OS X",
    "osArch":"x86_64",
    "lastSeenAlive":1521143016128,
    "alive":false
  }]
}
```

</details>

---

### Get collector by ID

<details>
<summary><span className="api get">GET</span><code>/collectors/&#123;id&#125;</code></summary>
<p/>

Get the Collector with the specified Identifier.

#### Parameters

| Parameter | Type | Required? | Default | Description |
|:--|:--|:--|:--|:--|
| `id` | Integer | Yes | NA | Unique identifier of the Collector. |

This example gets the Collector with an ID of 25.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X GET \
  https://api.sumologic.com/api/v1/collectors/25
```

#### Responses

```json title="Sample response"
{
  "collector":{
    "id":25,
    "name":"dev-host-1",
    "timeZone":"UTC",
    "ephemeral":false,
    "sourceSyncMode":"Json",
    "collectorType":"Installable",
    "collectorVersion":"19.162-12",
    "osVersion":"3.13.0-92-generic",
    "osName":"Linux",
    "osArch":"amd64",
    "lastSeenAlive":1471553524302,
    "alive":true
  }
}
```

</details>

---

### Get collector by name

<details>
<summary><span className="api get">GET</span><code>/collectors/name/&#123;name&#125;</code></summary>
<p/>

Get the Collector with the specified name.

#### Parameters

| Parameter | Type | Required? | Default | Description |
|:--|:--|:--|:--|:--|
| `name` | String | Yes | NA | Name of the Collector. |

#### Rules

* Names with special characters are not supported, such as `;` `/` `%` `\` even if they are URL encoded.
* Spaces in names are supported when they are URL encoded. A space character URL encoded is `%20`. For example, a Collector named `Staging Area` would be encoded as `https://api.sumologic.com/api/v1/collectors/name/Staging%20Area`.
* Names with a period `.` need to have a trailing forward slash `/` at the end of the request URL. For example, a Collector named `Staging.Area` should be provided as `https://api.sumologic.com/api/v1/collectors/name/Staging.Area/`.

This example gets the Collector with the name test.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X GET \
  https://api.sumologic.com/api/v1/collectors/name/test
```

#### Responses

```json title="Sample response"
{
  "collector":{
    "id":31,
    "name":"test",
    "timeZone":"UTC",
    "ephemeral":false,
    "sourceSyncMode":"Json",
    "collectorType":"Installable",
    "collectorVersion":"19.162-12",
    "osVersion":"3.13.0-92-generic",
    "osName":"Linux",
    "osArch":"amd64",
    "lastSeenAlive":1471553524302,
    "alive":true
  }
}
```

</details>

---

### Get collectors overview

<details>
<summary><span className="api get">GET</span><code>/collectors/overview</code></summary>
<p/>

Get a list of Installed and Hosted collectors associated with your child orgs.

This example gets the list of Installed and Hosted collector count, offline or inactive collectors, and health check details associated with your child orgs.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X GET \
  https://api.sumologic.com/api/v1/collectors/overview
```

#### Responses

```json title="Sample response"
{
    "installedCollectorsCount": 1533,
    "installedSourcesCount": 46936,
    "hostedCollectorsCount": 151,
    "hostedSourcesCount": 320,
    "offlineCollectorsCount": 770,
    "errors": 3845,
    "warnings": 0
}
```

</details>

---

### Get OpenTelemetry Collectors overview

<details>
<summary><span className="api get">GET</span><code>/v1/otCollectors/overview</code></summary>
<p/>

Get an overview of OT Collectors and Source Templates for your account. Returns collector and source template counts, offline collector count, health incident totals, upgrade availability, and collectors with no linked source template.

This example gets an overview of OT Collectors and Source Templates.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X GET \
  https://api.sumologic.com/api/v1/otCollectors/overview
```

#### Responses

```json title="Sample response"
{
    "otCollectorsCount": 100,
    "sourceTemplatesCount": 100,
    "offlineCollectorsCount": 10,
    "errors": 5,
    "warnings": 3,
    "upgradeAvailableCount": 10,
    "collectorsWithNoSourceTemplateLinkedCount": 2,
    "noDataCollectorsCount": 4
}
```

</details>

---

## POST methods

### Create hosted collector

<details>
<summary><span className="api post">POST</span><code>/collectors</code></summary>
<p/>

Use the POST method with a JSON file to create a new Hosted Collector. The required parameters can be referenced in the [Response fields](#response-fields) table above. Note that the `id` field should be omitted when creating a new Hosted Collector.

This method can only be used to create Hosted Collectors. You must [install a Collector manually](/docs/send-data/installed-collectors/sources) to create an Installed Collector.

This example creates a new Hosted Collector using the parameters in the JSON file.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X POST \
  -H "Content-Type: application/json" \
  -T hosted_collector.json \
  https://api.sumologic.com/api/v1/collectors
```

```json title="Sample request JSON (hosted_collector.json)"
{
  "collector":{
    "collectorType":"Hosted",
    "name":"My Hosted Collector",
    "description":"An example Hosted Collector",
    "category":"HTTP Collection",
    "fields": {
        "_budget":"test_budget"
    }
  }
}
```

#### Responses

```json title="Sample response"
{
  "collector":{
    "id":102087219,
    "name":"My Hosted Collector",
    "description":"An example Hosted Collector",
    "category":"HTTP Collection",
    "timeZone":"UTC",
    "fields":{
      "_budget":"test_budget"
    },
    "links":[{
      "rel":"sources",
      "href":"/v1/collectors/102087219/sources"
    }],
    "collectorType":"Hosted",
    "collectorVersion":"",
    "lastSeenAlive":1536618284387,
    "alive":true
  }
}
```

</details>

---

## PUT methods

### Update a collector

<details>
<summary><span className="api put">PUT</span><code>/collectors/&#123;id&#125;</code></summary>
<p/>

Use the PUT method with your JSON file to update an existing Collector. Available parameters can be referenced in the [Response fields](#response-fields) table above. The JSON request file must specify values for all required fields. Not modifiable fields must match their current values in the system. This is in accordance with HTTP 1.1 RFC-2616 Section 9.6.

Updating a Collector also requires the "If-Match" header to be specified with the "ETag" provided in the headers of a previous GET request.

#### Parameters

| Parameter | Type | Required? | Default | Description |
|:--|:--|:--|:--|:--|
| `id` | Integer | Yes | NA | ID of the Collector. |

This example changes the Collector to set the parameter "ephemeral" to true.

First, use a GET request with the `-v` flag to obtain the "ETag" header value.

```bash title="Sample initial GET request"
curl -v -u '<accessId>:<accessKey>' -X GET \
  https://api.sumologic.com/api/v1/collectors/15
```

```sh title="Sample initial GET response"
< HTTP/1.1 200 OK
< ETag: "f58d12c6986f80d6ca25ed8a3943daa9"
...
{
  "collector":{
    "id":15,
    "name":"dev-host-1",
    "timeZone":"UTC",
    "ephemeral":false,
    "sourceSyncMode":"Json",
    "collectorType":"Installable",
    "collectorVersion":"19.162",
    "osVersion":"3.13.0-92-generic",
    "osName":"Linux",
    "osArch":"amd64",
    "lastSeenAlive":1471553974526,
    "alive":true
  }
}
* Connection #0 to host api.sumologic.com left intact
```

Next, modify the Collector's JSON attributes as needed (in this example, setting `"ephemeral"` to `true`), and use a PUT request, passing the `ETag` value obtained above with the "If-Match" header.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X PUT \
  -H "Content-Type: application/json" \
  -H "If-Match: \"f58d12c6986f80d6ca25ed8a3943daa9\"" \
  -T updated_collector.json \
  https://api.sumologic.com/api/v1/collectors/15
```

```json title="Sample request JSON (updated_collector.json)"
{
 "collector":{
    "id":15,
    "name":"dev-host-1",
    "timeZone":"UTC",
    "ephemeral":true,
    "sourceSyncMode":"Json",
    "collectorType":"Installable",
    "collectorVersion":"19.162",
    "osVersion":"3.13.0-92-generic",
    "osName":"Linux",
    "osArch":"amd64",
    "lastSeenAlive":1471553974526,
    "alive":true
  }
}
```

#### Responses

```json title="Sample response"
{
  "collector":{
    "id":15,
    "name":"dev-host-1",
    "timeZone":"UTC",
    "ephemeral":true,
    "sourceSyncMode":"Json",
    "collectorType":"Installable",
    "collectorVersion":"19.162",
    "osVersion":"3.13.0-92-generic",
    "osName":"Linux",
    "osArch":"amd64",
    "lastSeenAlive":1471554424736,
    "alive":true
  }
}
```

</details>

---

## DELETE methods

### Delete collector by ID

<details>
<summary><span className="api delete">DELETE</span><code>/collectors/&#123;id&#125;</code></summary>
<p/>

Use the DELETE method to delete an existing Collector.

#### Parameters

| Parameter | Type | Required? | Default | Description |
|:--|:--|:--|:--|:--|
| `id` | Integer | Yes | NA | Unique identifier of the Collector. |

This example deletes the Collector with ID 15.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X DELETE \
  https://api.sumologic.com/api/v1/collectors/15
```

#### Responses

There will be no response body, only a `200 OK` response code.

</details>

---

### Delete offline collectors

<details>
<summary><span className="api delete">DELETE</span><code>/collectors/offline</code></summary>
<p/>

Delete **Installed** Collectors last seen alive before a specified number of days.

#### Parameters

| Parameter | Type | Required? | Default | Description |
|:--|:--|:--|:--|:--|
| `aliveBeforeDays` | Integer | No | 100 | The minimum number of days the Collectors have been offline. Must be at least 1 day. |


In this example, setting `aliveBeforeDays=10` deletes all the Installed Collectors that have been offline for at least 10 days.

```bash title="Sample request"
curl -u '<accessId>:<accessKey>' -X DELETE \
  'https://api.sumologic.com/api/v1/collectors/offline?aliveBeforeDays=10'
```

#### Responses

There will be no response body, only a `200 OK` response with the message `The delete task has been initiated`. To check the status, make GET requests and see if the Collectors have been deleted.

</details>

---

## Error codes and messages

| Code | Message |
|:--|:--|
| `BadRequestCollectorId` | Request body contains an invalid Collector ID. |
| `CannotModifyCollector` | User is not authorized to modify the specified Collector. |
| `CollectorDescriptionTooLong` | Maximum description length is 1024 characters. |
| `CollectorNameTooLong` | Maximum name length is 128 characters. |
| `createValidationError` | The specified ID is invalid. |
| `DuplicateResourceName` | A resource with the same name already exists. |
| `InvalidCollector` | The specified Collector ID is invalid. |
| `InvalidCollectorType` | Invalid Collector type for the requested operation. |

---
