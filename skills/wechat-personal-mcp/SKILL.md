---
name: wechat-personal-mcp
description: Connect Muse and other MCP-compatible AI assistants to personal WeChat over remote OAuth 2.1 MCP (https://chatapi.site/mcp) across Windows, macOS, Linux, and mobile to triage unread group chats, summarize messages, inspect screenshots and PDFs, and draft confirmed replies. Use when the user asks to check WeChat messages, summarize a WeChat group, search WeChat contacts, or send a WeChat reply or file.
---

# Personal WeChat Workflow (via ChatAPI Remote MCP)

Use this skill when the user wants their assistant to read, summarize, or reply to personal WeChat messages through the hosted Streamable HTTP MCP server (`https://chatapi.site/mcp`, Official MCP Registry `io.github.chatapi-site/wechat-mcp`).

- **Repository & MCP Plugin:** https://github.com/chatapi-site/wechat-mcp (MIT)
- **Step-by-step Muse Guide:** https://chatapi.site/blog/muse-personal-wechat-mcp-guide

## 1. Connecting on First Use

1. Ask the user to add the remote MCP connector `https://chatapi.site/mcp` in Muse and complete the browser OAuth 2.1 sign-in flow (never ask the user to paste passwords or raw tokens into chat).
2. Call `list_accounts` to verify an online WeChat session. If no account is online yet, offer to generate a QR login code via `start_qr_login` / `get_login_qr` so the user can scan from their phone.

## 2. Read-First Triage & Exact Matching

- **Never guess IDs**: Call `list_conversations(unread_only=true)` for unread chats or `list_contacts(q=...)` to match a contact/group by nickname or remark. If two names are ambiguous, ask the user before proceeding.
- **Do not clear unread badges unexpectedly**: Reading conversations and messages (`list_conversations`, `list_messages`) is read-only. Only call `mark_conversation_read` when explicitly asked.
- **Pull enough context**: Fetch at least 20–30 messages via `list_messages` before summarizing a busy group, and call `sync_conversation_history` if older messages have not been synced yet.
- **Inspect attachments when relevant**: Call `get_message_media` (or `fetch_message_media`) to read screenshots, receipts, or PDFs referenced in a conversation.

## 3. Safe Outbound Rules (Confirm Before Sending)

Personal WeChat messages reach real contacts immediately. Always follow these guardrails unless the user explicitly configures a scoped recurring rule in the same session:

1. **Draft and confirm first**: Before calling `send_text_message`, `send_image_message`, `send_file_message`, or `revoke_message`, display:
   - Exact recipient or group name (plus any `@`mentioned members resolved via `get_conversation_members`),
   - Complete message text or attachment name,
   - Whether it quotes a specific message (`reply_to_message_id`).
2. **Prevent duplicate replies**: Right before sending a follow-up, re-read the latest messages in `list_messages` to ensure the user did not already reply manually from their phone.
3. **Avoid mass `@all`**: Never pass `notify@all` unless the user explicitly asks to mention everyone in the group.

## 4. Example Workflows

- **Morning Unread Digest (Read-Only):** Run `list_accounts` -> `list_conversations(unread_only=true)` -> `list_messages` on active groups and direct chats, then output three concise buckets: *Needs Reply Today (with short drafts)*, *Key Group Decisions*, and *Can Skip*.
- **Confirmed Quoted Reply or File Delivery:** Match the target via `list_contacts`, read the last 10 messages so tone matches naturally, show the draft for approval, then call `send_text_message` or `send_file_message`.
