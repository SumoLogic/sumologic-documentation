---
id: ai-observability-app
title: AI Observability App
keywords:
  - apps
  - ai-observability
  - llm
  - genai
  - opentelemetry
description: The Sumo Logic app for AI Observability analyzes OpenTelemetry GenAI trace spans to track LLM health, latency, token usage, cost, agent workflows, and errors.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<head>
  <meta name="robots" content="noindex" />
</head>

<img src={useBaseUrl('img/observability/ai-observability/AI-Observability-icon.png')} alt="AI Observability icon" width="60"/>

:::info
This app is in **Limited Availability**, providing early access to observability capabilities designed to monitor and understand AI workloads. This release offers an opportunity to explore the capabilities and share feedback as we continue to enhance the experience ahead of its planned transition to an in-product experience.
:::

The Sumo Logic app for AI Observability provides preconfigured dashboards and monitors to track the health, performance, cost, and behavior of your AI and LLM applications. Use the app to monitor request volume, error rate, latency, and token consumption; estimate LLM spend; troubleshoot authentication errors, rate limits, and truncated responses; understand agent workflows and tool usage; monitor MCP servers and tools; analyze multi-turn conversations; and review prompts and responses.

The app analyzes OpenTelemetry trace spans that carry [GenAI Semantic Convention](https://github.com/open-telemetry/semantic-conventions-genai) (`gen_ai.*`) attributes. It works across LLM providers such as OpenAI, Google Gemini, and Groq, across AI gateways such as Helicone, OpenRouter, and Braintrust, and across frameworks such as LangChain, LangGraph, LlamaIndex, and Haystack. It also analyzes the spans that MCP servers and clients emit under the [OpenTelemetry MCP semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai/tree/main/model/mcp) (`mcp.*` attributes).

:::note
Any vendor, SDK, or framework that emits spans using the GenAI Semantic Conventions (`gen_ai.*` attributes) is supported.
:::

Use this app to:
* Track request volume, error rate, latency, and token consumption across models and providers.
* Estimate LLM spend and identify the top cost consumers.
* Troubleshoot authentication errors, rate limits, truncated responses, and slow requests.
* Understand agent workflows, tool usage, and tool failures.
* Monitor MCP servers: requests by MCP method, tool calls, tool error rate and latency, and MCP errors.
* Analyze multi-turn conversations: turns, tokens, cost, duration, and failures per conversation.
* Review prompts and responses for debugging and auditing.
* Check instrumentation health by SDK, language, and semantic convention version.

## Sample logs

The AI Observability app uses OpenTelemetry **trace spans** exported to Sumo Logic over OTLP/HTTP. The dashboards and monitors query these spans from the `_index=_trace_spans` index.

The following is a sample LangGraph agent task span (`branch:to:agent`), as stored in Sumo Logic when exported with OpenLLMetry.

```json
{
  "traceloop.association.properties.langgraph_triggers": "[branch:to:agent]",
  "application": "default",
  "_sourcecategory": "Http Input",
  "traceloop.association.properties.langgraph_step": "3",
  "_source": "AI-LLM-Testing",
  "traceloop.span.kind": "task",
  "gen_ai.task.id": "01a0d821-5b67-76b2-81f4-9b21d3ce34e5",
  "traceloop.entity.path": "agent",
  "gen_ai.task.output": "{\"outputs\": \"end\", \"kwargs\": {\"tags\": [\"seq:step:3\"]}}",
  "gen_ai.task.parent.id": "01a0d821-584c-7391-8dea-0a14a84de51e",
  "traceloop.entity.output": "{\"outputs\": \"end\", \"kwargs\": {\"tags\": [\"seq:step:3\"]}}",
  "_sourcehost": "<source-host-ip>",
  "traceloop.association.properties.langgraph_path": "[__pregel_pull,agent]",
  "gen_ai.task.input": "{\"inputs\": {\"messages\": [{\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"HumanMessage\"], \"kwargs\": {\"content\": \"What is today's date, and what is 47 * 89?\", \"type\": \"human\", \"id\": \"ba58f76a-c837-47a8-86c1-b259fc9c8198\"}}, {\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"AIMessage\"], \"kwargs\": {\"content\": \"\", \"additional_kwargs\": {\"refusal\": null}, \"response_metadata\": {\"token_usage\": {\"completion_tokens\": 31, \"prompt_tokens\": 203, \"total_tokens\": 234, \"completion_tokens_details\": {\"accepted_prediction_tokens\": null, \"audio_tokens\": null, \"reasoning_tokens\": 11, \"rejected_prediction_tokens\": null}, \"prompt_tokens_details\": null, \"queue_time\": 0.345919444, \"prompt_time\": 0.009992713, \"completion_time\": 0.034119296, \"total_time\": 0.044112009}, \"model_provider\": \"openai\", \"model_name\": \"openai/gpt-oss-20b\", \"system_fingerprint\": \"fp_3023a70d60\", \"id\": \"chatcmpl-41437840-17a8-4209-b5a1-5e5e0a504bd4\", \"service_tier\": \"on_demand\", \"finish_reason\": \"tool_calls\", \"logprobs\": null}, \"type\": \"ai\", \"id\": \"lc_run--01a0d821-4b88-7512-9b82-95dc03066141-0\", \"tool_calls\": [{\"name\": \"get_current_date\", \"args\": {}, \"id\": \"fc_790af7ac-66c4-4d1b-bd26-c83d39a75247\", \"type\": \"tool_call\"}], \"usage_metadata\": {\"input_tokens\": 203, \"output_tokens\": 31, \"total_tokens\": 234, \"input_token_details\": {}, \"output_token_details\": {\"reasoning\": 11}}, \"invalid_tool_calls\": []}}, {\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"ToolMessage\"], \"kwargs\": {\"content\": \"2026-09-25\", \"type\": \"tool\", \"id\": \"c37c0562-6387-4238-a495-f4b72dbb7300\", \"tool_call_id\": \"fc_790af7ac-66c4-4d1b-bd26-c83d39a75247\", \"status\": \"success\"}}, {\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"AIMessage\"], \"kwargs\": {\"content\": \"- **Today's date:** 2026‐09‐25  \\n- **47 × 89:** 4,183\", \"additional_kwargs\": {\"refusal\": null}, \"response_metadata\": {\"token_usage\": {\"completion_tokens\": 82, \"prompt_tokens\": 231, \"total_tokens\": 313, \"completion_tokens_details\": {\"accepted_prediction_tokens\": null, \"audio_tokens\": null, \"reasoning_tokens\": 48, \"rejected_prediction_tokens\": null}, \"prompt_tokens_details\": null, \"queue_time\": 0.333773111, \"prompt_time\": 0.011137784, \"completion_time\": 0.083844025, \"total_time\": 0.094981809}, \"model_provider\": \"openai\", \"model_name\": \"openai/gpt-oss-20b\", \"system_fingerprint\": \"fp_1074f9ce08\", \"id\": \"chatcmpl-0d0e77ff-2b67-4b34-bd5b-4e5189b04615\", \"service_tier\": \"on_demand\", \"finish_reason\": \"stop\", \"logprobs\": null}, \"type\": \"ai\", \"id\": \"lc_run--01a0d821-584e-7541-ab6a-81dba289efdf-0\", \"usage_metadata\": {\"input_tokens\": 231, \"output_tokens\": 82, \"total_tokens\": 313, \"input_token_details\": {}, \"output_token_details\": {\"reasoning\": 48}}, \"tool_calls\": [], \"invalid_tool_calls\": []}}]}, \"tags\": [\"seq:step:3\"], \"metadata\": {\"ls_integration\": \"langgraph\", \"langgraph_step\": 3, \"langgraph_node\": \"agent\", \"langgraph_triggers\": [\"branch:to:agent\"], \"langgraph_path\": [\"__pregel_pull\", \"agent\"], \"langgraph_checkpoint_ns\": \"agent:2ea97ae2-01cb-052e-b1b1-e6b4f0d46eee\"}, \"kwargs\": {\"name\": \"should_continue\"}}",
  "telemetry.sdk.version": "1.44.0",
  "_sourcename": "Http Input",
  "_sourceid": "<source-id>",
  "gen_ai.task.name": "should_continue",
  "traceloop.association.properties.ls_integration": "langgraph",
  "gen_ai.operation.name": "execute_task",
  "traceloop.entity.input": "{\"inputs\": {\"messages\": [{\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"HumanMessage\"], \"kwargs\": {\"content\": \"What is today's date, and what is 47 * 89?\", \"type\": \"human\", \"id\": \"ba58f76a-c837-47a8-86c1-b259fc9c8198\"}}, {\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"AIMessage\"], \"kwargs\": {\"content\": \"\", \"additional_kwargs\": {\"refusal\": null}, \"response_metadata\": {\"token_usage\": {\"completion_tokens\": 31, \"prompt_tokens\": 203, \"total_tokens\": 234, \"completion_tokens_details\": {\"accepted_prediction_tokens\": null, \"audio_tokens\": null, \"reasoning_tokens\": 11, \"rejected_prediction_tokens\": null}, \"prompt_tokens_details\": null, \"queue_time\": 0.345919444, \"prompt_time\": 0.009992713, \"completion_time\": 0.034119296, \"total_time\": 0.044112009}, \"model_provider\": \"openai\", \"model_name\": \"openai/gpt-oss-20b\", \"system_fingerprint\": \"fp_3023a70d60\", \"id\": \"chatcmpl-41437840-17a8-4209-b5a1-5e5e0a504bd4\", \"service_tier\": \"on_demand\", \"finish_reason\": \"tool_calls\", \"logprobs\": null}, \"type\": \"ai\", \"id\": \"lc_run--01a0d821-4b88-7512-9b82-95dc03066141-0\", \"tool_calls\": [{\"name\": \"get_current_date\", \"args\": {}, \"id\": \"fc_790af7ac-66c4-4d1b-bd26-c83d39a75247\", \"type\": \"tool_call\"}], \"usage_metadata\": {\"input_tokens\": 203, \"output_tokens\": 31, \"total_tokens\": 234, \"input_token_details\": {}, \"output_token_details\": {\"reasoning\": 11}}, \"invalid_tool_calls\": []}}, {\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"ToolMessage\"], \"kwargs\": {\"content\": \"2026-09-25\", \"type\": \"tool\", \"id\": \"c37c0562-6387-4238-a495-f4b72dbb7300\", \"tool_call_id\": \"fc_790af7ac-66c4-4d1b-bd26-c83d39a75247\", \"status\": \"success\"}}, {\"lc\": 1, \"type\": \"constructor\", \"id\": [\"langchain\", \"schema\", \"messages\", \"AIMessage\"], \"kwargs\": {\"content\": \"- **Today's date:** 2026‐09‐25  \\n- **47 × 89:** 4,183\", \"additional_kwargs\": {\"refusal\": null}, \"response_metadata\": {\"token_usage\": {\"completion_tokens\": 82, \"prompt_tokens\": 231, \"total_tokens\": 313, \"completion_tokens_details\": {\"accepted_prediction_tokens\": null, \"audio_tokens\": null, \"reasoning_tokens\": 48, \"rejected_prediction_tokens\": null}, \"prompt_tokens_details\": null, \"queue_time\": 0.333773111, \"prompt_time\": 0.011137784, \"completion_time\": 0.083844025, \"total_time\": 0.094981809}, \"model_provider\": \"openai\", \"model_name\": \"openai/gpt-oss-20b\", \"system_fingerprint\": \"fp_1074f9ce08\", \"id\": \"chatcmpl-0d0e77ff-2b67-4b34-bd5b-4e5189b04615\", \"service_tier\": \"on_demand\", \"finish_reason\": \"stop\", \"logprobs\": null}, \"type\": \"ai\", \"id\": \"lc_run--01a0d821-584e-7541-ab6a-81dba289efdf-0\", \"usage_metadata\": {\"input_tokens\": 231, \"output_tokens\": 82, \"total_tokens\": 313, \"input_token_details\": {}, \"output_token_details\": {\"reasoning\": 48}}, \"tool_calls\": [], \"invalid_tool_calls\": []}}]}, \"tags\": [\"seq:step:3\"], \"metadata\": {\"ls_integration\": \"langgraph\", \"langgraph_step\": 3, \"langgraph_node\": \"agent\", \"langgraph_triggers\": [\"branch:to:agent\"], \"langgraph_path\": [\"__pregel_pull\", \"agent\"], \"langgraph_checkpoint_ns\": \"agent:2ea97ae2-01cb-052e-b1b1-e6b4f0d46eee\"}, \"kwargs\": {\"name\": \"should_continue\"}}",
  "deployment.environment": "default",
  "service.instance.id": "155062c0-3f15-4951-ba44-e924bf5a704a",
  "traceloop.association.properties.langgraph_node": "agent",
  "traceloop.association.properties.langgraph_checkpoint_ns": "agent:2ea97ae2-01cb-052e-b1b1-e6b4f0d46eee",
  "telemetry.sdk.language": "python",
  "traceloop.workflow.name": "LangGraph",
  "telemetry.sdk.name": "opentelemetry",
  "traceloop.entity.name": "should_continue",
  "service.name": "langgraph-openllmetry",
  "_collector": "<collector-name>",
  "gen_ai.provider.name": "langgraph",
  "gen_ai.task.status": "success"
}
```

## How it works

Your application emits OTel trace spans with `gen_ai.*` attributes, the spans are exported via OTLP/HTTP to Sumo Logic, and the app dashboards and monitors query those spans from `_index=_trace_spans`.

## Key terms

| Term | Description |
|:--|:--|
| Span | A single unit of work in your LLM application, such as one chat completion call, one tool execution, or one agent workflow. Each span carries `gen_ai.*` attributes describing the request, response, model, tokens, and latency. |
| Trace | A collection of related spans that form a complete request. For a simple LLM call this is one span. For an agent workflow it can include workflow, LLM, and tool spans in a parent-child tree. |
| LLM span | A span representing a direct call to a language model. Key attributes: `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.response.finish_reasons`. |
| Tool span | A span representing a tool or function execution triggered by the LLM. Key attributes: `gen_ai.tool.name`, `gen_ai.tool.call.arguments`, `gen_ai.tool.call.result`, `gen_ai.task.status`. |
| Workflow span | A span representing an agent or chain orchestration that groups multiple LLM and tool spans. |
| MCP span | A span representing one MCP request or notification, such as `tools/call`, `tools/list`, `resources/read`, or `prompts/get`. Each MCP call produces a client span in the calling application and a server span in the MCP server, in the same trace. Key attributes: `mcp.method.name`, `gen_ai.tool.name`, `error.type`. |
| Conversation | A multi-turn session made up of several LLM calls, possibly across multiple traces, linked by a shared `gen_ai.conversation.id`. Your application needs to set this attribute; it is not populated by default. |
| Turn | One LLM call (span with `gen_ai.request.model`) within a conversation. In agent flows, a single user message can produce several turns. |
| Provider | The LLM backend serving the request, such as OpenAI, Gemini, or Groq. Captured in `gen_ai.provider.name`. |
| Model | The specific model used, such as `gpt-4o-mini`, `openai/gpt-oss-20b`, or `gemini-2.5-flash`. Captured in `gen_ai.request.model`. |
| Finish reason | Why the LLM stopped generating: `stop` (natural end), `length` (hit max tokens), or `tool_call` (wants to call a tool). Captured in `gen_ai.response.finish_reasons`. |

## Core attributes

| Attribute | Description |
|:--|:--|
| `gen_ai.request.model` | Model requested. |
| `gen_ai.response.model` | Model actually used in the response. |
| `gen_ai.provider.name` | LLM provider (for example, `openai`, `gemini`, `groq`). |
| `gen_ai.usage.input_tokens` | Input (prompt) token count. |
| `gen_ai.usage.output_tokens` | Output (completion) token count. |
| `gen_ai.usage.reasoning_tokens` | Reasoning token count. |
| `gen_ai.usage.cache_read.input_tokens` | Cached input token count. |
| `gen_ai.request.max_tokens` | Maximum tokens requested. |
| `gen_ai.request.temperature` | Temperature setting. |
| `gen_ai.response.finish_reasons` | Why generation stopped (for example, `stop`, `length`, `tool_call`). |
| `gen_ai.response.id` | Response identifier. |
| `gen_ai.is_streaming` | Whether the request was streaming. |
| `gen_ai.operation.name` | Operation type (for example, `chat`, `generate_content`, `execute_tool`). |
| `gen_ai.conversation.id` | Conversation or session identifier that links related LLM calls. Required for the Conversation Analytics dashboard and the `conversation_id` filter. |
| `gen_ai.input.messages` | Prompt content (captured by OpenLLMetry). |
| `gen_ai.output.messages` | Response content (captured by OpenLLMetry). |
| `gen_ai.system_instructions` | System prompt text. |
| `gen_ai.tool.name` | Tool or function name. |
| `gen_ai.tool.definitions` | Tool schema definitions. |
| `gen_ai.tool.call.arguments` | Arguments passed to the tool. |
| `gen_ai.tool.call.result` | Tool execution result. |
| `gen_ai.task.status` | Task execution status. |
| `mcp.method.name` | MCP method (for example, `tools/call`, `tools/list`, `resources/read`, `prompts/get`). Identifies MCP spans. |
| `mcp.protocol.version` | MCP protocol version negotiated between client and server. |
| `mcp.session.id` | MCP session identifier. Set only on session-based protocol versions over Streamable HTTP. |
| `mcp.resource.uri` | URI of the MCP resource read by `resources/read`. |
| `gen_ai.prompt.name` | Name of the MCP prompt template requested by `prompts/get`. |
| `error.type` | Error type on failed spans. For MCP, `tool_error` when a tool returns an error result, or the JSON-RPC error code (for example, `-32602`). |
| `server.address` | API endpoint hostname. |
| `deployment.environment` | Deployment environment (for example, `production`, `staging`). |
| `_sourcecategory` | Source category of the OTLP/HTTP source that received the span. Used by the `_sourceCategory` filter and comparison panels. |

## Collection setup

### Step 1: Create an OTLP/HTTP source

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**.
1. Select an existing hosted collector, or click **Add Collector** and then **Hosted Collector** to create one.
1. Click **Add Source** next to the hosted collector.
1. Select **OTLP/HTTP**.
1. Enter a **Name** for the source. **Description** is optional.
1. (Optional) For **Source Category**, enter a value that identifies the LLM vendor and instrumentation method sending the spans (for example, `ai/openai/opentelemetry`).
1. Click **Save**.
1. Copy the generated **Source URL**.

:::tip Separate LLM vendors and instrumentation methods with _sourceCategory
Create one OTLP/HTTP source for each LLM vendor or instrumentation method, and give each source its own source category. For example:

| Workload | Instrumentation method | Source category |
|:--|:--|:--|
| OpenAI SDK | OpenTelemetry | `ai/openai/opentelemetry` |
| Google Gemini | OpenTelemetry | `ai/gemini/opentelemetry` |
| Groq (native SDK) | OpenLLMetry | `ai/groq/openllmetry` |
| LangGraph agent | OpenLLMetry | `ai/langgraph/openllmetry` |
| OpenRouter gateway | OpenTelemetry | `ai/openrouter/opentelemetry` |
| MCP servers and clients | MCP SDK tracing | `ai/mcp/opentelemetry` |

You can then use the `_sourceCategory` filter on any AI Observability dashboard to view one vendor or method, or use a wildcard such as `ai/*/openllmetry` to view every OpenLLMetry workload. The `_sourceCategory` comparison panels show requests, errors, latency, tokens, and cost for each category side by side.

This is useful when `gen_ai.provider.name` alone cannot tell workloads apart. For example, Groq and other AI gateways called through the OpenAI SDK report the provider as `openai`. Spans from a source without a category appear as `unknown` in the comparison panels.
:::

For more information, see [OTLP/HTTP Source](/docs/send-data/hosted-collectors/http-source/otlp).

### Step 2: Set the endpoint in your application

Set the source URL in your application's environment. The variable depends on the instrumentation method:

```bash
# OpenTelemetry
export OTEL_EXPORTER_OTLP_ENDPOINT="<your source URL>"
# OpenLLMetry
export TRACELOOP_BASE_URL="<your source URL>"
```

### Step 3: Instrument your application

Instrument your application using either [plain OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry) or [OpenLLMetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-openllmetry). Both produce `gen_ai.*` attributes. To populate the MCP dashboard, also [send MCP traces to Sumo Logic](/docs/integrations/aiml/ai-observability/send-mcp-traces-to-sumo-logic).

To populate the Conversation Analytics dashboard, set `gen_ai.conversation.id` on each LLM span with an identifier shared by all calls in the same conversation or session. Do not put personal data or secrets in this ID.

For example, to tag every call in a chat session with the same ID:

```python
# OpenTelemetry: wrap each turn in a workflow; nested LLM spans inherit the ID
from opentelemetry.util.genai.handler import TelemetryHandler

handler = TelemetryHandler(tracer_provider=provider)
with handler.workflow("chat_session", conversation_id="session-123"):
    response = client.chat.completions.create(...)

# OpenLLMetry: set the ID once before your LLM calls
from traceloop.sdk.tracing import set_conversation_id

set_conversation_id("session-123")
response = client.chat.completions.create(...)
```

LangChain and LangGraph take the ID from the run config instead. See Track conversations for [OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry#track-conversations-in-python-optional) and [OpenLLMetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-openllmetry#track-conversations-in-python-optional).

#### Instrumentation methods

| Method | How | Best for |
|:--|:--|:--|
| **OpenTelemetry (plain OTel)** | Install a per-provider instrumentor and configure the TracerProvider and OTLP exporter. | Minimal dependencies and a pure-spec setup. |
| **OpenLLMetry (Traceloop SDK)** | Run `pip install traceloop-sdk` and call `Traceloop.init()`. | Broad provider and framework coverage. Captures prompts and responses by default. |

#### Supported providers and frameworks

| Provider / framework | Plain OTel | OpenLLMetry |
|:--|:--|:--|
| OpenAI | Yes | Yes |
| Google Gemini | Yes | Yes |
| Groq | Yes (via OpenAI SDK) | Yes (native SDK) |
| AI gateways (Helicone, OpenRouter, Braintrust) | Yes (via OpenAI SDK) | Yes (via OpenAI SDK) |
| LangChain | Yes | Yes |
| LangGraph | Yes | Yes |
| LlamaIndex | Yes | Yes |
| Haystack | No | Yes |

AI gateways report the provider as `openai`. Use the **Gateway / API Base Distribution** panel (`server.address`) to split traffic by gateway.

The MCP Python SDK (servers and clients) has built-in OpenTelemetry tracing, so it works with plain OTel and does not need OpenLLMetry. See [Send MCP traces to Sumo Logic](/docs/integrations/aiml/ai-observability/send-mcp-traces-to-sumo-logic).

### Step 4: Verify data collection

Run your application, and then run the following log search to verify that spans are arriving:

```sql
_index=_trace_spans service="<your-service-name>"
```

The service name comes from the `service.name` resource attribute (or the `OTEL_SERVICE_NAME` environment variable). OpenTelemetry does not restrict its format, and names with spaces are supported. We recommend a stable, lowercase name without spaces (for example, `support-chatbot`) and keeping the environment in `deployment.environment` instead of the service name.

## Illustrative collection architecture

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Collection-Architecture.png' alt="AI Observability collection architecture" style={{border: '1px solid gray'}} width="600" />

## Installing the AI Observability app

import AppInstall2 from '../../../reuse/apps/app-install-v2.md';

<AppInstall2/>

## Viewing AI Observability dashboards

import ViewDashboards from '../../../reuse/apps/view-dashboards.md';

<ViewDashboards/>

All dashboards except MCP include the following filters:

| Filter | Description |
| :--- | :--- |
| `service` | Service name (`service.name`). Service names that contain spaces are supported. |
| `_sourceCategory` | Source category of the OTLP/HTTP source receiving the spans. Use it to scope or compare LLM workloads by team, application, or project. Spans without a source category are shown as `unknown` in the per-`_sourceCategory` panels. |
| `environment` | Deployment environment (`deployment.environment`). |
| `model` | Requested model (`gen_ai.request.model`). |
| `provider` | LLM provider (`gen_ai.provider.name`). |
| `trace_id` | Scope a dashboard to a single trace. Lists the 100 traces with the most spans; you can also type a trace ID. |
| `span_id` | Scope a dashboard to a single span. Lists the 100 most frequent span IDs; you can also type a span ID. |
| `statuscode` | Span status (for example, `OK`, `ERROR`, `UNSET`). |

The Overview, Agent and Workflow Intelligence, Cost Analytics, Errors and Reliability, Performance and Latency, Prompt and Response Analytics, Quality and Safety, Token Usage, and Conversation Analytics dashboards also include a `conversation_id` filter, so you can scope a dashboard to a single conversation. The Agent and Workflow Intelligence dashboard additionally includes `tool_name` and `workflow_name` filters, and the Quality and Safety dashboard includes a `workflow_name` filter. The Cost Analytics dashboard includes a `budget` filter that sets the daily budget used by the **Spend vs Daily Budget** panel. The MCP dashboard uses its own filters instead of `model`, `provider`, and `conversation_id`, because MCP spans do not carry those attributes: `service`, `span_kind` (client or server), `environment`, `mcp_method`, `tool_name`, `session_id`, `_sourceCategory`, `span_id`, `trace_id`, and `statuscode`. The Performance and Latency dashboard includes a `percentile` filter (50, 75, 90, 95, 99, 99.9; default 95) that controls the percentile used by the **Slowest Workflows (Selected Percentile)** panel.

Each dashboard also includes `_sourceCategory` comparison panels, so you can compare requests, traces, latency, errors, cost, tokens, conversations, tool failures, and model usage across source categories without leaving the dashboard.

### Overview

The **AI Observability - Overview** dashboard provides a single-pane view of AI workload health across all LLM providers. Use the source category scorecard to compare every `_sourceCategory` side by side by requests, unique traces and conversations, errors and error rate, average and P95 latency, tokens, models, and services, along with requests, traces, and average latency by `_sourceCategory`. Use this dashboard to monitor total LLM requests, total traces, errors, success rate, average and P95 latency, total tokens, estimated cost, and average evaluation score. Identify active models and services, requests and cost by provider, operation type distribution, finish reasons, and the model, source category, and service scorecards to understand usage patterns. Analyze requests and errors over time with outlier detection, the streaming versus non-streaming split, spans per trace, and recent LLM requests for troubleshooting.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Overview.png' alt="AI Observability - Overview dashboard" style={{border: '1px solid gray'}} width="800" />

### Agent and workflow intelligence

The **AI Observability - Agent and Workflow Intelligence** dashboard provides visibility into tool and function calling and agent workflows. Use this dashboard to monitor total tool calls, tool call rate, tool success rate, and unique tools used. Identify tool calls by name and over time, and tool latency and failure rate by tool name, to troubleshoot unreliable tool integrations. Track the average steps per workflow, finish reason trends over time, and tool failure rate by `_sourceCategory`. Review the tool definitions inventory, the system instructions inventory, and recent tool executions for workflow auditing and optimization.

Use the agent hop panels to see how agents hand work to each other and where time goes. **Agent Handoffs** shows direct handoffs from one agent or workflow to another, with trace count, errors, and latency. **Failure Causes Under Agent Hops** shows the failed child spans (LLM, MCP, database, or HTTP calls) under each failed hop. **Self Time vs Child Time per Hop (ms)** separates the time a hop spends itself from the time spent in its child spans. **Slowest Agent Hops (P95)** ranks agent, tool, and model calls by P95 latency.

Use the **Agent Runs** panel to see each agent run on one row: LLM calls, tokens, MCP tool calls, backend calls, errors, services, and duration. Copy a `traceid` into the `trace_id` filter, and then use the **Trace Explorer** panel to see every span of that run in time order, from the agent and LLM calls, through MCP tool calls, to database and HTTP calls.

:::note
The tool panels count the agent's own tool spans. The MCP server's span for the same tool call is counted on the MCP dashboard, so one tool call is not counted twice. For OpenTelemetry tool spans that do not set `gen_ai.task.status`, a tool call counts as a failure when its span status is `ERROR`.
:::

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Agent-and-Workflow-Intelligence.png' alt="AI Observability - Agent and Workflow Intelligence dashboard" style={{border: '1px solid gray'}} width="800" />

### Cost analytics

The **AI Observability - Cost Analytics** dashboard provides estimated LLM spend by model, provider, and time using a per-model list-price mapping for 18 or more models. Use this dashboard to monitor total estimated cost, average cost per request, and daily and monthly cost projections. Identify top cost consumers, cost over time by model, cost by provider, and the input versus output cost split. Detect cost outliers, and analyze estimated cache savings and cache write cost, cache cost versus savings by model, reasoning cost, and reasoning cost as a percentage of total spend for budgeting and cost optimization. Use **Spend vs Daily Budget** with the `budget` filter to compare spend with a daily budget, and review cost by token class, estimated cost by `_sourceCategory`, by environment, and by conversation.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Cost-Analytics.png' alt="AI Observability - Cost Analytics dashboard" style={{border: '1px solid gray'}} width="800" />

### Developer and service observability

The **AI Observability - Developer and Service Observability** dashboard provides visibility into instrumentation health and service topology across LLM applications. Use this dashboard to monitor active services and environments, and SDK language and version distribution, to ensure consistent instrumentation. Identify service activity across your LLM applications. Analyze requests and error rate by environment and the service by environment matrix for coverage validation and telemetry quality assessment.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Developer-and-Service-Observability.png' alt="AI Observability - Developer and Service Observability dashboard" style={{border: '1px solid gray'}} width="800" />

### Errors and reliability

The **AI Observability - Errors and Reliability** dashboard provides visibility into LLM error patterns and reliability across models and providers. Use this dashboard to monitor total errors and error rate. Identify authentication (401) and rate-limit or quota (429) errors, and analyze errors over time and by model, provider, type, and endpoint to troubleshoot failures. Compare error rate by provider and by `_sourceCategory`, and track the finish reason distribution, token limit truncations over time, error type trends, and traces and spans by status. Track error outliers, top error messages, top authentication error messages, and recent error details for incident response.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Errors-and-Reliability.png' alt="AI Observability - Errors and Reliability dashboard" style={{border: '1px solid gray'}} width="800" />

### MCP

The **AI Observability - MCP** dashboard provides visibility into MCP servers and clients. Use this dashboard to monitor MCP error rate, average and P95 latency, unique MCP tools, and cancellations, where a client or server stops a request that is still running, usually after a client timeout. Track MCP requests and errors over time, requests by MCP method, and tool calls by tool and span kind. Compare error rate by MCP server, by tool, and by `_sourceCategory`, and review tool latency and MCP errors by type. Use client versus server latency to measure transport overhead, the downstream dependencies panel to see whether a slow or failing tool is caused by its own code or by a database, HTTP, or queue call it makes, and the tool retry and loop detector to find agent runs that call the same tool again and again. Track server-initiated requests, where an MCP server asks the client to run an LLM call (sampling) or asks the user for input (elicitation). Review resources and prompts usage, client connections per MCP server, ping failures, and the MCP server scorecard. Use the recent MCP errors and slowest MCP calls tables, with trace IDs, to drill down into the trace view.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-MCP.png' alt="AI Observability - MCP dashboard" style={{border: '1px solid gray'}} width="800" />

:::note
Most panels count both client and server MCP spans, so a call traced on both sides is counted once on each side. Use the `span_kind` filter to view one side, for example `server` for tool execution time only. Latency panels leave out connection setup calls (`server/discover` and `initialize`). The **MCP Error Rate by Server**, **MCP Server Scorecard**, and **Resources and Prompts Usage** panels count server spans only. **Client vs Server Latency by Method** needs both the client and the server to send traces, and **Downstream Dependencies Inside Tools** needs instrumentation for the libraries the tools use. **Server-Initiated Requests**, **Client Connections per MCP Server**, and **Ping Failures** show data only when your MCP servers and clients use those features. Sampling is deprecated in MCP protocol version 2026-07-28, and that protocol version has no `initialize` handshake. See [Send MCP traces to Sumo Logic](/docs/integrations/aiml/ai-observability/send-mcp-traces-to-sumo-logic).
:::

### Model and provider intelligence

The **AI Observability - Model and Provider Intelligence** dashboard provides a governance view of model adoption and provider distribution across LLM workloads. Use this dashboard to monitor model adoption trends and provider distribution. Compare latency and token efficiency across models, and streaming versus non-streaming latency. Analyze model usage by `_sourceCategory`, temperature distribution, output token utilization against max tokens, and LLM endpoint distribution for governance and optimization. Use the model inventory to see when each model was first and last seen, and detect drift with the request versus response model mismatch, model version drift, and system fingerprint tracking panels.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Model-and-Provider-Intelligence.png' alt="AI Observability - Model and Provider Intelligence dashboard" style={{border: '1px solid gray'}} width="800" />

### Performance and latency

The **AI Observability - Performance and Latency** dashboard provides response time analysis for LLM inference across models and providers. Use this dashboard to monitor average, P50, P75, P99, P99.9, and maximum latency, and latency percentiles over time. Identify latency outliers, P95 latency by `_sourceCategory`, and slow requests exceeding 5 seconds to troubleshoot bottlenecks. Analyze latency by provider, model, and operation name, streaming versus non-streaming latency and streaming adoption by model, request and token throughput, and the slowest workflows ranked by the percentile selected in the `percentile` filter for performance tuning.

The time to first token (TTFT) panels show how long users wait before a streaming response starts. Use them to monitor average and P95 time to first token, its share of total latency, P95 time to first token by `_sourceCategory`, time to first token over time, waiting versus generating time by model, and streaming requests whose first token took longer than 2 seconds.

:::note
Time to first token comes from `gen_ai.response.time_to_first_chunk`, which OpenTelemetry GenAI instrumentations set on streaming calls only. OpenLLMetry does not emit it, so these panels stay empty for OpenLLMetry data. Check the **TTFT Coverage (%)** panel before you read an empty panel as good news.
:::

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Performance-and-Latency.png' alt="AI Observability - Performance and Latency dashboard" style={{border: '1px solid gray'}} width="800" />

### Prompt and response analytics

The **AI Observability - Prompt and Response Analytics** dashboard provides visibility into prompt and response content for debugging, auditing, and quality review. Use this dashboard to monitor requests with prompts captured, requests with system instructions, average input and output message lengths, and message length trends over time. Browse prompts and responses in the viewer and review the system prompt catalog to understand application behavior. Identify duplicate response IDs and their details to detect retries.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Prompt-and-Response-Analytics.png' alt="AI Observability - Prompt and Response Analytics dashboard" style={{border: '1px solid gray'}} width="800" />

### Quality and safety

The **AI Observability - Quality and Safety** dashboard provides visibility into the quality and safety signals that your LLM applications and providers report. Use this dashboard to monitor the average evaluation score, evaluations recorded, evaluation score and request count by evaluator, evaluation score by workflow, and the lowest-scoring evaluations. Check evaluation coverage and prompt capture coverage, and review content-filtered requests (by provider), requests with an AWS Bedrock guardrail attached, and counts of secrets and structured personal data found in captured prompts.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Quality-and-Safety.png' alt="AI Observability - Quality and Safety dashboard" style={{border: '1px solid gray'}} width="800" />

### Token usage

The **AI Observability - Token Usage** dashboard provides deep token consumption analysis by model, provider, and time. Use this dashboard to monitor total input, output, and combined tokens, average tokens per request, and input and output token usage over time. Identify top token consumers, tokens by model, provider, and `_sourceCategory`, and average token usage outliers for capacity planning. Track cache read tokens, cache hit rate, reasoning tokens, reasoning share of output, and cache and reasoning tokens by model for cost and efficiency optimization. Use the token classification breakdown and trend to see tokens split into fresh input, cache read, cache write, output, and reasoning.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Token-Usage.png' alt="AI Observability - Token Usage dashboard" style={{border: '1px solid gray'}} width="800" />

### Conversation analytics

The **AI Observability - Conversation Analytics** dashboard provides session-level visibility into multi-turn conversations using `gen_ai.conversation.id`. Use this dashboard to monitor total conversations, conversation ID instrumentation coverage, and average turns, tokens, cost, and duration per conversation. Identify total cost, conversations over time, average duration by `_sourceCategory`, the turns per conversation distribution, and the top conversations by cost and tokens. Analyze failed conversations with their error messages and conversations that switch between models, and drill down from a conversation to the Prompt and Response Analytics dashboard to review its messages.

<img src='https://sumologic-app-data-v2.s3.amazonaws.com/dashboards/AiObservability/AI-Observability-Conversation-Analytics.png' alt="AI Observability - Conversation Analytics dashboard" style={{border: '1px solid gray'}} width="800" />

:::note
Only spans that carry `gen_ai.conversation.id` appear in this dashboard. Use the **Conversation ID Coverage (%)** panel to check what share of your LLM requests are instrumented with a conversation ID. A turn counts each LLM call, so agent and tool-calling flows can show more turns than user messages.
:::

## Create monitors for AI Observability app

import CreateMonitors from '../../../reuse/apps/create-monitors.md';

<CreateMonitors/>

### AI Observability alerts

| Name | Description | Alert Condition | Recover Condition |
|:--|:--|:--|:--|
| `AI Observability - Auth Errors (401) Spike` | This alert is triggered when LLM provider authentication errors (HTTP 401) exceed 5 within a 15-minute window. Spikes typically indicate expired or rotated API keys. | Count > 5 | Count < = 5 |
| `AI Observability - High Latency Detected` | This alert is triggered when more than 5 LLM requests exceed 10 seconds end to end within a 15-minute window. Sustained high latency can indicate overloaded providers or inefficient prompt patterns. | Count > 5 | Count < = 5 |
| `AI Observability - LLM Error Rate Spike` | This alert is triggered when the LLM API error count exceeds 10 within a 15-minute window. A sudden spike can indicate provider outages, invalid credentials, or malformed requests. | Count > 10 | Count < = 10 |
| `AI Observability - Runaway Agent Detected` | This alert is triggered when any single trace accumulates more than 50 agent spans, indicating a runaway agentic loop that can exhaust token budgets. | Count > 50 | Count < = 50 |
| `AI Observability - Token Limit Breached` | This alert is triggered when more than 5 LLM responses are truncated because of token limits (finish reason `max_tokens` or `length`) within a 15-minute window. | Count > 5 | Count < = 5 |
| `AI Observability - Daily Cost Budget Exceeded` | This alert is triggered when estimated LLM spend over the last 24 hours exceeds 100% of an example daily budget of $100. Edit the `daily_budget_usd` value in the monitor query to set your own budget. Costs are list-price estimates from token counts, not invoices. | Percent of budget > 100 | Percent of budget < = 100 |
| `AI Observability - Slow Time to First Token` | This alert is triggered when more than 5 streaming LLM requests take longer than 2 seconds to return the first token within a 15-minute window. Requests without `gen_ai.response.time_to_first_chunk` are not counted. | Count > 5 | Count < = 5 |
| `AI Observability - Rate Limit or Quota Errors Spike` | This alert is triggered when LLM provider rate-limit or quota errors (HTTP 429) exceed 5 within a 15-minute window. Spikes usually mean traffic is hitting provider limits or a quota is exhausted. | Count > 5 | Count < = 5 |
| `AI Observability - Content Filter Spike` | This alert is triggered when more than 5 LLM responses are stopped by the provider content filter (finish reason `content_filter`) within a 15-minute window. The monitor reports what the provider filtered. It does not detect unsafe content itself. | Count > 5 | Count < = 5 |
| `AI Observability - Cost Spike` | This alert is triggered when estimated LLM spend over the last hour exceeds an example threshold of $25. Edit the monitor threshold to match your normal usage. Costs are list-price estimates from token counts, not invoices. | Spend (USD) > 25 | Spend (USD) < = 25 |
| `AI Observability - Token Usage Spike` | This alert is triggered when the average tokens per LLM request (input plus output) over the last 15 minutes exceeds an example threshold of 10,000, with at least 5 requests. A jump can indicate prompt bloat, runaway context growth, or a looping agent. | Average tokens > 10,000 | Average tokens < = 10,000 |
| `AI Observability - Evaluation Score Drop` | This alert is triggered when the average evaluation score (`gen_ai.evaluation.score.value`) over the last hour falls below an example threshold of 0.5, with at least 5 evaluations. The monitor assumes scores on a 0 to 1 scale. Edit the `avg_score < 0.5` condition in the query if your evaluators use another scale. It stays silent when no evaluation results are emitted. | Average score > 0 (the query returns a result only when the average score is below 0.5) | Average score < = 0, or no result returned |

## Upgrading the AI Observability app

import AppUpdate from '../../../reuse/apps/app-update.md';

<AppUpdate/>

## Uninstalling the AI Observability app

import AppUninstall from '../../../reuse/apps/app-uninstall.md';

<AppUninstall/>
