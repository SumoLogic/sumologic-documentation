---
id: getting-started
title: Get Started with Sumo Logic APIs
sidebar_label: Get started
description: Find your API endpoint, create an access key, make your first request, and learn about status codes and rate limits.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/icons/security/security-and-compliance.png')} alt="Security and Compliance icon" width="40"/>

This guide covers everything you need to make your first Sumo Logic API request: finding your endpoint, creating an access key, sending a request, and understanding status codes and rate limits.

Sumo Logic APIs follow Representational State Transfer (REST) patterns and are optimized for ease of use and consistency. Our interactive API docs have been developed with the [OpenAPI Specification](https://www.openapis.org/), unless otherwise stated. The API docs on this site serve as supplemental information.

## What you'll need

* A Sumo Logic account and a user with the [role capabilities](/docs/manage/users-roles/roles/role-capabilities) for the tasks you want to automate.
* An [access ID and access key](/docs/manage/security/access-keys).
* The API endpoint for your [deployment](#which-endpoint-should-i-use).

## Documentation

To access our API documentation, navigate to the appropriate link based on your Sumo Logic deployment. If you're not sure, see [Which endpoint should I use?](#which-endpoint-should-i-use)

| Region code | Region name | AWS region | API endpoint |
|:----|:----|:---|:-----|
| AU  | Asia Pacific (Sydney)  | ap-southeast-2 | https://api.au.sumologic.com/docs/   |
| CA  | Canada (Central)       | ca-central-1   | https://api.ca.sumologic.com/docs/   |
| CH  | Switzerland (Zurich)   | eu-central-2   | https://api.ch.sumologic.com/docs/  |
| DE  | EU (Frankfurt)         | eu-central-1   | https://api.de.sumologic.com/docs/   |
| ESC | AWS European Sovereign Cloud | eusc-de-east-1 | https://api.esc.sumologic.com/docs/  |
| EU  | EU (Ireland)           | eu-west-1      | https://api.eu.sumologic.com/docs/   |
| FED | US East (N. Virginia)  | us-east-1      | https://api.fed.sumologic.com/docs/  |
| JP  | Asia Pacific (Tokyo)   | ap-northeast-1 | https://api.jp.sumologic.com/docs/   |
| KR  | Asia Pacific (Seoul)   | ap-northeast-2 | https://api.kr.sumologic.com/docs/   |
| US1 | US East (N. Virginia)  | us-east-1      | https://api.sumologic.com/docs/      |
| US2 | US West (Oregon)       | us-west-2      | https://api.us2.sumologic.com/docs/  |

## Authentication

Sumo Logic supports the following options for API authentication:
* Access ID and access key
* Base64-encoded access id and access key

See [Access Keys](/docs/manage/security/access-keys) to learn how to generate an access key. Make sure to copy the key you create, because it is displayed only once.

:::info Required permissions
Because access keys use the permissions of the user running the key, ensure that the user utilizing a key has the [role capabilities](/docs/manage/users-roles/roles/role-capabilities) needed to execute the tasks the key is needed for.
:::

### Access ID and access key

When you have an `accessId` and `accessKey`, you can execute requests like the following:

```bash
curl -u "<accessId>:<accessKey>" -X GET <API Endpoint>
```

Where `<API Endpoint>` is the Sumo Logic API URL you're sending requests to. For more information, see [Sumo Logic Endpoints](#sumo-logic-endpoints-by-deployment-and-firewall-security).

### Basic Access (Base64 encoded)

If you prefer to use [basic access authentication](https://en.wikipedia.org/wiki/Basic_access_authentication), you can do a Base64 encoding of your `<accessId>:<accessKey>` to authenticate your HTTPS request. The following is an example request. Replace the placeholder `<encoded>` with your encoded access id and access key string:

```bash
curl -H "Authorization: Basic <encoded>" -X GET <API Endpoint>
```

The spacing in the **Authorization** field is required.


#### Base64 example

In most Linux distributions, you can use the `base64` command. As an example, if your access id is `Aladdin` and your access key is `OpenSesame`, then the command would be as follows:

```bash
echo -n "Aladdin:OpenSesame" | base64 --wrap 0
```

The `-n` ensures that an extra newline is not encoded.

This would yield a Base64 encoded string `QWxhZGRpbjpPcGVuU2VzYW1l` that is used like this:

```
"Authorization: Basic QWxhZGRpbjpPcGVuU2VzYW1l"
```


## Make your first request

After you find your [endpoint](#sumo-logic-endpoints-by-deployment-and-firewall-security) and create an [access key](/docs/manage/security/access-keys), list the collectors in your account:

```bash
curl -u "<accessId>:<accessKey>" -X GET "https://api.<deployment>.sumologic.com/api/v1/collectors?limit=10"
```

Add `| python3 -m json.tool` to the end of the command to format the JSON output. Replace `<deployment>` with your deployment code (for US1, use `https://api.sumologic.com/api/v1/collectors?limit=10`). A `200` response returns JSON describing your collectors. For any other status, see [Status codes](#status-codes) and [Troubleshooting](/docs/api/about-apis/troubleshooting).

## Sumo Logic endpoints by deployment and firewall security

<img src={useBaseUrl('img/icons/operations/firewall.png')} alt="Firewall icon" width="50"/>

Sumo Logic has several deployments that are assigned depending on the geographic location and the date an account is created.

Sumo Logic redirects your browser to the correct login URL and also redirects Collectors to the correct endpoint. However, if you're using an API you'll need to manually direct your API client to the correct Sumo Logic API URL.

<div class="responsive-table">

| Region | Service<br/>(login URL) | API endpoint | Collection | Syslog | OTel |
|:--|:--|:--|:--|:--|:--|
| AU | [service.au.sumologic.com](https://service.au.sumologic.com) | `api.au.sumologic.com/api/` | `collectors.au.sumologic.com` | `syslog.collection.au.sumologic.com` | `open-collectors.au.sumologic.com` |
| CA | [service.ca.sumologic.com](https://service.ca.sumologic.com) | `api.ca.sumologic.com/api/` | `collectors.ca.sumologic.com` | `syslog.collection.ca.sumologic.com` | `open-collectors.ca.sumologic.com` |
| CH | [service.ch.sumologic.com](https://service.ch.sumologic.com) | `api.ch.sumologic.com/api/` | `collectors.ch.sumologic.com`<br/>`endpoint1-9.collection.ch.sumologic.com` | `syslog.collection.ch.sumologic.com` | `open-collectors.ch.sumologic.com` |
| DE | [service.de.sumologic.com](https://service.de.sumologic.com) | `api.de.sumologic.com/api/` | `collectors.de.sumologic.com` | `syslog.collection.de.sumologic.com` | `open-collectors.de.sumologic.com` |
| ESC | [service.esc.sumologic.com](https://service.esc.sumologic.com) | `api.esc.sumologic.com/api/` | `collectors.esc.sumologic.com` | `syslog.collection.esc.sumologic.com` | `open-collectors.esc.sumologic.com` |
| EU | [service.eu.sumologic.com](https://service.eu.sumologic.com) | `api.eu.sumologic.com/api/` | `collectors.eu.sumologic.com`<br/>`endpoint1.collection.eu.sumologic.com` | `syslog.collection.eu.sumologic.com` | `open-collectors.eu.sumologic.com` |
| FED | [service.fed.sumologic.com](https://service.fed.sumologic.com) | `api.fed.sumologic.com/api/` | `collectors.fed.sumologic.com` | `syslog.collection.fed.sumologic.com` | `open-collectors.fed.sumologic.com` |
| JP | [service.jp.sumologic.com](https://service.jp.sumologic.com) | `api.jp.sumologic.com/api/` | `collectors.jp.sumologic.com` | `syslog.collection.jp.sumologic.com` | `open-collectors.jp.sumologic.com` |
| KR | [service.kr.sumologic.com](https://service.kr.sumologic.com) | `api.kr.sumologic.com/api/` | `collectors.kr.sumologic.com` | `syslog.collection.kr.sumologic.com` | `open-collectors.kr.sumologic.com` |
| US1 | [service.sumologic.com](https://service.sumologic.com) | `api.sumologic.com/api/` | `collectors.sumologic.com`<br/>`endpoint1-5.collection.sumologic.com` | `syslog.collection.us1.sumologic.com` | `open-collectors.sumologic.com` |
| US2 | [service.us2.sumologic.com](https://service.us2.sumologic.com) | `api.us2.sumologic.com/api/` | `collectors.us2.sumologic.com`<br/>`endpoint1-9.collection.us2.sumologic.com` | `syslog.collection.us2.sumologic.com` | `open-collectors.us2.sumologic.com` |

</div>

### Which endpoint should I use?

To determine which endpoint you should use, you'll need to find your account's deployment pod, which is located in the Sumo Logic URL you use. If you see `us2`, that means you're running on the US2 pod. If you see `eu`, `jp`, `de`, `ca`, `kr`, `ch`, `esc`, or `au`, you're on one of those pods. The only exception is the US1 pod, which uses `service.sumologic.com`.

The specific collection endpoint will vary per account. The general format is: `endpoint[N].collection.[deploymentID].sumologic.com`.

You can also determine which deployment pod your account is using by creating an [HTTP Source](/docs/send-data/hosted-collectors/http-source/logs-metrics) and looking at the provided URL.


### Securing access to Sumo Logic infrastructure via DNS name or IP address

See the [static IP addresses for Cloud-to-Cloud Integration Sources](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework#static-ip-addresses).

For collection to work, your firewall must allow outbound traffic to Sumo Logic. Refer to [Test Connectivity for Sumo Logic Collectors](/docs/send-data/installed-collectors/collector-installation-reference/test-connectivity-sumo-collectors) for instructions on allowing outbound traffic over port 443.

* If your firewall allows DNS entries, add the following to the allowlist in your firewall to allow outbound traffic to sumologic.com:
   ```
   *.sumologic.com
   ```
   * By default, the Collector contacts `collectors.sumologic.com` before it is redirected to a deployment-specific endpoint such as `collectors.us2.sumologic.com` and `endpoint[N].collection.[deploymentID].[sumologic.com]`.
* If your firewall does not allow DNS entries, you need to allowlist all of the IP addresses for your deployment region. The addresses to allowlist depend on your Sumo Logic deployment.
   * To determine the IP addresses that require allowlisting, download the JSON object provided by Amazon Web Services (AWS). Amazon advises that this file will change several times a week. For details on how the file is updated, its usage, its syntax, and how to download the JSON file, see [AWS IP Address Ranges](https://docs.aws.amazon.com/general/latest/gr/aws-ip-ranges.html).

### FedRAMP deployment

Sumo Logic's FedRAMP deployment is similar to our other deployments, such as US2, except that FedRAMP is certified to comply with the United States Standards for Security Categorization of Federal Information and Information Systems ([FIPS-199](https://en.wikipedia.org/wiki/FIPS_199)). In this deployment, we adhere to specific security requirements that are required for handling, storing, and transmitting data classified in the "Moderate" impact level.

### AWS region by Sumo Logic deployment

import AWSDeploymentRegion from '../../reuse/aws-region-by-sumo-deployment.md';

<AWSDeploymentRegion/>

## Status codes

Generic status codes that apply to all our APIs. See the [HTTP status code registry](https://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml) for reference.

| HTTP Status Code | Error Code          | Description                 
|:------------------|:---------------------|:-------------------------------------|
| 301              | moved               | The requested resource SHOULD be accessed through returned URI in Location Header. See [troubleshooting](/docs/api/about-apis/troubleshooting) for details.                                       |
| 401              | unauthorized        | Credential could not be verified.                                                                                                                                                      |
| 403              | forbidden           | This operation is not allowed for your account type or the user does not have the role capability to perform this action. See [troubleshooting](/docs/api/about-apis/troubleshooting) for details. |
| 404              | notfound            | Requested resource could not be found.                                                                                                                                                 |
| 405              | method.unsupported  | Unsupported method for URL.                                                                                                                                                            |
| 415              | contenttype.invalid | Invalid content type.                                                                                                                                                                  |
| 429              | rate.limit.exceeded | The request rate limit (four requests per second per user) or the concurrent request limit (10 per access key) was exceeded. See [Rate limiting](#rate-limiting). |
| 500              | internal.error      | Internal server error.                                                                                                                                                                 |
| 503              | service.unavailable | Service is currently unavailable.                                                                                                                                                      |

## Rate limiting

* A rate limit of four API requests per second (240 requests per minute) applies to all API calls from a user.
* A rate limit of 10 concurrent requests to any API endpoint applies to an access key.

If either limit is exceeded, a `429` status code with the error code `rate.limit.exceeded` is returned. Wait before retrying.

## Versioning and conflict detection  

The [Collector Management API](/docs/api/collector-management) uses optimistic locking to deal with versioning and conflict detection. Any response that returns a single entity will have an ETag header which identifies the version of that entity.

Subsequent updates (`PUT` requests) to that entity must provide the value of the `ETag` header in an If-Match header; if the header is missing or no longer corresponds to the latest version of the entity, the request will fail (with `403 Forbidden` or `412 Precondition Failed`, respectively).

Clients must be prepared to handle such failures if they anticipate concurrent updates to the entities. Additionally, the value of the `ETag` header may be provided in an `If-None-Match` header in future `GET` requests for caching purposes.


## Sumo Logic alerts from static IP addresses

Sumo Logic provides notifications through static IP addresses. You can allowlist those IP addresses to receive notifications directly from Sumo Logic. For a list of our allowlist addresses, contact [Support](https://support.sumologic.com/support/s).

