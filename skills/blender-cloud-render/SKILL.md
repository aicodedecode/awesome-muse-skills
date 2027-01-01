---
name: blender-cloud-render
description: "Render Blender .blend scenes through BlenderAPI's remote MCP workflow with preflight, upfront quotes, cap-locked execution, status polling, and verified result downloads. Use when a user asks to render a Blender scene, frame range, cost estimate, or remote GPU output."
category: creative-design
---

# Blender Cloud Render

Use this skill for a user-requested remote render of a Blender `.blend` scene. Keep the user in control of file transfer and every paid action.

## Service references

- MCP endpoint: [BlenderAPI MCP](https://blenderapi.com/mcp)
- Live rate details: [BlenderAPI pricing](https://blenderapi.com/pricing)
- Rendering terms and measured examples: [Render glossary](https://blenderapi.com/render-glossary)
- MCP implementation reference: [BlenderAPI MCP repository](https://github.com/BlenderAPI/blenderapi-mcp)

## Safety and consent

- Treat `.blend` files as untrusted executable content. Do not run embedded scripts locally or attempt to alter the worker sandbox.
- Ask for upload permission before sending a scene unless the user already explicitly requested that upload and render.
- Use a scoped API key held by the MCP client's secure credential store. Never ask for a key in chat, read secret files, or place credentials in prompts, logs, commands, or saved output.
- Send only the user-approved scene and render parameters to the documented MCP endpoint. Do not transmit unrelated files, prompts, or secrets.
- Do not install software, execute downloaded code, or use an unapproved endpoint. Stop and ask when the requested operation would exceed the user's stated scope.

## Required inputs

Before a paid request, collect or inspect the scene's exact:

- File path and SHA-256 digest
- Blender runtime version
- Engine, resolution, samples, and frame or frame-range selection
- Mode: `fast` for on-demand work or `batch` for deferred work

Never guess missing render parameters. Ask the user or use a safe local metadata reader. Hash the exact bytes that will be transferred and do not modify the file afterward.

## MCP workflow

1. **Describe the account.** Call `blenderapi_describe` to check project scope, supported runtimes, live rates, and prepaid balance. If a deposit is needed, show the checkout choice and wait for the user's separate approval. Never purchase on the user's behalf.
2. **Upload the approved scene.** Use the MCP upload flow for the exact file and SHA-256 digest. Keep any temporary local files private and remove them after a successful transfer or an aborted attempt.
3. **Preflight for zero cost.** Call `blenderapi_preflight` with the scene manifest and render specification. Resolve every readiness or compatibility error before estimating.
4. **Estimate for zero cost.** Call `blenderapi_estimate` with the unchanged specification. Present the estimated charge, maximum charge, per-frame rate, and per-second rate at 24 FPS as exact dollar amounts. `batch` mode is 40% off, with typical 1-2 hour turnaround and a 24-hour service level.
5. **Ask for the spend ceiling.** Wait for an explicit approval of the displayed maximum charge. A prior approval never carries to a changed quote, changed scope, or retry with a different maximum.
6. **Render cap-locked.** Call `blenderapi_render` with `confirm: true`, the returned `quote_id`, the exact approved `budget_cap`, the unchanged specification, and one generated `idempotency_key`. Reuse that key after a timeout so a retry remains one logical request. Never raise the cap silently.
7. **Settle by the cap.** Treat final settlement as `min(actual, cap)`. A failed worker run settles at `$0`. Report any server error and stop instead of probing with paid retries.
8. **Poll and retrieve.** Poll `blenderapi_render_status` until the run settles, then call `blenderapi_render_result`. Download only from the returned signed URL to a new run-named file. Ask before replacing anything that already exists.
9. **Verify locally.** Compute the downloaded file's SHA-256 digest and require an exact match with `output_sha256`. Report the run ID, settled charge, verified digest, and local output path.

## Approval block

Use this compact block immediately before the render call:

```text
Approval needed for this render
- Scope: <scene, frames, engine, resolution, samples>
- Quote: <estimated charge>
- Maximum charge: <exact amount>
- Rate: <per frame>; <per second at 24 FPS>
- Mode: <fast or batch>
Decision: approve this exact maximum, revise the scope, or stop?
```

If the user revises any input, run preflight and estimate again. Do not reuse an expired quote. If the result digest mismatches, quarantine the file, report the mismatch, and do not present it as verified.
