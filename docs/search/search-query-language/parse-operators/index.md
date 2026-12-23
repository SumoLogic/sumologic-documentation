---
slug: /search/search-query-language/parse-operators
title: Parse Operators
description: Learn how to extract structured fields from raw log messages using Sumo Logic’s parse operators to enable more refined searches and analysis.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import MobotCallout from '../../../reuse/mobot-callout.md';

Parse operators let you extract fields from log messages within a query manually and on an ad hoc basis.

For best practices, use parse operators to build [field extraction rules](/docs/manage/field-extractions) to automatically extract field values and use them to extend your query.

<MobotCallout/>

This guide covers the following topics:

<div className="box-wrapper" >
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-predictable-patterns-using-an-anchor')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse Predictable Patterns Using an Anchor</h4></a>
  <p>Parses strings and labels anchors as fields for use in subsequent aggregation functions.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-variable-patterns-using-regex')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse Variable Patterns Using Regex</h4></a>
  <p>Lets you extract nested fields and other complex data from log lines.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-json-formatted-logs')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse JSON Formatted Logs</h4></a>
  <p>Lets you extract values from JSON logs with most JSONPath expressions.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-keyvalue-formatted-logs')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse Keyvalue Formatted Logs</h4></a>
  <p>Lets you get values from a log message by specifying the key paired with each value.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-csv-formatted-logs')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse CSV Formatted Logs</h4></a>
  <p>Lets you parse CSV-formatted log entries using a comma as the default delimiter.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-delimited-logs-using-split')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/> <h4>Parse Delimited Logs Using Split</h4></a>
  <p>Lets you split strings into multiple strings and parse delimited log entries.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-xml-formatted-logs')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse XML Formatted Logs</h4></a>
  <p>Lets you parse specified fields from an XML log using an XPath reference.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-field-option')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse Field Option</h4></a>
  <p>Parses on previously extracted fields, or initial parsing on a metadata field value, like a collector or source.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parse-nodrop-option')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>Parse nodrop Option</h4></a>
  <p>Forces results to also include messages that do not match any segment of the parse expression.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parsedate')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>parseDate operator</h4></a>
  <p>Extracts a date or time from a string and provides a timestamp in milliseconds. </p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/search/search-query-language/parse-operators/parsehex')}><img src={useBaseUrl('img/icons/logs.png')} alt="Logs icon" width="40"/><h4>parseHex</h4></a>
  <p>Lets you convert a hexadecimal string of 16 or fewer characters to a number.</p>
  </div>
</div>
</div>
