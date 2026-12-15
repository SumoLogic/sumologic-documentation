---
id: configuration
title: Configure an Installed Collector
description: Learn how to install and configure an Installed Collector to gather data to send to Sumo Logic, and read about deployment options and volume limitations.
---

import Iframe from 'react-iframe';

An Sumo Logic installed collector is a Java agent that receives logs and metrics from its sources and then encrypts, compresses, and sends the data to the Sumo Logic service.

As the name implies, an installed collector is installed in your environment, as opposed to a Sumo Logic hosted collector, which resides on the Sumo Logic service. After installing a collector, you add sources, to which the collector connects to obtain data to send to the Sumo Logic service. 

A Sumo Logic source is an object configured for a specific collector that sends data to Sumo Logic. There are a number of source types that work with installed collectors. For a list of all sources supported by installed collectors, see [Sources for Installed Collectors](/docs/send-data/installed-collectors/sources).

See [Choosing a Sumo Logic Collector and Source](/docs/send-data/choose-collector-source) for guidance on when to use a single or multiple installed collectors.

:::note
The maximum number of collectors allowed per organization is 10,000.
:::

import TerraformLink from '../../reuse/terraform-link.md';

:::tip
You can use Terraform to provide an install collector with the [`sumologic_collector`](https://registry.terraform.io/providers/SumoLogic/sumologic/latest/docs/resources/installed_collector) resource.

<TerraformLink/>
:::

:::training Micro Lesson

<Iframe url="https://fast.wistia.net/embed/iframe/22427pvuhh?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Installed Collector Overview Video"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

## CPU usage guidelines

:::info system requirements
For details on supported operating systems and hardware restrictions, see [Installed Collector Requirements](/docs/get-started/system-requirements/#installed-collector-requirements).
:::

An installed collector will use all CPU processing resources available on a machine to collect your data. We have benchmarked CPU performance based on the number of [Local File Sources](/docs/send-data/installed-collectors/sources/local-file-source) running on an installed collector and the size of log messages ingested. The default allocated memory of 128MB of Java heap space was used.

:::tip
The collector can try to keep CPU usage at a targeted percentage when using Local and Remote File sources.
:::

Use the following observations to guide you when designing your deployment. The following data was generated from a collector on an Amazon EC2 m4.large [instance type](https://aws.amazon.com/ec2/instance-types/) with 2 virtual CPUs and 8 GiB of memory.

### Size of messages

An installed collector performs better when collecting larger sized log messages. For example, at 5% CPU usage 10KB of logs can be ingested at 100 logs per second (**1,000 KB/sec**). Whereas, 1KB of logs can be ingested at 500 logs per second (**500 KB/sec**).

**Events Per Second (EPS) achieved by message size and CPU usage:**

The columns are the Average CPU and Average Message Size.

| Average CPU |  100 B |  512 B |   1 KB |   5 KB |   10 KB |
|:--|:--|:--|:--|:--|:--|
| **5%** | 1,500 | 900 | 500 | 150 | 100 |
| **10%** | 3,800 | 2,000 | 1,500 | 400 | 200 |
| **20%** | > 7,500 | 3,900 | 2,000 | 750 | 450 |
| **50%** | 23,000 | 9,800 | 6,000 | 1,800 | 900 |
| **90%** | > 35,000 | 17,000 | 11,000 | 3,300 | 1,700 |

### Number of sources

Generally, as the number of sources increases, the number of threads also increases. The collector will use three threads per available CPU by default, you can [increase the max threads](/docs/send-data/collector-faq#increase-max-threads-for-collector) if needed.

**1,000 events per second with 1 KB message size:**

| Number of Local File Sources  | Ubuntu Process CPU Usage | Windows Process CPU Usage |
|:--|:--|:--|
| 1 | 5% | 3.5% |
| 2 | 7.5% | 5% |
| 4 | 15% | 12.5% |
| 8 | 30% | 25% |
| 16 | 70% | 50% |
| 32 | 90% | 100% |

**5,000 events per second with 1 KB message size:**

| Number of Local File Sources | Ubuntu Process CPU Usage | Windows Process CPU Usage |
|:--|:--|:--|
| 1 | 20% | 17.5% |
| 2 | 40% | 35% |
| 4 | 90% | 65% |
| 8 |   | 90% |

**10,000 events per second with 1 KB message size:**

| Number of Local File Sources | Ubuntu & Windows Process CPU Usage |
|:--|:--|
| 1 | 40% |
| 2 | 82.5% |
| 4 | 90% |

## About collector and source installation and configuration

This section is an overview of the multiple methods Sumo Logic provides for installing and configuring collectors and sources.

### Collector installation and configuration

Sumo Logic provides multiple methods for installing a collector:

* UI installers. You provide configuration settings during the installation dialog. The installer writes these settings to `user.properties` in the collector’s `/config` directory. 
* Command-line installer. You supply configuration settings on the command line, or using a varfile. the installer writes these settings to `user.properties` in the collector’s  `/config` directory.   
* RPM, for Linux. You supply configuration settings in a `user.properties` file that you create.
* Binary package, for Linux. The binary package can also be used on MacOS.

For details on collector installation, see [Install a Collector on Linux](linux.md), [Install a Collector on MacOS](macos.md), and [Install a Collector on Windows](windows.md).

After a collector is up and running, you can change some installed collector configuration settings by editing `user.properties` and restarting the collector. For more information, see [user.properties parameters](collector-installation-reference/user-properties.md).

A few installed collector behaviors, such as caching, are configured in the `collector.properties` file in the collector’s `config` directory.  

You can update the configuration of an installed collector using the Collector Management API. For more information, see [Collector API Methods and Examples](/docs/api/collector-management/collector-api-methods-examples).

:::note
Any collector that has been inactive for 12 months or longer will be automatically deleted. To reuse the same collector, you need to uninstall any remaining services and perform a fresh installation.
:::

### Source configuration

You can set up as many as 1,000 sources on a given collector. A source should be configured to collect similar data types. For example, you might set up three Local File sources to collect router activity logs from three locations, and another Local File source to collect logs from a web application.

Each source is tagged with its own metadata, as described in [Metadata Naming Conventions](/docs/send-data/reference-information/metadata-naming-conventions.md). The more sources you set up, the easier it is to isolate one of the sources in a search since each source can be identified by its metadata.

When you configure sources that read from log files, you specify a path expression that defines what files to scan. You can optionally configure a denylist of files to exclude from collection.  

You can create sources using the Sumo Logic web app at any time after collector installation. For source-specific instructions, see the topics below [Sources for Installed Collectors](/docs/send-data/installed-collectors/sources).

Alternatively, you can define sources for an installed collector in a UTF-8 encoded JSON file, in which case you need to provide the file when starting the collector for the first time. For more information, see [Use JSON to Configure Sources](/docs/send-data/use-json-configure-sources). Note that if you provide the sources configuration in a JSON file, you can no longer manage the sources through the Sumo Logic web app or the Collector Management API.

## Installed collectors and sources in action

This section is an overview of how installed collectors and their sources operate.

### Installed collector startup

When you start up an installed collector for the first time it registers with Sumo Logic and creates any sources that you have defined in a UTF-8 encoded JSON source configuration file.

When the collector tries to register with Sumo Logic it first sends the request to the US1 deployment. If your organization is in another deployment Sumo Logic will redirect the collector to your deployment URL based on the authentication credential's deployment. You can define the deployment URL in the collector's [user.properties](collector-installation-reference/user-properties.md) file with the `url` parameter.

### Sources scan source data

Sources scan their target directory or data structure periodically. A Local File source scans target directories every two seconds. For Windows Performance Monitor sources and Script sources, you configure the scan interval when you define the source.

For support purposes, an installed collector automatically collects its version, uptime, OS version, OS architecture, Java version, and JVM instance ID. Installed collectors running on AWS also collect instance type, instance ID, and instance region.

### How an installed collector sends data to the Sumo Logic service

An installed collector starts sending data to the Sumo Logic service as soon as it is available from the sources configured on the collector. Before sending the data, a collector compresses (by a factor of 10x) and encrypts the data. A Collector sends data to the Sumo Logic service over HTTPS.

#### Fingerprint

To keep track of what it has already sent to the Sumo Logic service, the collector tracks a file by its fingerprint (the first 2048 bytes of the file) and by a read pointer that indicates the last line read by the collector. This fingerprint is then compared to a list of known fingerprints from that source. If the fingerprint does not match one in the known list we start reading that file's content from the beginning and send it to Sumo Logic. If a matching fingerprint is found in the list we start reading from the last known byte mark of that file. The collector updates this information approximately every second. A file's fingerprint is retained for some period of time after file deletion, otherwise it is removed.

An issue that could arise is seeing duplicated log messages for a log file that is written to slowly. When a file is slowly written and the first messages in the file are not larger than 2kb the fingerprint for the source file can be overwritten with each log line, up to the point those first lines add up to 2kb.

Another possible issue is seeing the collector not ingesting from a file where the first 2kb of the files match another file previously Collected due to fingerprint matching. In this case, the collector believes it has already read from the file and could wait at the last known line collected before we see collection begin again at that point.

To resolve these issues, you can adjust the fingerprint size to match your needs. 
1. Stop the current collector service/process.
1. Locate the following collector configuration file, **`/<sumo_install_dir>/config/collector.properties`**.
1. Add the following parameter to change the default fingerprint size  for all sources on the collector. The number represents bytes: **`collector.wildcard.fpSize=2048`**.
1. Restart the collector process/service.

### Throttling, caching, and flushing

Ordinarily, a collector sends data to the Sumo Logic service as fast as its connection allows. Under some circumstances, the Sumo Logic service may instruct a collector to throttle itself or slow the rate at which it is sending data to the service. 

To determine whether throttling is required, Sumo Logic measures the amount of data already committed to uploading against the number of previous requests and available resources (quota) in an account. In other words, Sumo Logic compares the current ingestion with the rate of ingest using a per minute rate that can be derived from the contracted daily GB/day rate.

The Sumo Logic service tells the collector it can speed up when throttling is no longer necessary.

For more information, see [Manage Ingestion](/docs/manage/ingestion-volume/log-ingestion). 

#### Caching

Installed collectors cache outbound data when throttled or paused or if the connection to the Sumo Logic service is lost. Data is cached first in memory and then on disk. By default, a collector supports caching the following amounts:

Up to 4GB total disk space, including:

* Up to 3GB for log data
* Up to 1GB for metric data

You can raise or lower the disk limits for collector caching. For more information, see [Configure Limits for Collector Caching](/docs/send-data/collector-faq/#configure-limits-for-collector-caching).

#### Flushing mode

Unlike the fixed size cache, which evicts old data to make room for new data, flushing mode stops collection of new data and focuses only on sending existing data (flushing the cache).

A Collector enters flushing mode when less than 10% of free disk space remains on the disk where the collector is installed. For more information, see [Flushing Mode](/docs/send-data/collector-faq#flushing-mode).

## Collector monitoring and logging

An installed collector sends a heartbeat to the Sumo Logic service every 15 seconds. If the Sumo Logic service does not receive a heartbeat for 30 minutes, it considers the collector to be offline, and shows its health status as red in the **Collection** page of the Sumo Logic web app. The heartbeat is linked to the [`alive` parameter](/docs/send-data/use-json-configure-sources)in the JSON object. If an installed collector
appears offline try restarting the service and [testing connectivity](collector-installation-reference/test-connectivity-sumo-collectors.md).

The collector uses the log4j2 framework. You can tailor log rotation behavior for `collector.log` by editing the `log4j2.xml` file in the collector’s `/config` directory. For more information, see [Log Rotation Settings](/docs/send-data/collection/collector-logs#log-rotation-settings).
