---
id: troubleshoot-ai-observability
title: Troubleshoot AI Observability 
sidebar_label: Troubleshoot
keywords:
  - apps
  - ai-observability
  - llm
  - genai
  - opentelemetry
  - openllmetry
  - instrumentation
description: Troubleshoot common AI Observability problems, such as missing spans, empty dashboards, and data that does not reach Sumo Logic.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

### No spans arrive

#### OpenTelemetry

Check that `OTEL_EXPORTER_OTLP_ENDPOINT` is set to your source URL. Short-lived scripts need to call `provider.shutdown()` before they exit.

#### OpenLLMetry

Check that `TRACELOOP_BASE_URL` is set to your source URL. Call `Traceloop.init()` before importing any LLM library.

### LangChain or LangGraph sends no spans

Install the `langchain` package as well as `langchain-core`.

### Provider panels are empty

The spans carry `gen_ai.system` instead of `gen_ai.provider.name`. Use `opentelemetry-instrumentation-genai-openai` instead of `-openai-v2`, or set `OTEL_SEMCONV_STABILITY_OPT_IN=gen_ai_latest_experimental`. With OpenLLMetry, upgrade to `traceloop-sdk>=0.62.0`.

### Provider shows openai for Groq or a gateway

Expected when you use the OpenAI SDK. For Groq, use OpenLLMetry with the native Groq SDK to report `groq`.

### The same provider appears under two names

OpenTelemetry and OpenLLMetry can name a provider differently, for example `gemini` and `gcp.gen_ai`. Use one method across your services.

### Conversation analytics is empty

`gen_ai.conversation.id` is not set. See Track conversations for [OpenLLMetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-openllmetry/#track-conversations-in-python-optional) and [OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry#track-conversations-in-python-optional).

### Prompts and responses are blank

Content capture is off. See Capture prompts and responses for [OpenLLMetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-openllmetry/#capture-prompts-and-responses) and [OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry#capture-prompts-and-responses-in-python-optional).

### Long prompts are cut off

Raise `OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT` in your application.

### Spans are duplicated

Both OpenTelemetry and OpenLLMetry are enabled. Remove one.

### MCP Observability is empty

Your MCP server or client is not exporting spans. Install the OpenTelemetry packages, set `OTEL_EXPORTER_OTLP_ENDPOINT`, and start it with `opentelemetry-instrument`. See [Send MCP traces to Sumo Logic](/docs/integrations/aiml/ai-observability/send-mcp-traces-to-sumo-logic).

### MCP Error Rate by Server and MCP Server Scorecard are empty

Only client spans are arriving, for example because you call a third-party MCP server. These panels count server spans. Send traces from the MCP server too, if you run it.

### MCP request counts look doubled

Expected when both the MCP client and server send traces: each call has a client span and a server span. Set the `span_kind` filter to one side.

### The session_id filter is empty on MCP Observability

`mcp.session.id` is set only on session-based protocol versions over Streamable HTTP. stdio and stateless protocol versions have no session ID.

### Downstream Dependencies Inside Tools is empty

The MCP server does not trace the libraries its tools use. Run `opentelemetry-bootstrap -a install` in the server's environment and restart the server.

### Client vs Server Latency by Method is empty

The panel needs traces from both the MCP client and the MCP server for the same calls. Send traces from both.

### Server-Initiated Requests, Client Connections per MCP Server, or Ping Failures is empty

These panels show MCP features that many setups do not use. **Server-Initiated Requests** needs a server that calls sampling (`sampling/createMessage`), elicitation (`elicitation/create`), or `roots/list`. **Client Connections per MCP Server** needs the `initialize` handshake, which MCP protocol version 2026-07-28 does not use. **Ping Failures** needs clients or servers that send `ping`. An empty panel is expected if you do not use these features.
