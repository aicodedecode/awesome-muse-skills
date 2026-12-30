# Creator Video Stack

One job, one pick, for people who publish video: strategy, hook, script,
production, edit, thumbnail, distribution. Instead of loading every
video-adjacent skill in the catalog and hoping they agree, this bundle maps
each stage of making a video to the single skill that does it best.

Every pick below was verified against the catalog on 2026-12-27; ffmpeg-skill added 2026-12-30. There is no
dedicated "hooks" skill in the catalog yet (the `hook-*` skills are developer
webhooks) — hooks are covered honestly by `copywriter`,
`social-media-designer` and `short-form-video`, which is where the workflow
below puts them.

## The stack

| Job | Pick | Where it lives | Label |
|---|---|---|---|
| Channel & video strategy | `video-marketer` | [`skills/video-marketer`](../../skills/video-marketer/SKILL.md) | Original |
| Script structure & content plan | `video-content-strategist` | [`skills-imported/video-content-strategist`](../../skills-imported/video-content-strategist/SKILL.md) | Curated import |
| Hook, title, script copy | `copywriter` | [`skills/copywriter`](../../skills/copywriter/SKILL.md) | Original |
| Social design, hooks, carousels | `social-media-designer` | [`skills/social-media-designer`](../../skills/social-media-designer/SKILL.md) | Original |
| Code-driven video (React) | `remotion-best-practices` | [`skills-imported/remotion-best-practices`](../../skills-imported/remotion-best-practices/SKILL.md) | Curated import |
| AI-generated video prompts | `ai-video-prompts` | [`skills/ai-video-prompts`](../../skills/ai-video-prompts/SKILL.md) | Original |
| Your own footage → vertical Reel | `travel-reel-director` | [`skills/travel-reel-director`](../../skills/travel-reel-director/SKILL.md) | Original |
| Edit: pacing, cuts, sound, colour | `video-editor` | [`skills/video-editor`](../../skills/video-editor/SKILL.md) | Original |
| Execute the edit locally (captions, vertical, loudness) | `ffmpeg-skill` | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | **Upstream executable — not imported** |
| Specs: codecs, ratios, delivery | `video-pro` | [`skills/video-pro`](../../skills/video-pro/SKILL.md) | Original |
| Short-form specs & safe zones | `short-form-video` | [`skills-imported/short-form-video`](../../skills-imported/short-form-video/SKILL.md) | Curated import |
| Thumbnail that earns the click | `thumbnail-maker` | [`skills/thumbnail-maker`](../../skills/thumbnail-maker/SKILL.md) | Original |
| Calendar, posting, performance | `social-media-manager` | [`skills/social-media-manager`](../../skills/social-media-manager/SKILL.md) | Original |

## Workflow

1. **Decide before you shoot.** `video-marketer` sets the channel bet (who it
   is for, what the video must do); `video-content-strategist` turns that
   into a script structure. Pick one as lead per video — strategy first,
   structure second.
2. **Write the hook before the script.** `copywriter` for the promise,
   title and opening line; if the first three seconds do not earn the next
   thirty, no edit will save it. `social-media-designer` covers the visual
   hook: first frame, on-screen text, carousel cover.
3. **Produce one way, not three.** Code-driven explainer or data video:
   `remotion-best-practices`. AI-generated footage: `ai-video-prompts`.
   Your own photos and clips: `travel-reel-director`. Loading all three for
   one video produces three half-videos.
4. **Edit for retention, export for the platform.** `video-editor` owns
   pacing, cuts and sound; [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)
   (upstream executable, 19,298 stars checked 2026-12-30 — install with
   `npx ffmpeg-skill setup`, guide at https://www.museaicodes.com/guides/ffmpeg-skill-video-editing)
   runs the actual local FFmpeg edit in one call — captions, vertical
   framing, pause/ums removal, loudness — and verifies the output file; `video-pro` owns the unglamorous specs (codec,
   aspect ratio, loudness, delivery) and `short-form-video` the per-platform
   safe zones and caption placement for TikTok / Reels / Shorts.
5. **Package before you publish.** `thumbnail-maker` for the click,
   `copywriter` again for the title — thumbnail and title are one promise,
   not two. Then `social-media-manager` for the calendar, posting and the
   performance review that feeds step 1 of the next video.
6. **Read before you install.** Imports here are pinned snapshots with
   attribution; scripts in any skill should be read before running — see
   [`SECURITY.md`](../../SECURITY.md).

## Honest labels

- **Original** = written in this repo, docs-only markdown, MIT (see
  [`LICENSE`](../../LICENSE)).
- **Curated import** = pinned snapshot in this repo, attributed, not ours;
  it keeps its upstream licence — check the attribution in its folder and in
  [`skills-imported.json`](../../skills-imported.json) before reuse.
- **Upstream executable — not imported** = external program (ffmpeg-skill
  is a Rust/FFmpeg tool, not docs-only markdown), linked only, nothing
  vendored into this catalog. Install it from its author, read its
  SECURITY/PRIVACY notes, and isolate untrusted media before opening it.
- No skill in this bundle was paid for or placed commercially. Picks are by
  job fit against the current catalog; when a better pick lands, the bundle
  changes and says so.

♥ [Sponsor the project](https://github.com/sponsors/aicodedecode) · Built by
[Abhit Tomar](https://www.museaicodes.com) · Live catalog counts:
[`stats.json`](../../stats.json).
