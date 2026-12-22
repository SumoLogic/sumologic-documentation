---
slug: /api/collector-management
title: Collector Management APIs
sidebar_label: Collectors
description: The Collector Management API gives you the ability to manage Collectors and Sources from HTTP endpoints.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import ApiIntro from '../../reuse/api-intro.md';
import ApiRoles from '../../reuse/api-roles.md';

<img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data Collection icon" width="50"/>

The Collector Management API gives you the ability to manage Collectors and Sources from HTTP endpoints. See the topics below for Collector API and Source API methods and examples, as well as upgrading and downgrading Collectors using the API.

:::warning
Collector Management APIs are not yet built with OpenAPI specifications and therefore not included in our [Swagger docs](https://api.sumologic.com/docs/). Instead, refer to the documentation below.
:::

## Installed collector and hosted collector

For legacy installed collectors or sources, refer to our legacy [collectors](/docs/api/collector-management/collector-api-methods-examples/) or [sources](/docs/api/collector-management/source-api/) API documentation.

## OpenTelemetry Collector

This API manages your OpenTelemetry collectors.

<ApiIntro/>

| Region code | Region name | AWS region | API endpoint |
|:----|:----|:---|:-----|
| AU  | Asia Pacific (Sydney)  | ap-southeast-2 | https://api.au.sumologic.com/docs/#tag/otCollectorManagementExternal   |
| CA  | Canada (Central)       | ca-central-1   | https://api.ca.sumologic.com/docs/#tag/otCollectorManagementExternal   |
| CH  | Switzerland (Zurich)   | eu-central-2   | https://api.ch.sumologic.com/docs/#tag/otCollectorManagementExternal  |
| DE  | EU (Frankfurt)         | eu-central-1   | https://api.de.sumologic.com/docs/#tag/otCollectorManagementExternal   |
| ESC | AWS European Sovereign Cloud | eusc-de-east-1 | https://api.esc.sumologic.com/docs/#tag/otCollectorManagementExternal  |
| EU  | EU (Ireland)           | eu-west-1      | https://api.eu.sumologic.com/docs/#tag/otCollectorManagementExternal   |
| FED | US East (N. Virginia)  | us-east-1      | https://api.fed.sumologic.com/docs/#tag/otCollectorManagementExternal  |
| JP  | Asia Pacific (Tokyo)   | ap-northeast-1 | https://api.jp.sumologic.com/docs/#tag/otCollectorManagementExternal   |
| KR  | Asia Pacific (Seoul)   | ap-northeast-2 | https://api.kr.sumologic.com/docs/#tag/otCollectorManagementExternal   |
| US1 | US East (N. Virginia)  | us-east-1      | https://api.sumologic.com/docs/#tag/otCollectorManagementExternal      |
| US2 | US West (Oregon)       | us-west-2      | https://api.us2.sumologic.com/docs/#tag/otCollectorManagementExternal  |

:::info Required permissions

<ApiRoles/>

* Data Management
    * Manage Collectors
    * View Collectors

:::

## Guide contents

In this section, we'll introduce the following concepts:

<div className="box-wrapper" markdown="1">
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/api/collector-management/collector-api-methods-examples')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data Collection icon" width="50"/><h4>Collector API Methods and Examples</h4></a>
  <p>View, create, update, and delete Collectors.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/api/collector-management/source-api')}><img src={useBaseUrl('img/icons/operations/collect.png')} alt="Collect icon" width="50"/><h4>Source API Methods and Examples</h4></a>
  <p>View, create, update, and delete the Sources on a Collector.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/api/collector-management/upgrade-downgrade-collectors')}><img src={useBaseUrl('img/icons/operations/continuous-upgrades.png')} alt="Continuous Upgrades icon" width="50"/><h4>Upgrade or Downgrade Collectors</h4></a>
  <p>Manage the software versions of your Installed Collectors.</p>
  </div>
</div>
</div>
