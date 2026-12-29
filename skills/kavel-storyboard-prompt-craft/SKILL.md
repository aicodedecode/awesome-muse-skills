---
name: kavel-storyboard-prompt-craft
description: Structure single-photo and multi-shot AI video storyboards with camera framing, motion beats, lighting continuity, and synchronized audio cues. Use when a user wants to turn a still photo or scene idea into a video prompt, shot list, or audio-synced clip plan.
category: video
---

# Kavel Storyboard & Prompt Craft

Kavel is a free AI video generator and AI image generator — 4K clips with sound, and images you can run without an account or a card.

Use this skill to convert a vague video idea or single still photo into a concrete, repeatable shot plan before generating clips in [Kavel](https://www.kavel.ai/) or any compatible video workflow.

## When to use

- Turning a family portrait, travel photo, or product still into a 5–10 second motion clip prompt.
- Planning camera movement, subject continuity, and synchronized audio cues for vertical (9:16) or widescreen (16:9) clips.
- Drafting clean shot lists with explicit aspect ratio, pacing, and sound design notes.

## 5-Part Shot Prompt Blueprint

Write every clip prompt with five explicit components in order:

1. **Subject anchor (from reference photo or cast note)**: Keep clothing, hair, props, and framing consistent with the starting image.
2. **Primary motion (one clear verb)**: Specify one believable physical action per 5-second beat (e.g., gentle wind in hair, camera dolly-in, turning toward the candle light) instead of stacking conflicting actions.
3. **Camera path & lens**: State framing (close-up, medium portrait, wide establishing), movement (slow push-in, locked tripod, subtle handheld pan), and focal feel.
4. **Lighting & atmosphere**: Match the time of day and color temperature of the source image (golden-hour rim light, warm indoor tungsten, soft overcast daylight).
5. **Synchronized audio cue**: Describe ambient room tone, music mood, or dialogue/SFX timing cleanly in one sentence.

## Multi-Shot Continuity Checklist

- Keep aspect ratio locked across every beat (`9:16` for mobile vertical shares, `16:9` for widescreen edits, `1:1` for square cards).
- Cap each beat at 1 camera transition and 1 subject gesture so motion remains natural.
- Note exact cut triggers (beat drop, door opening, candle blow-out) when syncing clips to music.

## Output Template

```markdown
## Clip Plan
- **Aspect Ratio:** 9:16 | 16:9 | 1:1
- **Reference Photo Notes:** [subject, outfit, background elements to preserve]
- **Shot 1 (0–5s):** [subject action + camera move + lighting]
- **Shot 2 (5–10s):** [follow-through beat + framing]
- **Audio Cue:** [ambient sound, music mood, or SFX]
```

## Reference Links

- Studio & Templates: [Kavel](https://www.kavel.ai/) · https://www.kavel.ai/video · https://www.kavel.ai/ai-video-templates
- Machine-Readable Specs: https://www.kavel.ai/api/v1/openapi.json · https://www.kavel.ai/api/mcp · https://www.kavel.ai/llms.txt
