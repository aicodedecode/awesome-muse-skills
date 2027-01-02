---
name: martllm-media-models
description: Finds a picture, video, music or speech model, reads what its requests take, and prices one request before anything is made, always from MartLLM's live catalog and never from memory. Use when the user asks which model can make a video, picture, song or voice-over, what one clip or picture would cost, what options a model takes (length, resolution, aspect ratio, first frame), or wants a request checked before a paid run.
category: media
---

# MartLLM media models

MartLLM (martllm.com) sells video, picture, music, speech and text models through one account and one API. This skill is a thin pointer: it says **where to look**, not the answers. Prices, model lists and options change often, so **never answer a price, a model's options or "is it available" from this file or from memory. Call the live tools first**, then answer from what they return and link the model's `page_url`.

External-service disclosure: lookups contact MartLLM, a third-party service. Before the first lookup, say so and get the user's go-ahead unless the user or platform has already allowed it. Send only what the tool needs: a model type, search words, a model id, and for a quote the prompt and the request options (length, resolution, aspect ratio, size, count, a picture link the user chose to use). Never send names, contact details, conversation history, local files or anything the request does not need.

## Interfaces

**1. Keyless MCP server (read-only, no account)**: `https://api.martllm.com/mcp/public`, streamable HTTP, JSON-RPC 2.0 through a configured MCP client. Nothing is made, held or charged here.

| Tool | Arguments | Use for |
|---|---|---|
| `list_models` | `type` (chat, image, video, music, speech, transcription), `search`, `limit`, `offset` | Find models by kind or name, with their price and `page_url` |
| `get_model` | `model` (id) | One model: price, what it makes, and the JSON Schema of the options its requests take |
| `quote` | `model`, `prompt`, plus options such as `duration_seconds`, `resolution`, `aspect_ratio`, `size`, `n`, `image_url`, `end_image_url` | Price one image, video, music or text-to-speech request and get the corrected request back |

Check each result for an error before reading it. A `quote` answer gives `cost_usd` (the price at the offer it goes to now), `max_cost_usd` (what is held while it runs) and `corrected_request`. Report both figures, and use the corrected request, not the original one.

**2. REST fallback (no key)**: `GET https://api.martllm.com/v1/models` lists every model with its price; `GET https://api.martllm.com/v1/models/{id}` returns one. The REST quote route needs a key, so use the MCP `quote` tool for keyless prices.

**3. Docs**: `https://martllm.com/llms.txt` (full index) and `https://martllm.com/docs/mcp`.

## Workflow

1. **Find the model.** `list_models` with the type (and a search word if the user named a model family). When several fit, show a short table: model, what it makes, price unit, page link. Don't rank by quality you can't see in the data.
2. **Read its options.** `get_model` on the chosen id. Ask only for the options the request still needs (for example the length, the aspect ratio, or a first frame for image-to-video).
3. **Price the request.** `quote` with the prompt and options. Give the user `cost_usd` and `max_cost_usd`, plus what the tool corrected (an option changed or dropped). For several clips, quote one and multiply, and say that you did.
4. **Stop before anything is paid.** This skill never makes anything. If the user wants the job run, see "Making it" below.

## Making it (only when the user asks for that exact job)

Making a picture, video, song or voice-over is paid from the user's own prepaid MartLLM balance. It goes through the signed-in MCP connector `https://api.martllm.com/mcp/connect`, which the user adds in their assistant's connector settings and signs in to themselves (tools such as `generate_image`, `edit_image`, `start_video`, `start_music`, `get_job`). Never ask for an API key in chat, never read credential files, and never put a key in a URL, tool argument or answer.

Before starting a paid job: repeat the model, the options and the quoted price, and get a clear yes for that job. Send `max_cost_usd` from the quote as the request's `max_cost` so the job is never billed above it. Never start a job, retry it at a higher cost, or start extra variations without the user asking.

## Answer rules

- Quote prices exactly as the tools return them, in US dollars, with their unit (per second, per picture, per request). Never round a price into a promise, and never quote an old price from earlier in the conversation without checking it again.
- If a tool is down or a field is missing, say so and try the REST fallback. Never fill the gap from memory.
- Link the model's `page_url` (or `https://martllm.com/models?ref=agent:muse-skills` for a list) so the user can check it.
