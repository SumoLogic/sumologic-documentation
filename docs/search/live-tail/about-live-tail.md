---
id: about-live-tail
title: About Live Tail
description: Sumo Logic Live Tail lets you see a real-time live feed of log events for development and troubleshooting.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Use Live Tail to see a real-time feed of log events associated with a source or collector. These live feeds can help you with development and troubleshooting.

Live Tail mimics the output of the command-line command `tail -f` with a solid black background and easy-to-read white text. You can see all log messages as they come in, with low latency, but they are not sorted as they are with Search.

You can tail logs ingested from sources configured on installed collectors and from HTTP and cloud syslog sources on hosted collectors.

:::note
Data ingested from Amazon S3 cannot be tailed because of restrictions from Amazon.
:::

You can use the following metadata fields in a Live Tail session:

* `_sourceHost`
* `_sourceCategory`
* `_sourceName`
* `_source`
* `_collector`

Role-based access control permissions apply to all Live Tail queries.

The following image shows a Live Tail session for `_sourceCategory=Apache/Access`:

<img src={useBaseUrl('img/search/livetail/About-Live-Tail/LiveTail.png')} alt="Live tail" style={{border: '1px solid gray'}} width="800" />

Live Tail features include [multiple](multiple-live-tails.md) Live Tail sessions, opening your Live Tail session in a [new "pop-out" window](multiple-live-tails.md), [highlighting](live-tail-highlighting.md) up to eight keywords to make searching easier, and changing the [preferences](live-tail-preferences.md) of your Live Tail display, including line spacing, message text size, and message color. 

There is also a [Live Tail Command Line Interface](live-tail-cli.md) (CLI). This is a standalone application that lets you start and use a Live Tail session from the command line.

## Limitations

* You can tail logs ingested from sources configured on installed collectors and from HTTP and cloud syslog sources on hosted collectors.
* A Live Tail session expires after one hour of inactivity to give your system the best performance possible. If your Live Tail session expires, you can restart it at any time.
* If you navigate away from the Live Tail tab, your session runs for three more minutes and then time out.
* There is a message limit of about 1000 messages per second. Keyword filters do not affect the message rate.
* There is a limit of 10 concurrent Live Tail sessions per organization.
* There is a limit of four Live Tail sessions per user.
* There is a limit of two Live Tail "pop out" windows per user.
* `_view` and `_index` are not supported in Live Tail queries.
* Wildcards are supported in keywords and at the beginning/end of metadata fields. For example:
    * Allowed: `_sourceCategory=*/apache` or `_sourceCategory=prod/*`
    * Not allowed: `_sourceCategory=prod/*/apache/`
* Search operators are not supported in filters.
* If too much data is coming in, messages can be skipped or not displayed on the screen, or there can be a lag before messages are displayed.
* If the query you are using produces too many log message results, we might end the session and present an error that prompts you to make your query more specific. This is to provide the best performance possible. If a Live Tail session has ended, you can restart it at any time.
* Metadata [fields](/docs/manage/fields) are not available in Live Tail.
* Windows Event source logs and Windows Performance source logs might not handle filters properly. Applying a filter might cause no data to appear in a Live Tail.
* If `_sourceCategory`, `_sourceHost`, or any of the built-in meta fields are changed in an FER, Live Tail does not support those changes. For example, if `_sourceCategory` is *ABC* in the raw data but is renamed to *XYZ* in an FER, Live Tail does not see it as *XYZ*. It only sees the data in its raw form, *ABC*.

## Start a Live Tail session

You can start a Live Tail session in several ways.

### New Live Tail page

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu, select **Logs > Live Tail**. You can also click the **Go To...** menu at the top of the screen and select **Live Tail**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). Go to the **Home** screen and select **Live Tail**. 
1. The **Live Tail** page opens, and the Live Tail session starts. At the prompt, enter the name of the `_sourceCategory`, `_sourceHost`, `_sourceName`, `_source`, or `_collector` of the log you want to tail, along with any filters. Use the syntax `_sourceCategory=name`. For more information, see [Filter Live Tail](filter-live-tail.md).
1. Click **Run** or press **Enter**.

The **Run** button changes to **Running**, and log messages fill the screen.

### On the Search page

1. On the **Search** page, in the search box, enter a valid query for a source category, source host, source name, source, or collector with filters, if you want. (Live Tail takes everything before the first pipe, but search operators are not supported.)
1. Click the three-dot kebab icon and click **Live Tail** from the provided options.<br/><img src={useBaseUrl('img/search/livetail/About-Live-Tail/live-tail-option.png')} alt="Live Tail option" style={{border: '1px solid gray'}} width="300" />
1. The **Live Tail** page opens, and the Live Tail session starts.

### Keyboard shortcut

1. The Live Tail [keyboard shortcut](../../get-started/keyboard-shortcuts.md) is **Alt + L**.
1. The **Live Tail** page opens, and the Live Tail session starts.

## Pause and resume Live Tail

To review details, you can pause the Live Tail using the **Pause** button, then scroll up or down using your mouse. You can also scroll up to pause. The Live Tail continues to run, but the screen no longer automatically scrolls. The **Pause** button changes to an arrow **Jump to Bottom** button. To resume automatic scrolling, click the **arrow** button, or click **Jump to Bottom** at the bottom of the screen, which jumps you to the bottom of the log messages.

**To pause Live Tail:**

1. Click the **Pause** button, or scroll up using your mouse. The **Pause** button changes to an arrow **Jump to Bottom** button. The Live Tail is still running, but automatic scrolling on your screen stops.
1. Scroll up or down using your mouse to review log message details.

Click the **Jump to Bottom** button to move to the bottom of the log messages and continue automatic scrolling.

## Change a Live Tail query

If you change the query at any time, the **Running** button changes back to **Run**. When you click **Run** or press **Enter**, it stops the previous Live Tail, and starts a new one with the new query.

## Stop Live Tail

1. Click the details icon and then choose **Stop Live Tail**.
1. The screen is cleared and the Live Tail is stopped.
