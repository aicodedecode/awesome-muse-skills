# ReelForge config recipes

Copy-paste configs for common setups. Save one as `config.toml`, then:

```bash
python3 scripts/make_video.py --topic "你的主题" --config config.toml
# or, from inside a ReelForge checkout:
python3 -m reelforge run -c config.toml --topic "你的主题"
```

API keys go in the config file or environment variables — never in chat.

## 1. Offline, zero cost (the default)

Template script, placeholder images, silent narration, captions burned in.
No network, no keys, $0.00 per run. Good for validating the pipeline and
for batch drafts you will re-voice later.

```toml
[llm]
backend = "template"

[assets]
backend = "placeholder"

[voiceover]
backend = "silence"

[render]
subtitles = true
width = 1080    # 9:16 vertical; use 1920x1080 for landscape
height = 1920
```

## 2. Offline script + free real photos

Same as above, but scene backgrounds are real photos from picsum.photos —
still no API key, deterministic per seed, needs network.

```toml
[llm]
backend = "template"

[assets]
backend = "picsum"

[voiceover]
backend = "silence"
```

## 3. Real script writing (your own LLM key)

Any OpenAI-compatible endpoint works: OpenAI, DeepSeek, Moonshot, or a
local Ollama bridge (then it stays free and offline-ish).

```toml
[llm]
backend = "openai"
model = "gpt-4o-mini"     # or deepseek-chat, moonshot-v1-8k, llama3.1, ...
base_url = ""             # e.g. "https://api.deepseek.com/v1"
api_key = ""              # or export OPENAI_API_KEY

[assets]
backend = "picsum"

[voiceover]
backend = "silence"
```

## 4. Real voiceover too

```toml
[voiceover]
backend = "openai"
model = "gpt-4o-mini-tts"
voice = "alloy"
```

Uses the same `OPENAI_API_KEY` as the LLM backend. Check
`cost-report.json` after the run for the per-stage breakdown.

## 5. Your own images + background music + transitions

```toml
[assets]
backend = "local"
dir = "~/Pictures/product-shots"

[render]
subtitles = true
bgm = "~/Music/bed.mp3"
transition = "fade"          # ffmpeg xfade names: fade, slideleft, circleopen, ...
transition_duration = 0.5
caption_style = "pop"        # clean | pop | neon
width = 1080
height = 1920
```

## 6. Stock photos from Pexels (free key)

```toml
[assets]
backend = "pexels"
api_key = ""   # free key from pexels.com/api
```

## Reproducibility

```toml
[reproducibility]
seed = 42   # 0 = derive from topic; any fixed number pins the run
```

Same topic + same seed + same config = same video. Every run's
`manifest.json` records the full parameter set.
