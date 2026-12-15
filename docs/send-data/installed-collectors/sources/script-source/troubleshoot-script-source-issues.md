---
id: troubleshoot-script-source-issues
title: Troubleshoot Script Source Issues
description: Use these tips to help resolve collection issues with Script Sources.
---



This document covers common issues with Script sources not ingesting log data. If you're having an issue creating a Script source see the [preparation and configuration steps](/docs/send-data/installed-collectors/sources/script-source) for guidance.

To check the status of a Script source, you can look at the **Manage Data > Collection** tab of Sumo Logic. If you need more information about the reason a Script source is not generating log data, you can look at the collector's logs to help identify what needs to change.

## Checking the collectors tab to verify a source's operation

The simplest way to confirm that a source is online, connected to Sumo Logic, and is collecting data is to check the status of the source in the Collectors tab. Note that if the source has been configured to run a script once daily and that time has not yet occurred the source will not yet be online.

To view source status in the Collectors tab:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Scroll to the name of the collector hosting the Script source.
1. Check to see the icon next to the source. A green icon indicates that the source is connected to Sumo Logic and that it's generating/collecting log data. A red icon that the source is either not connected to Sumo Logic, or that there is an issue with the script that is preventing data from being collected.

## Checking a Collector's Logs to Understand Script Failures

Installed collectors store log events in its installation directory under the `/logs` directory. These logs are useful when troubleshooting script-related failures.

## Messages related to scripts

Where a script is not executable or has failed, or does not exist, you'll find messages similar to:

`Working dir %s does not exist`

where `%s` is the working directory specified in Sumo Logic.

`Error in executing script: %s`

where `%s` is the script.

## Messages related to CRON expression errors

If a CRON expression is invalid a message with information about the issue will be logged.

## Messages related to timeout errors

`Script '%s' failed to start or finish within timeout`
