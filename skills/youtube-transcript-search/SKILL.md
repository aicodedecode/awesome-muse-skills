---
name: youtube-transcript-search
description: "Search YouTube and podcast transcripts for exact timestamped quotes, speakers, sponsors, and video passages via the Arcmira MCP server. Use when the user asks what a YouTube video, channel, or podcast said about a topic, wants a timestamped quote, or wants a transcript window."
category: research
---

# YouTube Transcript Search (Arcmira)

Search spoken transcripts across YouTube videos and podcasts, pull exact timestamped quotes with speaker labels when available, and read transcript windows from a single video link.

Adapted from the Apache-2.0 Arcmira skill library by Arcmira:
https://github.com/arcmira/mcp

## When to use

- The user asks what a YouTube channel, podcast, or guest said about a topic or phrase.
- The user wants an exact quote with the video title, date, speaker, and timestamped link.
- The user pastes a YouTube URL and asks for a transcript window or summary grounded in the spoken words.
- The user wants to check which brands sponsor a show or where a product was mentioned on air.

## Connection prerequisite

Connect the hosted Arcmira MCP server in your assistant's MCP connector settings (OAuth or platform credential store; never paste API keys into chat):

- MCP URL: `https://mcp.arcmira.com/mcp`
- Docs: https://arcmira.com/docs/mcp-server

## Workflow

1. Call `arcmira_describe` once if tool arguments are not yet loaded in the session.
2. Choose the narrowest read tool:
   - Use `arcmira_youtube_search` for a direct phrase or topic search across indexed videos.
   - Use `arcmira_youtube_transcript` for a single YouTube video URL or 11-character video ID, passing a `start` and `end` second window when the user only needs one segment.
   - Use `arcmira_execute_read` when you need to resolve a channel or speaker ID first with `arcmira.resolve` and then filter a search by `channelIds` or `speakerIds`.
3. Default to the last 90 days when the user does not specify a date range.
4. Keep reads bounded: pass explicit `limit` and time windows so you only pull the passages needed.

## Output rules

- Quote spoken words verbatim inside quotation marks; never paraphrase inside quotes.
- Include the show or channel name, video title, publication date, and timestamped watch link returned by the tool.
- Only name a speaker when the returned passage or transcript identifies that speaker.
- If a query returns zero matches, report that clearly alongside the `as_of` date rather than answering from memory.

## Usage notes

- Free accounts include 600 credits a month with no card required.
- Paid reads use credits from your plan, then your on-demand budget configured in the Arcmira dashboard; no tool call takes a spending amount.
- On-demand transcription for unindexed videos requires `arcmira_execute_write`; confirm with the user before starting any write or monitor action.
