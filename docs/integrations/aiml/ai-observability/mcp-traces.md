---
id: send-mcp-traces-to-sumo-logic
title: Send MCP traces to Sumo Logic
sidebar_label: Send MCP Traces
keywords:
  - apps
  - ai-observability
  - mcp
  - model context protocol
  - opentelemetry
description: Learn how to send Model Context Protocol (MCP) server and client traces to Sumo Logic for the AI Observability MCP Observability dashboard.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<head>
  <meta name="robots" content="noindex" />
</head>

<img src={useBaseUrl('img/observability/ai-observability/AI-Observability-icon.png')} alt="AI Observability icon" width="60"/>

The MCP Observability dashboard in the Sumo Logic AI Observability app reads the traces that the Model Context Protocol (MCP) SDK produces. The MCP Python SDK has built-in OpenTelemetry tracing that follows the [OpenTelemetry MCP semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai/tree/main/model/mcp). You don't change your MCP server or client code. You only complete the prerequisites below so that the traces are exported to Sumo Logic.

## How it works

The MCP Python SDK creates a span for every MCP request and notification:

- **Server span** (`kind=SERVER`): created by the MCP server for each request it handles, for example `tools/call get_weather`.
- **Client span** (`kind=CLIENT`): created by the MCP client for each request it sends.

The client passes the trace context to the server in each request, so the client span and the server span of one call share a trace ID. When your agent also calls an LLM, the LLM spans and the MCP spans appear in the same trace.

The SDK only creates the spans. They are exported when an OpenTelemetry SDK and an OTLP exporter are present in the process, as described in the following steps.

## Prerequisites

- Create a Sumo Logic [OTLP/HTTP source](/docs/send-data/hosted-collectors/http-source/otlp/) and copy its source URL. The URL contains the authentication token, so you don't need to set headers or API keys. We recommend a dedicated source category for MCP, for example `ai/mcp/opentelemetry`.
- Use Python 3.10 or later and the MCP Python SDK 2.x.

## Send MCP traces to Sumo Logic

1. Install the OpenTelemetry packages next to the MCP SDK:
   ```bash
   pip install "mcp>=2.3.0" opentelemetry-distro opentelemetry-exporter-otlp-proto-http
   ```
1. Set the export settings to your source URL:
   ```bash
   export OTEL_EXPORTER_OTLP_ENDPOINT="<your source URL>"
   export OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf
   export OTEL_TRACES_EXPORTER=otlp
   export OTEL_METRICS_EXPORTER=none
   export OTEL_LOGS_EXPORTER=none
   export OTEL_RESOURCE_ATTRIBUTES=deployment.environment=production
   ```
1. Start the MCP server with `opentelemetry-instrument` and a stable service name:
   ```bash
   OTEL_SERVICE_NAME=weather-mcp-server opentelemetry-instrument python server.py
   ```
1. Optional. To also see client spans, start the MCP client or agent the same way:
   ```bash
   OTEL_SERVICE_NAME=support-agent opentelemetry-instrument python client.py
   ```

:::note
If you use a third-party MCP server that you don't run, only your client spans reach Sumo Logic. The dashboard still works with them, but the **Active MCP Servers** and **MCP Server Scorecard** panels stay empty because they count server spans.
:::

## What the SDK records

| Attribute | Server span | Client span |
|:--|:--|:--|
| `mcp.method.name` | Yes | Yes |
| `jsonrpc.request.id` | Yes | Yes |
| `mcp.protocol.version` | Yes | No |
| `gen_ai.operation.name` (`execute_tool` on `tools/call`) | Yes | No |
| `gen_ai.tool.name` and `gen_ai.prompt.name` | Yes | No. The tool name is in the span name, and the dashboard reads it from there. |
| `error.type` | Yes: `tool_error` for tool errors, the JSON-RPC error code, or the exception name | JSON-RPC errors only |
| `mcp.session.id` | No | No |
| Network and address attributes (`network.transport`, `server.address`, `client.address`) | No | No |

Server spans are the most complete, so send traces from your MCP servers first.

## See what happens inside an MCP tool

When an MCP server runs with `opentelemetry-instrument`, the database queries and HTTP calls that a tool makes appear as steps under the tool call in the same trace. For example, the `tools/call get_order_status` span shows the SQL query it ran underneath it.

To find out why a tool failed or was slow, copy the `traceid` of the call from **Recent MCP Errors** or **Recent MCP Requests**, and open the trace in Sumo Logic.

To also find the matching application log lines, set `OTEL_PYTHON_LOG_CORRELATION=true`. Each log line then includes the trace ID, so you can search your logs for it.

## Verify data collection

Run your server and client, send a few requests, and then run this log search in Sumo Logic:

```sql
_index=_trace_spans mcp method name
| json field=tags "['mcp.method.name']", "['gen_ai.tool.name']", "['error.type']" as mcp_method, tool_name, error_type nodrop
| count by service, kind, mcp_method, tool_name, error_type, statuscode
```

You should see one row per service, span kind, and MCP method. Then open the **AI Observability - MCP Observability** dashboard and select your service in the `service` filter.

## Additional resources

- [OpenTelemetry MCP semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai/tree/main/model/mcp)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/)
