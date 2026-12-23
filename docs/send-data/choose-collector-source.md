---
id: choose-collector-source
title: Choosing a Sumo Logic Collector and Source
sidebar_label: Choose a Collector and Source
description: Choose the right data source type in Sumo Logic for collecting logs, metrics, or traces using OpenTelemetry Collectors, installed collectors, and hosted collectors.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import Iframe from 'react-iframe';

To send your data to Sumo Logic, you have a few options. We have two types of installed agents and offer a collector fully hosted by us.

:::info
Ingested log data is stored in the service and is not editable. If you ingest sensitive data by mistake, you can remove it from Sumo Logic using [deletion requests](/docs/manage/deletion-requests/). A deletion request deletes the data that matches your time range and filter from supported data sources, such as partitions and the default view. You can also manage deletion requests programmatically with the [Data Deletion Rules API](/docs/api/data-deletion-rules/). Deleted data cannot be recovered.

If you only need to hide log lines from certain users rather than delete them, you can use keyword searches as [Role Filters](/docs/manage/users-roles/roles/construct-search-filter-for-role/). An administrator can set up a role filter, but other administrators in your environment with the appropriate rights can reverse it. Alternatively, the Sumo Logic engineering team can implement a role filter that is invisible and unchangeable by any users, including admins.
:::

## Sumo Logic collectors

### OpenTelemetry Distribution (installed Agent)

**Distribution of OpenTelemetry** is the next-generation agent for data collection.

The Sumo Logic Distribution for [OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector) is built with the [opentelemetry-collector-builder](https://github.com/open-telemetry/opentelemetry-collector-builder) and provides a single unified agent to send Logs, Metrics, Traces, and Metadata to Sumo Logic.

Refer to [Sumo Logic Distribution for OpenTelemetry Collector](/docs/send-data/opentelemetry-collector/) documentation for more information.

It's supported on Linux, macOS, Windows, and Kubernetes environments and can use any of the following sources:

* Local File
* Host/Process Metrics
* Windows Log Event
* HTTP Traces
* Syslog
* HTTP with OTLP formats
* And more than 60 ways to collector logs, metrics, and traces.

For full details on limitations, what's supported, and what's different see our [comparison documentation](/docs/send-data/choose-collector-source/#when-to-choose-installed-collector-vs-opentelemetry-collector).

### Installed collectors (installed agent)

Installed collectors are a good fit for small log messages at low CPU utilization, source types only available on Sumo Logic installed collectors, or security data that requires them.

[Installed collectors](/docs/send-data/installed-collectors) are deployed in your environment, on a local machine, a machine in your organization, or even an Amazon Machine Image (AMI). Installed collectors require a software download and installation. Sumo Logic releases collector software upgrades regularly.

Consider having an installed collector on a dedicated machine when:

* You need to collect data with a [source only available on installed collectors](/docs/send-data/installed-collectors/sources).
* You are running a high-bandwidth network with high logging levels.
* You want a central collection point for many sources.

Consider having more than one installed collector if:

* You expect the collector to ingest from at least 500 separate files.
* Your hardware has memory or CPU limitations.
* You expect combined logging traffic for one collector to be higher than 15,000 events per second.
* Your network clusters or regions are geographically separated.
* You prefer to install many collectors, for example, one per machine, to collect local files.

To help design your deployment, see [how installed collectors work](/docs/send-data/installed-collectors) and [Best Practices: Local and Centralized Data Collection](/docs/send-data/best-practices#local-and-centralized-data-collection).

For details on system requirements, see [installed collector requirements](/docs/get-started/system-requirements/#installed-collector-requirements).

### Compare installed collectors and OpenTelemetry Collectors​

:::tip
For most log ingestion workloads, we recommend the OpenTelemetry Collector. It has stronger CPU efficiency and scales across more sources than the installed collector, especially as throughput grows. See [Installed Collector vs OpenTelemetry Collector Performance Benchmarks](/docs/send-data/ic-vs-ot-collector-performance-benchmarks/) for the data behind this recommendation.
:::

The installed collector and OpenTelemetry Collector are two popular collectors used for collecting metrics, traces, and logs from various sources. While both collectors have their own unique features and advantages, there are some key differences between them.

**Installed collector**. The installed collector is a standalone agent that runs on Linux, MacOS, Kubernetes, and Windows platforms. It supports a wide range of sources, including Local File, Syslog, Host/Process Metrics, Streaming Metrics, Transaction Tracing, and many more. It also provides support for remote management and configuration, Ingest Budgets, Collector Management API, and CPU targets.

**OpenTelemetry Collector**. The OpenTelemetry Collector is a single-agent management solution that runs on Linux, MacOS, Kubernetes, and Windows platforms. It supports sources such as Local File, Syslog, Host/Process Metrics, Streaming Metrics, and Transaction Tracing. It provides support for Ingest Budgets, Collector Management API, and remote management. However, it does not provide support for remote upgrades or CPU targets. Instead, upgrades are managed through package managers (yum, apt-get).

:::training Micro Lesson
Watch this micro lesson to learn why OpenTelemetry Collector should be your first choice.

<Iframe url="https://fast.wistia.net/embed/iframe/g078z3y6ux?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Benefits of choosing OpenTelemetry collector over Installed collector"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

#### When to choose installed collector vs. OpenTelemetry Collector

The following table shows the comparison between the installed collector and OpenTelemetry Collector based on their supported platforms and sources, and their ideal use cases.

<table>
  <thead>
    <tr>
      <th style={{verticalAlign: 'top', textAlign: 'left'}}>Collector Type</th>
      <th style={{verticalAlign: 'top', textAlign: 'left'}}>Supported Platforms</th>
      <th style={{verticalAlign: 'top', textAlign: 'left'}}>Supported sources</th>
      <th style={{verticalAlign: 'top', textAlign: 'left'}}>Ideal Use Cases</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style={{verticalAlign: 'top', textAlign: 'left'}}>Installed collector</td>
      <td style={{verticalAlign: 'top'}}>Linux, MacOS, Kubernetes, Windows</td>
      <td style={{verticalAlign: 'top'}}>
        <ul>
          <li>Local/Remote File</li>
          <li>Syslog</li>
          <li>Host/Process Metrics</li>
          <li>Transaction Tracing</li>
          <li>Windows Log Event</li>
          <li>Windows Active Directory source</li>
          <li>Windows Performance Counters Receiver</li>
          <li>Script sources/Actions</li>
          <li>Docker Stats / Logs</li>   
        </ul>
      </td>
      <td style={{verticalAlign: 'top'}}>
        <ul>
          <li>Remote upgrades</li>
          <li>CPU targets</li>
        </ul>
      </td>
    </tr>
    <tr>
      <td style={{verticalAlign: 'top', textAlign: 'left'}}>OpenTelemetry Collector</td>
      <td style={{verticalAlign: 'top'}}>Linux, MacOS, Kubernetes, Windows</td>
      <td style={{verticalAlign: 'top'}}>
        <ul>
          <li>Local File</li>
          <li>Syslog</li>
          <li>Host/Process Metrics</li>
          <li>OTLP(OpenTelemtry Protocol) Receiver</li>
          <li>Transaction Tracing</li>
          <li>Windows Log Event Receiver</li>
          <li>Windows Performance Counters Receiver</li>
          <li>Docker Stats / Logs</li>
          <li>Kafka</li>
          <li>MongoDB</li>
          <li>Journald</li>
          <li>Kubernetes</li>
          <li>And more than 60 additional way to collect logs, metrics, and traces</li>
        </ul>
      </td>
      <td style={{verticalAlign: 'top'}}>
        <ul>
          <li>Unify collection to Single software for logs, metrics, and traces </li>
          <li>Scale issues with FluentD on Kubernetes Collection</li>
          <li>Custom data filtering and transform capabilities</li>
          <li>Using Chef, Puppet, or Ansible to manage collectors</li>
          <li>Remote management for collection configuration</li>
          <li>Ingest Budgets</li>
          <li>Collector Management API (CRUD operations)</li>
          <li>Package manager support (yum, apt-get) for installation and upgrades</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

### Hosted collectors

**Hosted collectors** reside in the Cloud allowing for seamless collection from Amazon Web Services, Google, Microsoft, and many other Cloud services.

Unlike installed collectors, [hosted collectors](/docs/send-data/hosted-collectors/) do not require installation or activation, nor do hosted collectors have physical requirements since they're hosted by Sumo Logic in AWS.

Because there are no performance issues to consider, you can configure as many sources as you'd like, up to 1,000, for a single hosted collector. Consider setting up more than one hosted collector if you'd like to tag different data types with different metadata.

See how to [configure a hosted collector](/docs/send-data/hosted-collectors/configure-hosted-collector) and all of the available [sources supported on hosted collectors](/docs/send-data/hosted-collectors/).

#### Logging levels

The more sensitive the logging level settings are for your applications and devices, the more logs will be sent to the Sumo Logic Cloud. To maximize the value of your log collection and analysis, set the logging level as high as you can without negatively impacting the CPU utilization of the machine where the collector is running. The more searchable data you collect, the more information you have for forensic analysis and troubleshooting.

If you have additional questions, a [Sumo Logic sales representative](https://www.sumologic.com/contact-us) can help determine specific recommendations for your installation.


### Compare installed and hosted collectors

Depending on the method you'd like to collect logs, and the types of logs you'd like to collect, Sumo Logic has two types of collectors you can choose from. Learn how to choose your collector that's right for your environment through our video, "Choosing Your Collector Type".

:::training Micro Lesson

<Iframe url="https://fast.wistia.net/embed/iframe/iac5fqlnk4?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Choosing Your Collector Type Video"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

The following table shows the major differences between them.

| Installed Collector | Hosted Collector |
|:--|:--|
| <ul><li>Installed on a system within your deployment locally or remotely.</li><li>Sources collect data available in your deployment.</li><li>Troubleshooting is based on collector logs.</li><li>Supports using Local Configuration File Management so you can use JSON files to configure sources.</li></ul> | <ul><li>Hosted by Sumo Logic. Agentless: no software to install or activate on a system in your deployment.</li><li>Hosts sources to collect seamlessly from AWS, Google, and Microsoft products.</li><li>Can receive logs and metrics uploaded via a URL.</li></ul> |


## Sumo Logic sources

<img src={useBaseUrl('img/icons/operations/collect.png')} alt="Collect icon" width="75"/>

Sources are the environments that Sumo Logic collectors connect to collect data from your site. Each source is configured to collect files in a specific way, depending on the type of collector you're using.

 * [Sources for installed collectors](/docs/send-data/installed-collectors/sources) are configured on installed collectors.
 * [Sources for hosted collectors](/docs/send-data/hosted-collectors/) are hosted along with the collector in Amazon Web Services (AWS), Microsoft, or other hosting services.

When registering a collector, you also have the option of [configuring the collector using a source JSON](/docs/send-data/use-json-configure-sources) file.

:::note
The maximum number of sources allowed on a collector is 1,000.
:::

:::training Micro Lesson

<Iframe url="https://fast.wistia.net/embed/iframe/tzmrnrx0cf?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Adding a Source Video"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

### Allowlisting Sources that collect from AWS 

If you're configuring a source that collects from Amazon Web Services (AWS), you may need to allowlist AWS IP addresses. AWS makes current IP address ranges available in JSON format. Amazon advises that this file changes several times a week.

In particular, you'll need to allowlist the IP address associated with your Sumo Logic endpoint.  For example, if your deployment is in the U.S., you'll need to allowlist the us-east region IP addresses.  See Sumo Logic Endpoints and Firewall Security for information on determining your endpoint.

For details on how the file is updated, its use, its syntax, and to download the JSON file, refer to the [AWS documentation](https://docs.aws.amazon.com/general/latest/gr/aws-ip-ranges.html)
