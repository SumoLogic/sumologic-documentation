---
id: instrument-your-llm-application-with-openllmetry
title: Send your GenAI traces to Sumo Logic with OpenLLMetry
sidebar_label: Instrument LLM Applications with OpenLLMetry
keywords:
  - apps
  - ai-observability
  - llm
  - genai
  - openllmetry
  - instrumentation
description: Learn how to instrument your LLM application with OpenLLMetry to send GenAI trace spans to Sumo Logic for AI Observability.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

<head>
  <meta name="robots" content="noindex" />
</head>

<img src={useBaseUrl('img/observability/ai-observability/AI-Observability-icon.png')} alt="AI Observability icon" width="60"/>

The Sumo Logic AI Observability app reads OpenLLMetry traces, which follow the OpenTelemetry GenAI semantic conventions (`gen_ai.*`) and add `traceloop.*` attributes. Any library that emits `gen_ai.*` span attributes works, and you do not need a Sumo Logic agent or SDK.

## Get started with OpenLLMetry instrumentation

:::tip
Use either OpenLLMetry or [OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry) instrumentation method per process. Running both can generate duplicate spans.
:::

| Category | OpenLLMetry |
|:--|:--|
| Overview | Open-source [Traceloop SDK](https://github.com/traceloop/openllmetry) built on OpenTelemetry. |
| Setup | Python: install the SDK and initialize it with `Traceloop.init()`. Node.js: register the OpenLLMetry instrumentation packages with the OpenTelemetry SDK. |
| Prompt and response capture | Enabled by default. |
| Best suited for | Broad provider and framework coverage with minimal code. |

## Tested providers and frameworks

The following providers and frameworks have been tested with OpenLLMetry. Any provider or framework that OpenLLMetry instruments and that emits `gen_ai.*` span attributes works with the app.

| Vendor | OpenLLMetry |
|:--|:--|
| Google Gemini | Yes |
| Groq | Yes |
| LangChain and LangGraph | Yes |
| LlamaIndex | Yes |
| Haystack | Yes |
| OpenAI and AI gateways: Helicone, OpenRouter, Braintrust | Yes |

## How to instrument your LLM application?

### Prerequisites

- Create a Sumo Logic [OTLP/HTTP source](/docs/send-data/hosted-collectors/http-source/otlp/) and copy its source URL. The URL contains the authentication token, so you do not need to set headers or API keys.
- Use Python 3.10 or later, or Node.js 22.15 or later.
- Use one virtual environment (Python) or one project (Node.js) per method. Do not install OpenTelemetry and OpenLLMetry instrumentation together.

### Instrument your application

You can use Python or Node.js to instrument your LLM application directly with OpenLLMetry. Each tab starts with its own exporter setup, which the examples in that tab assume has run first.

<Tabs
  values={[
    {label: 'Python', value: 'Python'},
    {label: 'Node.js', value: 'Node.js'},
  ]}>

  <TabItem value="Python">

  ### Set up the exporter for Python

  Do this once per application. Every example below assumes it has run first, so none of them repeats it.

  1. Set the following environment variables, along with your LLM provider's API key. Use the same source URL value as the OpenTelemetry method:
      ```
      export TRACELOOP_BASE_URL="<YOUR_SOURCE_URL>"

      export OTEL_SERVICE_NAME="<YOUR_SERVICE_NAME>"
      export OTEL_RESOURCE_ATTRIBUTES="deployment.environment=<YOUR_ENVIRONMENT>"
      export TRACELOOP_METRICS_ENABLED=false  # Sumo Logic drops OTLP histogram metrics, so send traces only
      ```

      `OTEL_SERVICE_NAME` becomes the service filter in the dashboards, and `deployment.environment` becomes the environment filter.

  2. Install the SDK:
  
      ```
      pip install "traceloop-sdk>=0.62.0"
      ```

  3. Initialize the SDK by adding the following code at the start of your application, before you import any LLM or framework library:

      ```
      import os
      from traceloop.sdk import Traceloop

      # Endpoint comes from TRACELOOP_BASE_URL. Service name and deployment.environment
      # come from OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES.
      Traceloop.init(
          app_name=os.getenv("OTEL_SERVICE_NAME"),
          api_endpoint=os.getenv("TRACELOOP_BASE_URL"),
          telemetry_enabled=False,  # don't send anonymous SDK usage data to Traceloop
      )
      ```

  4. Flush spans before the process exits. OpenLLMetry has no public `flush()`, but it registers the global provider:

      ```
      from opentelemetry import trace

      trace.get_tracer_provider().shutdown()
      ```
    
      In a long-running service, skip the shutdown call. Spans are sent in batches.

  <details>
    <summary>Google Gemini</summary>

    Traces content generation, including streamed calls, made with the [Google GenAI SDK](https://github.com/googleapis/python-genai) (`google-genai`), for both the Gemini Developer API and Vertex AI.

    Gemini spans use the operation name `generate_content`, not `chat`.

    **Install**:

    `pip install "traceloop-sdk>=0.62.0" google-genai`

    **Run the following code after the [Python exporter setup](#set-up-the-exporter-for-python)**:

    ```
    import os
    from google import genai

    client = genai.Client()  # reads GEMINI_API_KEY

    response = client.models.generate_content(
      model="gemini-2.5-flash",
      contents="What is 15 multiplied by 7?",
    )
    print(response.text)
    ```

    The provider is reported as `gcp.gen_ai`.

    **Additional resources**:
    - [OpenLLMetry Google Generative AI](https://github.com/traceloop/openllmetry/tree/main/packages/opentelemetry-instrumentation-google-generativeai)
    - [OpenLLMetry Python](https://www.traceloop.com/docs/openllmetry/getting-started-python)

  </details>

  <details>
    <summary>Groq</summary>

    Traces chat completions sent to [Groq](https://console.groq.com/docs/overview).

    **Install**:

    `pip install "traceloop-sdk>=0.62.0" groq`

    **Run the following code after the [Python exporter setup](#set-up-the-exporter-for-python)**:

    ```
    import os
    from groq import Groq

    client = Groq()  # reads GROQ_API_KEY

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": "What is 15 multiplied by 7?"}],
        max_tokens=100,
    )
    print(response.choices[0].message.content)
    ```

    Uses the native [Groq SDK](https://github.com/groq/groq-python), so the provider is reported correctly as `groq`.

    **Additional resources**:
    - [OpenLLMetry Groq](https://github.com/traceloop/openllmetry/tree/main/packages/opentelemetry-instrumentation-groq)
    - [OpenLLMetry Python](https://www.traceloop.com/docs/openllmetry/getting-started-python)

  </details>

  <details>
    <summary>LangChain and LangGraph</summary>

    Traces agents, chains, chat models, and tool calls. One package covers both LangChain and LangGraph. The example is a tool-calling agent: each run appears as a `LangGraph.workflow` span with `invoke_agent`, `execute_task`, `ChatOpenAI.chat`, and `execute_tool` child spans.

    **Install**:

    `pip install "traceloop-sdk>=0.62.0" "langchain<2" langchain-openai`

    **Run the following code after the [Python exporter setup](#set-up-the-exporter-for-python)**:

    ```
    import os
    from langchain_core.tools import tool
    from langchain_openai import ChatOpenAI
    from langchain.agents import create_agent

    @tool
    def multiply(a: int, b: int) -> int:
        """Multiply two integers."""
        return a * b

    agent = create_agent(ChatOpenAI(model="gpt-4o-mini"), tools=[multiply])  # reads OPENAI_API_KEY

    from traceloop.sdk.tracing import set_conversation_id

    set_conversation_id("session-123")  # sets gen_ai.conversation.id on the spans that follow
    result = agent.invoke({"messages": [("user", "What is 15 multiplied by 7?")]})
    print(result["messages"][-1].content)
    ```
    OpenLLMetry emits an `execute_task` span for each LangGraph node. A plain LangChain chain appears as a `RunnableSequence.workflow` span with `execute_task` and `ChatOpenAI.chat` child spans.

    LangGraph's `thread_id` does not set the conversation ID with OpenLLMetry. Call `set_conversation_id()` instead. For more information, see [Track conversations](#track-conversations-in-python-optional).
    
    **Additional resources**:
    - [OpenLLMetry LangChain](https://github.com/traceloop/openllmetry/tree/main/packages/opentelemetry-instrumentation-langchain)
    - [OpenLLMetry Python](https://www.traceloop.com/docs/openllmetry/getting-started-python)

  </details>

  <details>
    <summary>LlamaIndex</summary>

    Traces the LLM calls made by [LlamaIndex](https://docs.llamaindex.ai/) query engines and agents. Each query appears as an `openai.chat` span. OpenLLMetry does not emit separate retrieval spans; to trace retrieval, use the [OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry) method.

    **Install**:

    `pip install "traceloop-sdk>=0.62.0" llama-index-core llama-index-llms-openai llama-index-embeddings-openai`

    **Run the following code after the [Python exporter setup](#set-up-the-exporter-for-python)**:

    ```
    import os
    from llama_index.core import Document, Settings, VectorStoreIndex
    from llama_index.embeddings.openai import OpenAIEmbedding
    from llama_index.llms.openai import OpenAI

    Settings.llm = OpenAI(model="gpt-4o-mini")  # reads OPENAI_API_KEY
    Settings.embed_model = OpenAIEmbedding(model="text-embedding-3-small")

    index = VectorStoreIndex.from_documents([
        Document(text="Sumo Logic accepts OpenTelemetry traces over OTLP/HTTP."),
        Document(text="The AI Observability app reads gen_ai.* span attributes."),
    ])
    print(index.as_query_engine().query("How do I send LLM traces to Sumo Logic?"))
    ```

    **Additional resources**:
    - [OpenLLMetry LlamaIndex](https://github.com/traceloop/openllmetry/tree/main/packages/opentelemetry-instrumentation-llamaindex)
    - [OpenLLMetry Python](https://www.traceloop.com/docs/openllmetry/getting-started-python)    

  </details>

  <details>
    <summary>Haystack</summary>

    Traces [Haystack](https://docs.haystack.deepset.ai/) pipelines and the LLM calls their components make.

    **Install**:

    `pip install "traceloop-sdk>=0.62.0" "haystack-ai>=2.11,<3"`

    `haystack-ai` 3.x is not supported by the OpenLLMetry Haystack instrumentor.

    **Run the following code after the [Python exporter setup](#set-up-the-exporter-for-python)**:

    ```
    import os
    from haystack import Pipeline
    from haystack.components.builders import ChatPromptBuilder
    from haystack.components.generators.chat import OpenAIChatGenerator
    from haystack.dataclasses import ChatMessage

    pipeline = Pipeline()
    pipeline.add_component("prompt_builder", ChatPromptBuilder())
    pipeline.add_component("llm", OpenAIChatGenerator(model="gpt-4o-mini"))  # reads OPENAI_API_KEY
    pipeline.connect("prompt_builder.prompt", "llm.messages")

    result = pipeline.run({"prompt_builder": {
        "template": [ChatMessage.from_user("What is {{ a }} multiplied by {{ b }}?")],
        "template_variables": {"a": 15, "b": 7},
    }})
    print(result["llm"]["replies"][0].text)
    ```

    **Additional resources**:
    - [OpenLLMetry Haystack](https://github.com/traceloop/openllmetry/tree/main/packages/opentelemetry-instrumentation-haystack)
    - [OpenLLMetry Python](https://www.traceloop.com/docs/openllmetry/getting-started-python)

  </details>

  <details>
    <summary>OpenAI and AI gateways</summary>

    Traces calls made with the [OpenAI Python SDK](https://github.com/openai/openai-python), directly or through an OpenAI-compatible gateway. To use a gateway, set `base_url` to it.

    The provider is reported as `openai`. Use the **Gateway/API Base Distribution** panel, which reads `server.address`, to split traffic by gateway.

    **Related sources**:
    - [Helicone](https://docs.helicone.ai/)
    - [OpenRouter](https://openrouter.ai/docs/quickstart)
    - [Braintrust](https://www.braintrust.dev/docs/guides/proxy)

    **Install**:

    `pip install "traceloop-sdk>=0.62.0" openai`

    **Run the following code after the [Python exporter setup](#set-up-the-exporter-for-python)**:

    ```
    import os
    from openai import OpenAI

    # Pick your gateway's base URL and key:
    #   Helicone   https://gateway.helicone.ai/api/v1   (plus a Helicone-Auth header)
    #   OpenRouter https://openrouter.ai/api/v1
    #   Braintrust https://api.braintrust.dev/v1/proxy
    client = OpenAI(api_key=os.environ["OPENROUTER_API_KEY"], base_url="https://openrouter.ai/api/v1")

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": "What is 15 multiplied by 7?"}],
        max_tokens=100,
    )
    print(response.choices[0].message.content)
    ```

    For Helicone, also pass the Helicone key and the provider to forward to:

    ```
    client = OpenAI(
        api_key=os.environ["OPENROUTER_API_KEY"],
        base_url="https://gateway.helicone.ai/api/v1",
        default_headers={
            "Helicone-Auth": f"Bearer {os.environ['HELICONE_API_KEY']}",
            "Helicone-Target-Url": "https://openrouter.ai",
        },
    )
    ```

    **Additional resources**:
    - [OpenLLMetry Python](https://www.traceloop.com/docs/openllmetry/getting-started-python)

  </details>

  ### Track conversations in Python (optional)

  The Conversation Analytics dashboard and the `conversation_id` filter require `gen_ai.conversation.id` on each LLM span. Use one ID for every call in the same chat or session. Do not include personal data.

  Import `set_conversation_id` from `traceloop.sdk.tracing`, then call `set_conversation_id("<ID>")` before your LLM calls.

  ### Other providers in Python (optional)

  If OpenLLMetry does not cover your provider, call `Traceloop.init()` as in the [Python exporter setup](#set-up-the-exporter-for-python), and then set the `gen_ai.*` attributes on your own span:

  ```
  from opentelemetry import trace

  tracer = trace.get_tracer(__name__)

  with tracer.start_as_current_span("chat my-model", kind=trace.SpanKind.CLIENT) as span:
      span.set_attribute("gen_ai.operation.name", "chat")
      span.set_attribute("gen_ai.provider.name", "my-provider")
      span.set_attribute("gen_ai.request.model", "my-model")
      response = call_my_model(prompt)
      span.set_attribute("gen_ai.usage.input_tokens", response.input_tokens)
      span.set_attribute("gen_ai.usage.output_tokens", response.output_tokens)
      span.set_attribute("gen_ai.response.finish_reasons", [response.finish_reason])
  ```

  For every attribute, see [GenAI client spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md) and [GenAI agent spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md).

  </TabItem>

  <TabItem value="Node.js">

  ### Set up the exporter for Node.js

  Do this once per application. Every example below assumes it has run first. In Node.js, OpenLLMetry is a set of instrumentation packages that you register with the OpenTelemetry SDK. There is no `Traceloop.init()`.

  1. Set the following environment variables, along with your LLM provider's API key:

      ```
      export OTEL_EXPORTER_OTLP_ENDPOINT="<YOUR_SOURCE_URL>"

      export OTEL_SERVICE_NAME="<YOUR_SERVICE_NAME>"
      export OTEL_RESOURCE_ATTRIBUTES="deployment.environment=<YOUR_ENVIRONMENT>"
      ```

      `OTEL_SERVICE_NAME` becomes the service filter in the dashboards, and `deployment.environment` becomes the environment filter.

  2. Install the OpenTelemetry SDK. Use these versions, because the OpenLLMetry packages need the 3.x SDK line:

      ```
      npm install @opentelemetry/api@1.10.0 @opentelemetry/sdk-trace@3.1.1 \
        @opentelemetry/context-async-hooks@3.1.1 @opentelemetry/core@3.1.1 \
        @opentelemetry/resources@3.1.1 @opentelemetry/exporter-trace-otlp-proto@0.301.2 \
        @opentelemetry/instrumentation@0.301.2
      ```

  3. Add the following code at the start of your application, before you load any LLM or framework library. These packages patch a library when it is first loaded, so a client created earlier is not traced:

      ```
      const { trace, context, propagation } = require("@opentelemetry/api");
      const { TracerProvider, BatchSpanProcessor } = require("@opentelemetry/sdk-trace");
      const { AsyncLocalStorageContextManager } = require("@opentelemetry/context-async-hooks");
      const { CompositePropagator, W3CTraceContextPropagator, W3CBaggagePropagator } = require("@opentelemetry/core");
      const { OTLPTraceExporter } = require("@opentelemetry/exporter-trace-otlp-proto");
      const { detectResources, envDetector } = require("@opentelemetry/resources");
      const { registerInstrumentations } = require("@opentelemetry/instrumentation");

      // Prompts and responses are captured by default. Set TRACELOOP_TRACE_CONTENT=false to turn them off.
      const traceContent = process.env.TRACELOOP_TRACE_CONTENT !== "false";

      // Endpoint, service.name and deployment.environment come from the
      // OTEL_EXPORTER_OTLP_ENDPOINT, OTEL_SERVICE_NAME and OTEL_RESOURCE_ATTRIBUTES env vars.
      const provider = new TracerProvider({
        resource: detectResources({ detectors: [envDetector] }),
        spanProcessors: [new BatchSpanProcessor({ exporter: new OTLPTraceExporter() })],
      });
      trace.setGlobalTracerProvider(provider);
      context.setGlobalContextManager(new AsyncLocalStorageContextManager().enable()); // spans nest through async calls
      propagation.setGlobalPropagator(new CompositePropagator({ propagators: [new W3CTraceContextPropagator(), new W3CBaggagePropagator()] }));
      ```

  4. Flush spans before the process exits. This matters for short-lived scripts:

      ```
      await provider.shutdown();
      ```

      In CommonJS, top-level `await` fails when this snippet runs on its own. Call it from inside an async function, as the examples below do. Alternatively, use this form:

      ```
      provider.shutdown().then(() => process.exit(0));
      ```

      In a long-running service, skip the shutdown call. Spans are sent in batches.

  Each example below starts with a `registerInstrumentations` call that you add after this setup and before you load the library.

  <details>
    <summary>Google Gemini</summary>

    Traces content generation, including streamed calls and chats, made with the [Google GenAI SDK](https://github.com/googleapis/js-genai) (`@google/genai`).

    Only `@google/genai` 1.x is supported. Version 2.0 and later, and the older `@google/generative-ai` package, produce no spans.

    **Install**:

    `npm install @traceloop/instrumentation-google-generativeai@0.27.0 "@google/genai@1"`

    **Run the following code after the [Node.js exporter setup](#set-up-the-exporter-for-nodejs)**:

    ```
    const { GenAIInstrumentation } = require("@traceloop/instrumentation-google-generativeai");
    registerInstrumentations({ instrumentations: [new GenAIInstrumentation({ traceContent })] });

    const { GoogleGenAI } = require("@google/genai");
    const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

    (async () => {
      const response = await ai.models.generateContent({
        model: "gemini-3.5-flash-lite",
        contents: "What is 15 multiplied by 7?",
      });
      console.log(response.text);
      await provider.shutdown();
    })();
    ```

    Gemini spans use the operation name `generate_content`, not `chat`. The provider is reported as `gcp.gen_ai`. Embedding calls (`embedContent`) are not traced.

    **Additional resources**:
    - [OpenLLMetry Google Generative AI](https://github.com/traceloop/openllmetry-js/tree/main/packages/instrumentation-google-generativeai)
    - [OpenLLMetry JavaScript](https://www.traceloop.com/docs/openllmetry/getting-started-nextjs)

  </details>

  <details>
    <summary>Groq</summary>

    There is no OpenLLMetry package for the native `groq-sdk`, so calls made with it are not traced. Use one of these instead:

    - Call Groq through LangChain with `ChatGroq` (`@langchain/groq`). The LangChain and LangGraph example below traces it with no other change.
    - Call Groq's OpenAI-compatible endpoint with the OpenAI SDK, `https://api.groq.com/openai/v1`. See the OpenAI and AI gateways example below.

    **Additional resources**:
    - [OpenLLMetry JavaScript](https://www.traceloop.com/docs/openllmetry/getting-started-nextjs)

  </details>

  <details>
    <summary>LangChain and LangGraph</summary>

    Traces chains, chat models, and tool calls. One package covers both LangChain and LangGraph, and it works with any provider package that LangChain wraps, such as `@langchain/openai`, `@langchain/anthropic`, and `@langchain/groq`. The example is a tool-calling agent: each run produces `workflow` spans, a `chat` span for each model call, and an `execute_tool` span for each tool call.

    **Install**:

    `npm install @traceloop/instrumentation-langchain@0.27.0 @langchain/core @langchain/openai @langchain/langgraph zod`

    **Run the following code after the [Node.js exporter setup](#set-up-the-exporter-for-nodejs)**:

    ```
    const { LangChainInstrumentation } = require("@traceloop/instrumentation-langchain");
    registerInstrumentations({ instrumentations: [new LangChainInstrumentation({ traceContent })] });

    const { ChatOpenAI } = require("@langchain/openai");
    const { tool } = require("@langchain/core/tools");
    const { createReactAgent } = require("@langchain/langgraph/prebuilt");
    const { z } = require("zod");

    const multiply = tool(async ({ a, b }) => String(a * b), {
      name: "multiply",
      description: "Multiply two numbers.",
      schema: z.object({ a: z.number(), b: z.number() }),
    });

    const agent = createReactAgent({ llm: new ChatOpenAI({ model: "gpt-4o-mini" }), tools: [multiply] }); // reads OPENAI_API_KEY

    (async () => {
      const result = await agent.invoke({ messages: [{ role: "user", content: "What is 15 multiplied by 7?" }] });
      console.log(result.messages.at(-1).content);
      await provider.shutdown();
    })();
    ```

    A plain LangChain chain appears as `workflow` spans for each step and a `chat <model>` span for the model call.

    Tool spans are named `execute_tool DynamicStructuredTool`, not after your tool. The package does not set `gen_ai.conversation.id`, and LangGraph's `thread_id` does not set it either, so the Conversation Analytics dashboard has nothing to group by.

    Do not also enable the OpenAI instrumentation in the same process. A `ChatOpenAI` call can then produce two `chat` spans and count its tokens twice.

    **Additional resources**:
    - [OpenLLMetry LangChain](https://github.com/traceloop/openllmetry-js/tree/main/packages/instrumentation-langchain)
    - [OpenLLMetry JavaScript](https://www.traceloop.com/docs/openllmetry/getting-started-nextjs)

  </details>

  <details>
    <summary>LlamaIndex</summary>

    Traces [LlamaIndex.TS](https://ts.llamaindex.ai/) query engines and chat engines. Each query appears as a `retriever_query_engine.query` workflow span with `retrieve`, `synthesize`, and `chat` child spans. Each chat turn appears as a `context_chat_engine.chat` span.

    **Install**:

    `npm install @traceloop/instrumentation-llamaindex@0.27.0 llamaindex @llamaindex/openai`

    **Run the following code after the [Node.js exporter setup](#set-up-the-exporter-for-nodejs)**:

    ```
    const { LlamaIndexInstrumentation } = require("@traceloop/instrumentation-llamaindex");
    registerInstrumentations({ instrumentations: [new LlamaIndexInstrumentation({ traceContent })] });

    const { Document, Settings, VectorStoreIndex } = require("llamaindex");
    const { OpenAI, OpenAIEmbedding } = require("@llamaindex/openai");

    Settings.llm = new OpenAI({ model: "gpt-4o-mini" }); // reads OPENAI_API_KEY
    Settings.embedModel = new OpenAIEmbedding({ model: "text-embedding-3-small" });

    (async () => {
      const index = await VectorStoreIndex.fromDocuments([
        new Document({ text: "Sumo Logic accepts OpenTelemetry traces over OTLP/HTTP." }),
        new Document({ text: "The AI Observability app reads gen_ai.* span attributes." }),
      ]);
      const answer = await index.asQueryEngine().query({ query: "How do I send LLM traces to Sumo Logic?" });
      console.log(String(answer.response));
      await provider.shutdown();
    })();
    ```

    The embedding calls made while building the index are not traced. Only the query-time embedding is. Calls made through the Groq provider are reported with the provider `openai`.

    **Additional resources**:
    - [OpenLLMetry LlamaIndex](https://github.com/traceloop/openllmetry-js/tree/main/packages/instrumentation-llamaindex)
    - [OpenLLMetry JavaScript](https://www.traceloop.com/docs/openllmetry/getting-started-nextjs)

  </details>

  <details>
    <summary>OpenAI and AI gateways</summary>

    Traces chat completions and Responses API calls made with the [OpenAI Node.js SDK](https://github.com/openai/openai-node), directly or through an OpenAI-compatible gateway. To use a gateway, set `baseURL` to it.

    Only `openai` 4.x to 6.x is supported. Version 7 and later produces no spans.

    **Related sources**:
    - [OpenRouter](https://openrouter.ai/docs/quickstart)
    - [Groq](https://console.groq.com/docs/openai)
    - [xAI](https://docs.x.ai/)

    **Install**:

    `npm install @traceloop/instrumentation-openai@0.27.0 "openai@6"`

    **Run the following code after the [Node.js exporter setup](#set-up-the-exporter-for-nodejs)**:

    ```
    const { OpenAIInstrumentation } = require("@traceloop/instrumentation-openai");
    registerInstrumentations({ instrumentations: [new OpenAIInstrumentation({ traceContent, enrichTokens: false })] });

    const OpenAI = require("openai");

    // Pick your gateway's base URL and key:
    //   OpenRouter https://openrouter.ai/api/v1
    //   Groq       https://api.groq.com/openai/v1
    //   xAI        https://api.x.ai/v1
    const client = new OpenAI({ apiKey: process.env.OPENROUTER_API_KEY, baseURL: "https://openrouter.ai/api/v1" });

    (async () => {
      const response = await client.chat.completions.create({
        model: "openai/gpt-4o-mini",
        messages: [{ role: "user", content: "What is 15 multiplied by 7?" }],
        max_tokens: 100,
      });
      console.log(response.choices[0].message.content);
      await provider.shutdown();
    })();
    ```

    The provider is reported as `openai` for every gateway, and the spans do not carry `server.address`, so the **Gateway/API Base Distribution** panel cannot split traffic by gateway.

    This package does not trace embedding calls or failed calls, such as an unknown model, and streamed calls report no token usage. To trace those, use the [OpenTelemetry](/docs/integrations/aiml/ai-observability/instrument-your-llm-application-with-opentelemetry) method.

    **Additional resources**:
    - [OpenLLMetry OpenAI](https://github.com/traceloop/openllmetry-js/tree/main/packages/instrumentation-openai)
    - [OpenLLMetry JavaScript](https://www.traceloop.com/docs/openllmetry/getting-started-nextjs)

  </details>

  ### Track conversations in Nodejs (optional)

  The Conversation Analytics dashboard and the `conversation_id` filter require `gen_ai.conversation.id` on each LLM span. Use one ID for every call in the same chat or session. Do not include personal data.

  The Node.js instrumentation packages do not set this attribute. To add it, make these two changes to the [Node.js exporter setup](#set-up-the-exporter-for-nodejs):

  1. Add a context key and a helper, before you create the `TracerProvider`:

      ```
      const { createContextKey } = require("@opentelemetry/api");

      const CONVERSATION_KEY = createContextKey("conversation_id");
      const runWithConversation = (id, fn) => context.with(context.active().setValue(CONVERSATION_KEY, id), fn);
      ```

  2. Add a span processor to the `spanProcessors` list. It copies the ID onto every span that starts inside `runWithConversation`:

      ```
      spanProcessors: [
        {
          onStart(span, ctx) {
            const id = ctx.getValue(CONVERSATION_KEY);
            if (id) span.setAttribute("gen_ai.conversation.id", id);
          },
          onEnd() {},
          forceFlush: () => Promise.resolve(),
          shutdown: () => Promise.resolve(),
        },
        new BatchSpanProcessor({ exporter: new OTLPTraceExporter() }),
      ],
      ```

  Then wrap the calls that belong to one conversation:

  ```
  await runWithConversation("session-123", async () => {
    // every LLM call in here, including the ones LangChain or LlamaIndex make internally,
    // gets gen_ai.conversation.id = "session-123"
    await agent.invoke({ messages: [{ role: "user", content: "What is 15 multiplied by 7?" }] });
  });
  ```

  Spans created outside the wrapper have no conversation ID. LangGraph's `thread_id` does not set it either.

  ### Other providers in Nodejs (optional)

  If OpenLLMetry does not cover your provider or SDK, create a span yourself with the `@opentelemetry/api` tracer, which the [Node.js exporter setup](#set-up-the-exporter-for-nodejs) already installs, and set the `gen_ai.*` attributes on it:

  ```
  const { trace, SpanKind } = require("@opentelemetry/api");

  const tracer = trace.getTracer("my-app");

  const response = await tracer.startActiveSpan("chat my-model", { kind: SpanKind.CLIENT }, async (span) => {
    span.setAttribute("gen_ai.operation.name", "chat");
    span.setAttribute("gen_ai.provider.name", "my-provider");
    span.setAttribute("gen_ai.request.model", "my-model");
    try {
      const response = await callMyModel(prompt);
      span.setAttribute("gen_ai.usage.input_tokens", response.inputTokens);
      span.setAttribute("gen_ai.usage.output_tokens", response.outputTokens);
      span.setAttribute("gen_ai.response.finish_reasons", [response.finishReason]);
      return response;
    } catch (err) {
      span.recordException(err);
      span.setStatus({ code: 2, message: String(err) }); // 2 = ERROR
      throw err;
    } finally {
      span.end();
    }
  });
  ```

  For every attribute, see [GenAI client spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md) and [GenAI agent spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md).

  </TabItem>
</Tabs>


## Optional settings

### Capture prompts and responses

:::info
Prompts and responses can contain personal data, credentials, or regulated data. Review your data-handling policies before you capture them in production.
:::

Content is the text your application exchanges with the model:
* Prompts and system instructions.
* Model responses.
* Tool call arguments and results.

Only the **Prompt and Response Analytics** dashboard and the tool input and output panels use content. All other panels work without it.

OpenLLMetry captures content by default. To turn it off, set `TRACELOOP_TRACE_CONTENT=false`. See [OpenLLMetry privacy](https://www.traceloop.com/docs/openllmetry/privacy/traces).

## Verify data collection

Run your application, send a few requests, and then run this log search in Sumo Logic:

`_index=_trace_spans service="<YOUR_SERVICE_NAME>"`

Within a few minutes, you should see one row per provider, model, and operation. Then open any AI Observability dashboard and select your service in the `service` filter.

## Additional resources

- [OpenLLMetry documentation](https://www.traceloop.com/docs/openllmetry/introduction)
