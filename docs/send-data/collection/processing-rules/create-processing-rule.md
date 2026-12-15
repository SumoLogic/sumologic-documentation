---
id: create-processing-rule
title: Create a Processing Rule
description: Use processing rules to filter and forward data sent from a source to Sumo Logic.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This document describes how to create a processing rule.

You can add a processing rule to an existing source or create one when you configure a new source.

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Click **Edit** next to a source. When configuring your new or existing source, click the **\+ Add Filter** or **\+ Add** **Action** text in the **Processing Rules** section.
   * A filter is either an allowlist or denylist rule.
   * An action is either a hash or mask rule.<br/><img src={useBaseUrl('img/collector/processing-rules/create-a-processing-rule/processing-rules.png')} alt="Processing rules" style={{border: '1px solid gray'}} width="300" />
1. Once clicked, the configuration options are displayed.<br/><img src={useBaseUrl('img/collector/processing-rules/create-a-processing-rule/generic_processing_rules_UI_with_added_options.png')} alt="Generic processing rules UI with added options" style={{border: '1px solid gray'}} width="400" />
1. Give a meaningful **Name** to your rule. Names can be up to 32 characters long.
1. Choose the **Type** of processing rule you'd like to create:
    * Filters have the option to:
        * [Exclude messages that match](include-and-exclude-rules.md). Remove messages that you do not want to send to Sumo Logic at all, think of it as a "denylist" filter. These messages are skipped after reaching the source and are not uploaded to Sumo Logic.
        * [Include messages that match](include-and-exclude-rules.md). Send only the data you'd like in your Sumo Logic account, think of it as an "allowlist" filter). This type of filter can be useful when the list of log data you want to send to Sumo Logic is easier to filter than setting up exclude filters for all of the types of messages you'd like to exclude, for example, if you only want to include only messages coming from a firewall.
    * Actions have the option to:
        * [Hash messages that match](hash-rules.md). Replace a message with a unique, randomly-generated code to protect sensitive or proprietary information. You may want to hash unique identifiers, such as credit card numbers or user names. By hashing this type of data, you can still track it, even though it is fully hidden.
        * [Mask messages that match](mask-rules.md). Replace an expression with a mask string that you can customize—another option to protect data, such as passwords, that you would not normally track.
1. For **Filter**, type a regular expression that defines the messages you want to filter. The rule needs to match the whole message.
    For multiline log messages, to get the lines before and after the line containing your text, wrap the segment with **(?s).\*** such as: **(?s).\*matching text(?s).\***
     :::note
     Your regex needs to be [RE2 compliant](https://github.com/google/re2/wiki/Syntax).
     :::
1. To remove a filter or action, click the trash can icon.<br/><img src={useBaseUrl('img/collector/processing-rules/create-a-processing-rule/trashcan-icon.png')} alt="processing rule trash can icon" style={{border: '1px solid gray'}} width="400" />
1. When you are finished adding all the rules you need, click **Submit**.
