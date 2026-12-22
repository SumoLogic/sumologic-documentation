---
id: search-job
title: Search Job APIs
sidebar_label: Search Job
description: Search Job APIs provide access to resources and log data from third-party scripts and applications, available as a legacy API or through the newer OpenAPI-based Search Job Management API.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import ApiIntro from '../reuse/api-intro.md';
import ApiRoles from '../reuse/api-roles.md';

<img src={useBaseUrl('img/icons/search.png')} alt="Search icon" width="55"/>

The Search Job API provides third-party scripts and applications access to your log data through access key/access ID authentication. It's available in two versions:

* **[Search Job Management API](#search-job-management-api)**. Built with OpenAPI specifications. Each request is addressed by the search job's `jobId` alone, so it does not require session cookies to keep a search job alive between requests. We recommend this version for new integrations.
* **[Legacy Search Job API](/docs/api/search-job-legacy)**. The earlier version. Requires session cookies to keep a search job alive between requests, and is slower than the OpenAPI-based version.

## Prerequisites

The Search Job API is available to Enterprise accounts.

| Account Type | Account Level |
|:--|:--|
| Cloud Flex Legacy | Enterprise |
| Sumo Logic Credits | Trial, Enterprise Operations, Enterprise Security, Enterprise Suite |

:::info Required permissions

<ApiRoles/>

* [Security](/docs/manage/users-roles/roles/role-capabilities/#security)
    * Manage Access Keys

:::

:::note
For an access key with a customized scope, make sure **Run Log Search** is added to the scope.
:::

## Session timeout

While the search job is running you need to request the job status based on the search job ID. The API keeps the search job alive by either polling for status every 20 to 30 seconds or gathering results. If the search job is not kept alive by API requests, it is canceled. When a search job is canceled for inactivity, you will get a 404 status.

There's a query timeout after eight hours, even if the API is polling and making requests. If you are running very few queries, you may be able to go a little longer, but you can expect most of your queries to end after eight hours.

You can start requesting results asynchronously while the job is running and page through partial results while the job is in progress.

:::note
For the [Legacy Search Job API](/docs/api/search-job-legacy), a 404 status can also result from a missing session cookie, since that version requires cookies to keep a search job alive.
:::

## Search job result limits

| Data Tier | Non-aggregate Search |
| :- | :- |
| Continuous | Can return up to 100K messages per search. |
| Frequent  | Can return up to 100K messages per search. |
| Infrequent  | Can return up to 100K messages per search. |

:::info
Flex Licensing model can return up to 100K messages per search.
:::

If you need more results, you'll need to break up your search into several searches that span smaller blocks of the time range needed.

## Rate limit throttling

In general, API processing has the following limits:

import RateLimit from '../reuse/api-rate-limit.md';

<RateLimit/>

Search Job APIs have additional limits. A limit of 200 active concurrent search jobs applies to your organization. Once you reach the limit of 200 active searches, attempting an additional search will return a status code of `429 Too Many Requests`, indicating that you've exceeded the permitted search job limit. 

This limit applies only to Search Job API searches, and does not take into account searches run from the Sumo Logic UI, scheduled searches, or dashboard panel searches that are running at the same time. If the search job is not kept alive by API requests every 20-30 seconds, it is canceled.

You can reduce the number of active search jobs by explicitly deleting a search after you receive the results. Manual deletion of searches helps maintain a low count of active searches and helps keep you from reaching the Search Job API throttling limit. See [Deleting a search job](/docs/api/search-job-legacy/#delete-a-search-job) for details.

## Process flow

The following figure shows the process flow for search jobs.

<img src={useBaseUrl('img/api/search_job_api_process_flow.png')} alt="search_job_api_process_flow" width="400"/>

1. **Request.** You request a search job, giving the query and time range.
2. **Response.** Sumo Logic responds with a job ID. If there’s a problem with the request, an error code is provided (see the list of error codes following the figure).
3. **Request.** Use the job ID to request search status. This needs to be done at least every 20-30 seconds so the search session is not canceled due to inactivity.
4. **Response.** Sumo Logic responds with job status. An error code (404) is returned if the request could not be completed. The status includes the current state of the search job (gathering results, done executing, etc.). It also includes the message and record counts based on how many results have already been found while executing the search. For non-aggregation queries, only the number of messages is reported. For aggregation queries, the number of records produced is also reported. The search job status provides access to an implicitly generated histogram of the distribution of found messages over the time range specified for the search job. During and after execution, the API can be used to request available messages and records in a paging fashion. Check the `pendingErrors` value in every status response. If it contains any errors, stop and do not request results. See [Handle pending errors](/docs/api/search-job-legacy/#handle-pending-errors).
5. **Request.** You request results. It’s not necessary for the search to be complete for the user to request results; the process works asynchronously. You can repeat the request as often as needed to keep seeing updated results, keeping in mind the rate limits. The Search Job API can return 100K messages per search.
6. **Response.** Sumo Logic delivers JSON-formatted search results as requested. The API can deliver partial results that the user can start paging through, even as new results continue to come in. If there’s a problem with the results, an error code is provided (see the list of error codes following the figure).

## Errors

**Generic errors that apply to all APIs**

| Code | Error | Description |
|:--|:--|:--|
| `301` | `moved` | The requested resource SHOULD be accessed through returned URI in Location Header. |
| `401` | `unauthorized` | Credential could not be verified. |
| `403` | `forbidden` | This operation is not allowed for your account type. |
| `404` | `notfound` | Requested resource could not be found. |
| `405` | `method.unsupported` | Unsupported method for URL. |
| `415` | `contenttype.invalid` | Invalid content type. |
| `429` | `rate.limit.exceeded` | The API request rate is higher than 4 requests per second or your organization has exceeded the 200 active concurrent search job limit. |
| `500` | `internal.error` | Internal server error. |
| `503` | `service.unavailable` | Service is currently unavailable. |

**Errors when creating the search query (#2 in the [process flow](#process-flow))**

| Code | Error | Description |
|:--|:--|:--|
| `400` | `generic` | Generic error. |
| `400` | `invalid.timestamp.to` | The 'to' field contains an invalid time. |
| `400` | `invalid.timestamp.from` | The 'from' field contains an invalid time. |
| `400` | `to.smaller.than.from` | The 'from' time cannot be larger than the 'to' time. |
| `400` | `unknown.timezone` | The 'timezone' value is not a known time zone. See this [Wikipedia article](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) for a list of time zone codes. |
| `400` | `empty.timezone` | The 'timezone' cannot be blank. |
| `400` | `no.query` | No 'query' parameter was provided. |
| `400` | `unknown.time.type` | Time type is not correct. |
| `400` | `parse.error` | Unable to parse query. |

**Error when requesting status (#3 in the [process flow](#process-flow))**


| Code | Error | Description |
|:--|:--|:--|
| `404` | `jobid.invalid` | Job ID is invalid. |

**Errors when paging through the result set (#5 in the [process flow](#process-flow))**

| Code | Error | Description |
|:--|:--|:--|
| `400` | `jobid.invalid` | Job ID is invalid. |
| `400` | `offset.missing` | Offset is missing. |
| `400` | `offset.negative` | Offset cannot be negative. |
| `400` | `limit.missing` | Limit is missing. |
| `400` | `limit.zero` | Limit cannot be 0. |
| `400` | `limit.negative` | Limit cannot be negative. |
| `400` | `no.records.not.an.aggregation.query` | No records; query is not an aggregation |

## Search Job Management API

The Search Job Management API is built with OpenAPI specifications. Each request is addressed by the search job's `jobId` alone, so it does not require session cookies to keep a search job alive between requests.

:::tip MSSP multi-org searches
If you manage child organizations, you can run a search job across one, several, or all of them by setting `childOrgIds` or `includeAllChildOrgs` when you create the search job. This is the API equivalent of the multi-org search available in the Search UI. [Learn more](/docs/search/search-across-child-orgs/).

| Parameter | Type | Description |
|:--|:--|:--|
| `childOrgIds` | Array of strings | List of child org IDs to run the search on. |
| `includeAllChildOrgs` | Boolean | When `true`, runs the search across all child orgs of the authenticated parent org. Takes precedence over `childOrgIds` if both are set. Default is `false`. |
:::

### Documentation

<ApiIntro/>

| Region code | Region name | AWS region | API endpoint |
|:----|:----|:---|:-----|
| AU  | Asia Pacific (Sydney)  | ap-southeast-2 | https://api.au.sumologic.com/docs/#tag/searchJobManagement   |
| CA  | Canada (Central)       | ca-central-1   | https://api.ca.sumologic.com/docs/#tag/searchJobManagement   |
| CH  | Switzerland (Zurich)   | eu-central-2   | https://api.ch.sumologic.com/docs/#tag/searchJobManagement  |
| DE  | EU (Frankfurt)         | eu-central-1   | https://api.de.sumologic.com/docs/#tag/searchJobManagement   |
| ESC | AWS European Sovereign Cloud | eusc-de-east-1 | https://api.esc.sumologic.com/docs/#tag/searchJobManagement  |
| EU  | EU (Ireland)           | eu-west-1      | https://api.eu.sumologic.com/docs/#tag/searchJobManagement   |
| FED | US East (N. Virginia)  | us-east-1      | https://api.fed.sumologic.com/docs/#tag/searchJobManagement  |
| JP  | Asia Pacific (Tokyo)   | ap-northeast-1 | https://api.jp.sumologic.com/docs/#tag/searchJobManagement   |
| KR  | Asia Pacific (Seoul)   | ap-northeast-2 | https://api.kr.sumologic.com/docs/#tag/searchJobManagement   |
| US1 | US East (N. Virginia)  | us-east-1      | https://api.sumologic.com/docs/#tag/searchJobManagement      |
| US2 | US West (Oregon)       | us-west-2      | https://api.us2.sumologic.com/docs/#tag/searchJobManagement  |
