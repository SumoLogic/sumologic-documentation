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

The MCP Python SDK has built-in OpenTelemetry tracing. It creates a span for every Model Context Protocol (MCP) request, so you don't change your MCP server or client code. To send these spans to Sumo Logic, install the OpenTelemetry exporter and start your server and client with `opentelemetry-instrument`. The spans populate the **AI Observability - MCP Observability** dashboard.

Each MCP call produces two spans in the same trace:

- A **server span** from the MCP server, for example `tools/call get_weather`. It carries the tool name and the error type.
- A **client span** from the MCP client or agent, for example `MCP send tools/call get_weather`.

## Prerequisites

- Create a Sumo Logic [OTLP/HTTP source](/docs/send-data/hosted-collectors/http-source/otlp/) and copy its source URL. The URL contains the authentication token, so you don't need to set headers or API keys. We recommend a dedicated source category for MCP, for example `ai/mcp/opentelemetry`.
- Use Python 3.10 or later and the MCP Python SDK 2.x.

## Send MCP traces to Sumo Logic

1. In the environment of your MCP server, install the OpenTelemetry packages:
   ```bash
   pip install "mcp>=2.3.0" opentelemetry-distro opentelemetry-exporter-otlp-proto-http
   ```
1. Set the export settings:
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
1. Optional. To also send client spans, start the MCP client or agent the same way, with its own service name:
   ```bash
   OTEL_SERVICE_NAME=support-agent opentelemetry-instrument python client.py
   ```

### stdio servers

When an MCP server uses the stdio transport, the client or host application starts it as a subprocess. The MCP SDK passes only a few environment variables to that subprocess, such as `PATH` and `HOME`, so the `OTEL_*` settings from your shell don't reach the server and it sends no spans. Set them in the server configuration instead. For example, in the MCP configuration of an application such as Claude Desktop or an IDE:

```json
{
  "mcpServers": {
    "weather": {
      "command": "opentelemetry-instrument",
      "args": ["python", "server.py"],
      "env": {
        "OTEL_SERVICE_NAME": "weather-mcp-server",
        "OTEL_EXPORTER_OTLP_ENDPOINT": "<your source URL>",
        "OTEL_EXPORTER_OTLP_PROTOCOL": "http/protobuf",
        "OTEL_TRACES_EXPORTER": "otlp",
        "OTEL_METRICS_EXPORTER": "none",
        "OTEL_LOGS_EXPORTER": "none"
      }
    }
  }
}
```

Use the full path to `opentelemetry-instrument` and `python` in your virtual environment if the application can't find them, for example `/path/to/venv/bin/opentelemetry-instrument`. If your own code starts the server, pass the same variables in the `env` argument of `StdioServerParameters`.

:::note
If you call a third-party MCP server that you don't run, only your client spans reach Sumo Logic. Client spans don't carry the error type, and the **Active MCP Servers** and **MCP Server Scorecard** panels stay empty because they count server spans.
:::

## See what happens inside an MCP tool

To see the database queries and HTTP calls that a tool makes, install the OpenTelemetry instrumentation for the libraries your server uses:

```bash
opentelemetry-bootstrap -a install
```

The command detects the installed libraries, such as `sqlite3`, `psycopg`, `requests`, or `httpx`, and installs the matching instrumentation. After you restart the server, each query or call appears under its tool call in the same trace. For example, the `tools/call get_order_status` span shows the SQL query it ran.

To find out why a tool failed or was slow, copy the `traceid` of the call from **Recent MCP Errors** or **Recent MCP Requests**, and open the trace in Sumo Logic.

To also send the server's application logs, set `OTEL_LOGS_EXPORTER=otlp`. Each log record then carries the trace ID and span ID of the tool call it was written in.

## See MCP calls in the other dashboards

When your agent also sends LLM traces with [OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry) or [OpenLLMetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-openllmetry), its LLM calls, tool calls, and MCP calls share one trace. Each dashboard shows its part:

| Dashboard | What it shows from the trace |
|:--|:--|
| Overview, Token Usage, Cost Analytics, Performance and Latency | The agent's LLM calls. |
| Agent and Workflow Intelligence | The agent's tool calls, counted once. Use **Agent Runs** for one row per run, and **Trace Explorer** for every step of a run, including MCP and database calls. |
| MCP Observability | The MCP client and server spans. |

To follow one run across dashboards, set the `trace_id` filter to its trace ID. The `conversation_id` filter doesn't apply to MCP spans, because they don't carry `gen_ai.conversation.id`.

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
- [OpenTelemetry Python zero-code instrumentation](https://opentelemetry.io/docs/zero-code/python/)
