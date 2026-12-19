---
id: script-action
title: Script Action
description: A Script Action receives data uploads that are triggered by a scheduled search.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

:::info Required permissions
You'll need the [View Collectors role capability](/docs/manage/users-roles/roles/role-capabilities) to set a Script Action alert.
:::

A Script Action passes the results of a scheduled search to a script or program that runs on a machine with a Sumo Logic installed collector. The results are temporarily saved to the filesystem in JSON format at:

```json
<sumologic_collector_installation_path>/<collector_id>-
<MM>-<dd>-<HH>-<mm>-<ss>-<sequence_id>
```

This fully-qualified path is passed as the first parameter to the script or program you configure in the Script Action. Anything printed to STDOUT will be collected and searchable.

:::note
The collector executes the script as the user running the collector process.
:::

<img src={useBaseUrl('img/send-data/script_action_flow_diagram_white.png')} alt="Script_action_flow_diagram_white" width="600" />

## Step 1. Enable script actions on the collector

Collectors using version 19.245-4 and later do not allow Script Actions to run by default. To allow Script Actions you need to set the collector parameter `enableActionSource` in [user.properties](/docs/send-data/installed-collectors/collector-installation-reference/user-properties.md) to true and restart the collector.

## Step 2. Create script

Create the script and save it to a folder on the host with the installed collector where you will set up the Script Action. Then set the shell script as an executable file:

`chmod +x <nameOfFile>.sh`

## Step 3. Set up script action

You can set up a Script Action using the Sumo Logic web app, described in [Option A](#option-a-set-up-script-action-using-ui) below, or by specifying it in a JSON file, described in [Option B](#option-b-set-up-script-action-in-json-file).

### Option A. Set up script action using UI

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Find the name of the installed collector to which want to add the script action and select **Add > Add Script Action**.
1. **Name.** Enter a name to display for the Script Action.
1. **Description**. Optional.
1. **Specify a timeout for your command**. You can optionally set a timeout for script execution. Setting a timeout ensures that a script is killed, making sure that resources are not fully consumed. If you set a timeout, make sure to select a generous amount of time to make sure that the script has enough time to finish running.
1. **Command.** Choose the type of command you're going to use.<br/><img src={useBaseUrl('img/send-data/script-action-commands.png')} alt="Script action commands" style={{border: '1px solid gray'}} width="400" />
1. **Script.** Enter the path to the script. Do not enter the contents of the script. (When the collector executes the script, it will pass the full path to a file containing the search results that triggered the Script Action as the first and only parameter.)
1. **Working Directory.** Specify a directory if you need your Script Action to execute in a different directory than the collector installation directory.
1. Click **Save**.

### Option B. Set up script action in JSON file

To define a Script Action in a JSON file, define the following options:

* `name.`  Name of the action.
* `automaticDateParsing`. Set to `false`.
* `commands.` Type of command. See the previous section for examples.
* `file.` Path to the script.
* `workingDir.` Directory in which you want to run the script.
* `timeout.` Timeout for script execution, in milliseconds.
* `sourceType.` Set to "alert"

Example JSON:

```json
{  
"api.version":"v1",  
"source":{    
   "name":"testIngScriptAction",
   "automaticDateParsing":false,
   "commands":["/bin/bash"],    
   "file":"/var/tmp/testIngScriptAction.sh",    
   "workingDir":"/var/tmp",    
   "timeout":180000,    
   "sourceType":"Alert"  
}}
```

For more information about configuring sources in JSON files, see [Use JSON to Configure Sources](/docs/send-data/use-json-configure-sources).

## Step 4. Set up a Scheduled Search

After the Script Action has been added to your collector, you can create a scheduled search. The search name will appear in the output file, along with the query.

The first time the Scheduled Search executes, output files will begin to be generated.

1. Save a search. 
1. Click **Schedule this search**. <br/><img src={useBaseUrl('img/send-data/sched-search.png')} alt="Click Schedule this search" style={{border: '1px solid gray'}} width="500" />
1. For all configuration options, see [Schedule a Search](/docs/alerts/scheduled-searches/schedule-search). 
1. **Alert Type**. Select **Script Action**.
1. **Script Action**. Select the name of the Script Action (displayed with its collector's name) from the menu.
1. Click **Save**.

## Example

This example shows how to set up a script and configure a Script Action.

1. Create a shell script `countNumberOfWarnings.sh`, with the following contents:

    ```
    #!/bin/bash
    num=`grep -oi  "WARN" "$1" | wc -l`
    echo "The number of \"WARN\" in the scheduled search result is $num"
    ```

    This script reads the output file of the scheduled search, counts the number of the appearances of keyword “WARN”, and then prints out the resulting number. For example, if the keyword “WARN” appears 10 times in the scheduled search results, the script prints the following: `The number of "WARN" in the scheduled search result is 10.`

1. Set the shell script as an executable file:

    ```bash
    chmod +x countNumberOfWarnings.sh
    ```

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Find the name of the installed collector to which you want to add the script action and select **Add > Add Script Action**.  
1. Configure the Script Action as described in [Step 3](#step-3-set-up-script-action) above.
1. Define a search and click **Save As**. 
1. Click **Schedule this search**, and complete the search configuration. Select "Script Action" as the **Alert Type** and select the script that you created. Click **Save**.

The collector creates an `alerts` directory in its installation directory to store the results of the search, as in this example:

<img src={useBaseUrl('img/send-data/script_action_example6.png')} alt="Alerts directory" style={{border: '1px solid gray'}} width="600" />

When the collector gets the result of the Scheduled Search, it runs the script. The output of the script is collected by the Script Action, and you can run a query to get the results.

For this example, the collector runs the following system command:

```bash
/bin/sh /Users/yluo/Development/sumo/collector/countNumberOfWarnings.sh /Users/yluo/Development/sumo/collector/alerts/000000000ABA1879-02-19-12-08-19-5.txt
```

where

```
/Users/yluo/Development/sumo/collector/countNumberOfWarnings.sh
```

is the shell script defined earlier for processing the data, and

```
/Users/yluo/Development/sumo/collector/alerts/000000000ABA1879-02-19-12-08-19-5.txt
```

is the output file of the Scheduled Search.

If you run the following query:

```sumo
_source=ScriptAction_Shell_Script
```

where

```
ScriptAction_Shell_Script
```

is the name of the script action, the output of the script is displayed.

## About the search results file

The Sumo Logic file is the result of a scheduled search written in JSON format. It includes the results of the scheduled search, as well as information about the time range of the search. The files are stored in the collector installation directory. Every three hours the files are purged.

A maximum of 5MB or 1,000 messages are included in the file, except for real time non-aggregate queries which return up to 100 messages. Each message in the search results is marked with the collector's metadata and a timestamp. At the end of each file you'll find information about the scheduled search:

<img src={useBaseUrl('img/send-data/Alert_Source_Sumo_MIB_no_total.png')} alt="Search results file" style={{border: '1px solid gray'}} width="800" />

* A - End time of scheduled search (Unix timestamp)
* B - Beginning time of the scheduled search.
* C - User account that ran the search.
* D - Name of the scheduled search (reflects the name saved with the search; can be modified).
* E - Query of the scheduled search.
* F - URL of the search.
* G - Search session's unique identifier.
