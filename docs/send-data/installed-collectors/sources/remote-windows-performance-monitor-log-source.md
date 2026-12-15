---
id: remote-windows-performance-monitor-log-source
title: Remote Windows Performance Monitor Log Source
description: Set up a Remote Windows Performance Monitor Log Source to collect remote performance data from Windows Performance Monitor.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

:::important
This Source is no longer supported or available with collector version 19.361-8.
:::

Set up a Remote Windows Performance Monitor Log source to collect remote performance data you would normally see in the Windows Performance Monitor. Before collecting Windows performance data from a remote machine, you'll need to configure a few settings.

A Windows Performance Monitor Log source collects the unique formats of Windows Events using the WMI (Windows Management Instrumentation) interface. You can configure a Windows Performance Monitor Log source to collect from multiple remote machines by designating a comma-separated list of remote host names.

## Prerequisites

To collect remote Performance Monitor logs, you first need to configure a domain user and adjust firewall and RPC settings. See [Preconfiguring a Machine to Collect Remote Windows Performance Monitoring Logs](preconfigure-machine-collect-remote-windows-performance-monitoring-logs.md) for more information.

## Create a remote Windows Performance Monitor Log source

To configure a remote Windows Performance Monitor Log source:

1. Complete the prerequisites to collecting remote events.
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Find the name of the Sumo Logic installed collector to which you'd like to add a source. Click **Add** and then choose **Add Source** from the pop-up menu.
1. Click **Windows Performance**. 
1. Choose **Remote** for the **Type of Windows Performance Source**. 
1. Set the following:

   * **Name.** Type the name to display for this source from within Sumo Logic.
   * **Description** is optional.
   * **Windows host(s).** Enter one or more hostnames for the Windows machines from which you want to collect Windows Performance Monitor data. If you'd like to collect from more than one remote host, separate the hostnames with a comma. (If you enter more than one hostname, each host needs to have the same domain user. See [Preconfiguring a Machine to Collect Remote Windows Performance Monitoring Logs](preconfigure-machine-collect-remote-windows-performance-monitoring-logs.md) for more information.) The hostname can be a maximum of 128 characters.
   * **Frequency.** Depending on your Windows system and its needs, select a frequency to run the selected queries. If your Windows system is relatively stable, a frequency of 15m should be appropriate. (Selecting a frequency of 1m could flood your system with logs and create an undesirable outcome.)
   * **Source Category.** Enter a string used to tag the output collected from this source with searchable metadata. For example, typing web_apps tags all the logs from this in the sourceCategory field. For more information, see [Metadata Naming Conventions](/docs/send-data/reference-information/metadata-naming-conventions.md).
   * **Fields.** Click the **+Add Field** link to define the fields you want to associate, each field needs a name (key) and value.

      * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
      * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.

   * **Windows Domain.** Type the name of the Windows Domain, the Username for this host, and the Password.
1. **Perfmon Queries.** Select from the provided default Perfmon Queries, or create your own custom query.<br/><img src={useBaseUrl('img/send-data/windows-performance-source.png')} alt="Windows performance source" style={{border: '1px solid gray'}} width="600" />
    * Click the query's checkbox to select it.
    * To add a custom query, click **Add Query**, enter a name and the query. Then click **Add**.
1. **Processing Rules** (Optional). To add processing rules for the new source, click **Add Rule**. Enter a name, a filter, and select the type. Then click **Apply**.
1. When you are finished configuring the source, click **Save**.

You can return to this dialog and edit the settings for the source at any time.
