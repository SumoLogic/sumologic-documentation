---
id: azure-analysis-services
title: Azure Analysis Services
description: Learn about the Sumo Logic collection process for the Azure Analysis Services service.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import MetricsSource from '../../reuse/metrics-source.md';

<img src={useBaseUrl('img/integrations/microsoft-azure/azure-analysis-services.png')} alt="Azure Analysis Services icon" width="50"/>

[Azure Analysis Services](https://learn.microsoft.com/en-us/azure/analysis-services/analysis-services-overview) is a fully managed platform as a service (PaaS) that provides enterprise-grade data models in the cloud. This integration monitors server performance and tracks server events like start, stop, pause, restart, and delete.

## Log and metric types

For Azure Analysis Services, you can collect the following logs and metrics:

* [Engine logs](https://learn.microsoft.com/en-us/azure/analysis-services/analysis-services-logging#engine)
* [Service logs](https://learn.microsoft.com/en-us/azure/analysis-services/analysis-services-logging#service)
* **Server Metrics**. These metrics are available in [Microsoft.AnalysisServices/servers](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/supported-metrics/microsoft-analysisservices-servers-metrics) namespace. For more information on supported metrics, refer to the [Azure documentation](https://learn.microsoft.com/en-us/azure/analysis-services/analysis-services-monitor#server-metrics).

## Setup

### Configure collector

Create a [hosted collector](/docs/send-data/hosted-collectors/configure-hosted-collector/) if not already configured. Make sure you create the required sources in this collector.

### Configure logs collection

Azure service sends monitoring data to Azure Monitor, which can then [stream data to Eventhub](https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/stream-monitoring-data-event-hubs). Sumo Logic supports collecting logs from [Azure Monitor](https://docs.microsoft.com/en-us/azure/monitoring-and-diagnostics/monitoring-get-started) using our [Azure Event Hubs source](/docs/send-data/collect-from-other-data-sources/azure-monitoring/ms-azure-event-hubs-source/).

You need to explicitly enable diagnostic settings for each Azure Analysis Services server you want to monitor. You can forward logs to the same event hub provided they satisfy the limitations and permissions as described in [Destination limitations](https://learn.microsoft.com/en-us/azure/azure-monitor/essentials/diagnostic-settings?tabs=portal#destination-limitations).

When you configure the event hubs source, plan your source category to ease the querying process. A hierarchical approach allows you to make use of wildcards. For example: `Azure/AnalysisServices/Logs`.

In this section, you will configure a pipeline for shipping diagnostic logs from Azure Monitor to an Event Hub.

1. To set up the Azure Event Hubs source in Sumo Logic, refer to [Azure Event Hubs Source for Logs](/docs/send-data/collect-from-other-data-sources/azure-monitoring/ms-azure-event-hubs-source/).
2. To create the Diagnostic settings in Azure portal, refer to the [Azure documentation](https://learn.microsoft.com/en-us/azure/analysis-services/analysis-services-logging#setup-diagnostics-logging). Perform the steps below for each Azure Analysis Services server that you want to monitor.
   1. Choose `Stream to an event hub` as the destination.
   1. Select `Engine` and `Service`.
   1. Use the Event hub namespace and Event hub name configured in previous step in destination details section. You can use the default policy `RootManageSharedAccessKey` as the policy name.

### Configure metrics collection

When you configure the Azure Metrics Source, plan your source category to ease the querying process. A hierarchical approach allows you to make use of wildcards. For example: `Azure/AnalysisServices/Metrics`.

<MetricsSource/>

## Troubleshooting

### Metrics collection via Azure metrics source

To troubleshoot metrics collection via Azure Metrics Source, follow the instructions in [Troubleshooting Azure Metrics Source](/docs/send-data/hosted-collectors/microsoft-source/azure-metrics-source/#troubleshooting).
