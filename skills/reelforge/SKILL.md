---
name: reelforge
description: Turn a topic into a finished short video (MP4) locally with ReelForge, an open-source deterministic pipeline (script, storyboard, assets, voiceover, captions, render). Runs fully offline with zero API keys and zero cost by default; same topic and seed reproduce the same video. Use when the user asks to make, generate, or batch-produce a short video, explainer video, or vertical 9:16 clip from a topic, or wants a reproducible local alternative to cloud AI video generators. 适用于：用一个主题生成短视频、批量做口播/讲解视频、竖屏视频、离线零成本出片。
license: MIT
compatibility: Requires Python 3.11+ and ffmpeg on PATH. Default offline mode needs no network and no API keys.
metadata:
  author: timyan7826-stack
  version: "0.3.0"
  homepage: https://github.com/timyan7826-stack/reelforge
---

# ReelForge — topic in, MP4 out, locally

ReelForge is an open-source (MIT) short-video pipeline that runs on the
user's own machine: **script → storyboard → assets → voiceover → captions →
render**, ending in a ready-to-post `final.mp4`. It is deterministic — the
same topic and seed produce the same video — and every run writes a
`manifest.json` and `cost-report.json` so the result is auditable.

## Honest limits — read before promising anything

- The default offline mode costs **$0 and needs no API keys**, but be clear
  about what it produces: a template-written script, generated placeholder
  background images, and silent placeholder narration with burned-in
  captions. It proves the pipeline end to end; it is not a polished
  AI-generated video.
- ReelForge does **not** generate AI video footage. Scenes are still images
  (placeholder, stock photos, or the user's own local images) with captions,
  transitions, and optional background music, composited by ffmpeg.
- Real script writing and real voiceover are opt-in upgrades that need the
  user's own OpenAI-compatible API key (see `references/config-recipes.md`).
  Never ask the user to paste a key into chat; point them at the config file
  or the `OPENAI_API_KEY` environment variable.
- If the user wants cinematic AI-generated clips or character consistency,
  say so plainly and suggest a cloud video model instead. This skill is for
  reproducible, batch-friendly, zero-cost local production.

## How to run it

One command does everything — it locates or clones ReelForge, writes an
offline config, runs the pipeline, and prints the finished video path:

```bash
python3 scripts/make_video.py --topic "How transistors work"
```

Useful options:

```bash
# Vertical 9:16 for Shorts / Reels / 抖音
python3 scripts/make_video.py --topic "为什么天空是蓝色的" --vertical

# Real photos instead of placeholders (free, no key, needs network)
python3 scripts/make_video.py --topic "The history of the internet" --assets picsum

# The user's own images as scene backgrounds
python3 scripts/make_video.py --topic "产品介绍" --assets local --assets-dir ~/Pictures/product

# Reproducible rerun: same seed, same video
python3 scripts/make_video.py --topic "How transistors work" --seed 42
```

Requirements: Python ≥ 3.11 and `ffmpeg` on PATH. ReelForge itself has zero
Python dependencies, so there is nothing to pip-install. If ffmpeg is
missing, tell the user to install it (e.g. `brew install ffmpeg`,
`sudo apt install ffmpeg`, or `winget install ffmpeg`) and stop — do not
try to work around it.

If the user already has a ReelForge checkout or their own `config.toml`,
pass it through instead of generating one:

```bash
python3 scripts/make_video.py --topic "..." --repo ~/reelforge
python3 scripts/make_video.py --topic "..." --config ~/my-config.toml
```

## Batch production

For many videos in one consistent style, write one topic per line and use
ReelForge's batch command from inside the checkout:

```bash
cd <reelforge-checkout>
python3 -m reelforge batch -c config.toml --topics-file topics.txt
```

## What to report back

After a run, tell the user:

1. The path to `final.mp4` (the script prints it last).
2. Duration and resolution if they asked for something specific.
3. Which mode ran — offline placeholder mode vs. real backends — so they
   know what quality to expect before opening the file.
4. The `cost-report.json` total (it is $0.00 in offline mode).

Each run lands in `output/<run_id>/` with `script.json`,
`storyboard.json`, `captions.srt`, per-scene assets/audio/clips,
`manifest.json`, and `cost-report.json`, so any stage can be inspected or
redone without rerunning everything.

## Upgrading quality (opt-in, user's own keys)

See `references/config-recipes.md` for copy-paste configs: real LLM script
writing (any OpenAI-compatible endpoint — OpenAI, DeepSeek, Moonshot, local
Ollama), real TTS voiceover, Pexels stock photos, caption styles,
transitions, and background music. Only suggest these when the user asks
for better quality, and mention that they cost whatever their provider
charges — the cost report tracks it per run.

## 中文说明

ReelForge 是一个开源的本地短视频流水线：给一个主题，它依次生成脚本、分镜、
画面、配音、字幕，最后用 ffmpeg 合成 MP4。默认离线模式不需要任何 API key、
不花钱，同一主题加同一种子可以复现同一条视频。

要说清楚的边界：离线模式的脚本是模板生成的、画面是占位图、配音是静音占位，
字幕会烧进画面——它证明的是整条流水线能跑通，不是精修的 AI 视频。ReelForge
不生成 AI 视频画面，场景是静态图片（占位图、免费图库照片或用户自己的图片）。
想要真脚本和真配音，需要用户自己的 OpenAI 兼容 API key，配置方法见
`references/config-recipes.md`，不要让用户把 key 发到对话里。

常用命令：

```bash
python3 scripts/make_video.py --topic "为什么天空是蓝色的" --vertical   # 竖屏 9:16
python3 scripts/make_video.py --topic "产品介绍" --assets picsum        # 免费真实照片
```

跑完把 `final.mp4` 的路径、时长、用的哪种模式告诉用户，离线模式成本是 0。
