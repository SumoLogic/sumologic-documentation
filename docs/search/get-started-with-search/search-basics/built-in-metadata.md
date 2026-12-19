---
id: built-in-metadata
title: Built-in Metadata
description: Metadata tags are attached to your log messages at ingest, which is useful when you're searching log data.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import Iframe from 'react-iframe';

Sumo Logic has several metadata fields that are automatically tagged to ingested data. These metadata fields are referenced by the service in
many ways, such as the user interface when managing collection, and can be referenced in search queries.

:::training Micro Lesson

<Iframe url="https://fast.wistia.net/embed/iframe/sibzw75hsu?web_component=true&seo=true&videoFoam=false"
  width="854px"
  height="480px"
  title="Micro Lesson: Built-in Metadata Video"
  id="wistiaVideo"
  className="video-container"
  display="initial"
  position="relative"
  allow="autoplay; fullscreen"
  allowfullscreen
/>

:::

#### Built-in metadata fields

You can run queries using any of the following built-in metadata fields:

| Name | Description |
|:--|:--|
| `_collector` | The name of the collector (set when the collector was installed) that received the log message. |
| `_messageCount` | A sequence number (per source) added by the collector when the message was received. |
| `_messageTime` | The parsed timestamp by the collector from the log message in milliseconds. If the message does not have a timestamp, messageTime uses the receiptTime. |
| `_raw` | The raw log message. |
| `_receiptTime` | The time the collector received the message in milliseconds. |
| `_size` | The size of the log message in bytes. |
| `_source` | The name of the source, determined by the name you entered when you [configured the source](/docs/send-data/choose-collector-source). |
| `_sourceCategory` | The category of the source that collected the log message. This can be a maximum of 1,024 characters. |
| `_sourceHost` | The host name of the source. For local sources, the name of the source is set when you [configure the source](/docs/send-data/choose-collector-source). For remote collectors, this field uses the remote host's name. The `_sourceHost` metadata field is populated using a reverse DNS lookup. If the name cannot be resolved, `_sourceHost` is displayed as `localhost`. This can be a maximum of 128 characters. |
| `_sourceName` | The name of the log file, determined by the path you entered when you [configured the source](/docs/send-data/choose-collector-source). |
| `_format` | The pattern used for parsing the timestamp. See [Time reference](/docs/send-data/reference-information/time-reference.md) for more details. |
| `_view` | The name of the index, view, or partition. |

## Searching metadata

Searching metadata fields follows the same rules as [Keyword Search Expressions](../build-search/keyword-search-expressions.md).

To run a search using metadata fields:

1. As part of the keyword expression before the first pipe, enter the metadata field name.
1. Add an equals sign (`=`).
1. Add the metadata value you want to search against. A few tips:

    * Add wildcards at the front and back of any partial term or string to capture the most results.
    * If your metadata value contains spaces wrap it in quotes.
    * Quotes and wildcards cannot be used together.
    * Metadata tags are case-insensitive when searching.

This table shows some examples and a description of each metadata type.

| Example | Description |
|:--|:--|
| `_collector=Mac_server`<br/>`_collector=AWS_1*` | Returns results from the named collector only. Entered when a collector is installed and activated. |
| `_source=main_web_app`<br/>`_source=*syslog*` | Returns results from the named source only. Entered when a source is configured. |
| `_sourceCategory=*apache*`<br/>`_sourceCategory="Security Logs"` | Returns results from one or more sources depending on whether the tag was applied to a single source or a series of sources. Entered when a source is configured.  |
| `_sourceHost=hostname`<br/>`_sourceHost=*RAS*` | Usually returns results from one source, unless a value is entered at the collector level for a collector with more than one source.<br/><br/>If the field is left blank when a source is configured, the value for source host is taken from the host system value. A custom value can be entered in the source or collector configuration. Metadata values entered at the source level override collector values.  |
| `_sourceName=path/to/file/`<br/>`_sourceName=*path*` | Returns results from one or more source paths. Entered when a source is configured. Note that the metadata field `_sourceName` is not the name of the source, but the file path.  |
| `_view=sumologic_default`| Returns results more quickly and efficiently because the search runs against a smaller data set. A view is a separate subset of data in your account.|

In the **Messages** tab, each message displays its metadata tags:  

<img src={useBaseUrl('img/search/get-started-search/search-basics/msg-with-metadata.png')} style={{border:'1px solid gray'}} alt="Message with metadata" width="800"/>

## Search different values of a metadata field in the same query

To search more than one value of the same metadata field, you can use the conditional operator OR. Metadata fields follow the same rules as [Keyword Search Expressions](../build-search/keyword-search-expressions.md).

For example:

`(_sourceCategory=*apache* or _sourceCategory="Security Logs")`
