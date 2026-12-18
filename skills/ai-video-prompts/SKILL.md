---
name: ai-video-prompts
description: Proven prompts behind viral AI-made videos across 4 models — Claude, Muse AI, ChatGPT, Gemini. Browse by model, category, or tech tag, copy a creator's prompt, adapt it to your own model and renderer. Use when you need a motion-graphic, explainer visual, 3D scene, interactive animation, or AI video-gen prompt that already worked in the wild.
category: creative-design
---

# AI Video Prompts

Real prompts behind viral AI-made videos — collected across **Claude, Muse AI, ChatGPT, and Gemini**. Every entry links the creator's original post so you can see the result and credit the source.

Two genres live here side by side:

- **Code-driven animation** — the prompt asks the model to write the animation *as code* (HTML, Canvas, SVG, Three.js, GSAP, shaders). Dominates the Claude/ChatGPT/Muse AI entries. Render with any browser, or pipe through HyperFrames for video output.
- **Video-gen prompts** — the prompt *is* the video direction (Veo, Sora, and similar). Common in the Gemini entries. Paste into the matching video model.

## What's inside

| model | entries | mostly |
| --- | --- | --- |
| claude | 475 | code-driven (Opus 5.5) |
| muse-ai | 7 | official video-gen prompts + early creator clips |
| chatgpt | 24 | code-driven + Sora 2 |
| gemini | 39 | Veo 3 video-gen |

Categories (shared across models): **explainer** (diagram builds, concept visualizations, data-viz), **motion** (kinetic type, particles, showreel-style motion graphics), **3d** (Three.js/WebGL/GLSL scenes), **interactive** (playable pieces, physics toys).

Top tech tags: `canvas`, `svg`, `threejs`, `shader`, `gsap`, `css`, `ai-video`, `veo`, `sora`.

## Layout

- `data/videos.json` — machine-readable index (545 entries). Fields: `slug`, `model`, `model_version`, `title`, `author`, `author_url`, `post_url`, `category`, `tech_tags[]`, `prompt`, `prompt_partial`, `added`, `featured`.
- `data/provenance.json` — per-entry curation notes (why it's notable, which source table it came from) for the 70 hand-curated entries.
- `prompts/<slug>.md` — the prompt text as the creator shared it, one file per entry.

## How to use

1. **Find candidates.** Filter `data/videos.json` by `model`, `category`, `tech_tags`:
   ```bash
   python3 -c "
   import json
   vs = json.load(open('data/videos.json'))
   for v in vs:
       if v['model']=='gemini' and 'veo' in v['tech_tags']:
           print(v['slug'], '-', v['title'])
   "
   ```
2. **Read the prompt.** Open `prompts/<slug>.md` (or the `prompt` field). Note `prompt_partial: true` — the creator only shared part of it. Treat those as inspiration, not recipes.
3. **Adapt, don't paste blindly.** Swap the subject matter, keep the *technique*: how the prompt describes motion, timing, camera, layers, loop structure. Technique transfers across models better than literal wording — a Veo prompt's shot language ("slow dolly-in, 35mm") works in Sora too; a canvas prompt's easing language works in any code model.
4. **Credit the creator** if you publish something visibly derived — `post_url` is on every entry.

## Model notes

- **Claude (Opus 5.5):** the largest set, all code-driven. Prompts lean cinematic and precise — good technique mine for any code model.
- **Muse AI:** small seed set — 4 official Meta preview prompts plus early creator clips. Expect this section to grow via community submissions once Muse Video goes public.
- **ChatGPT:** two flavors — code-driven builds (GPT-6 Astra writing games, 3D scenes, cartoon pipelines) and Sora 2 video-gen prompts (post text *is* the prompt).
- **Gemini:** Veo 3 video-gen prompts from the launch wave — shot lists, camera moves, subject choreography. Model-specific in *knobs* (Veo camera syntax) but the shot design transfers.
- Some prompts reference paid tools or MCPs — skip or substitute those parts; the core technique is the value.

## Video skills worth knowing (Dec 2026)

This skill covers prompts. When the job needs a full video skill (render, edit, watch), these open-source agent skills are the graded standouts. Source: [getkeyframes.com's video skills guide](https://getkeyframes.com/blogs/guides/claude-video-skills) (checked Dec 2026). Pick by job, and check the license before client work.

| Job | Skill | Why it wins | License |
| --- | --- | --- | --- |
| Motion graphics | [HyperFrames](https://github.com/heygen-com/hyperframes) | Prompt to MP4 via HTML, about 450 ready-made blocks, most-starred in the field, near-daily releases | Apache-2.0 |
| Motion graphics in React | [Remotion's skills](https://github.com/remotion-dev/skills) | Teaches Remotion's code end to end: project, render, captions, maps. Free up to 3 people, then $25 a seat a month | Remotion license |
| Ready-made film look | [cinematic-skill](https://github.com/Moh4696/cinematic-skill) | Story to narrated short film with title cards; top pick in a 36-repo side-by-side test | MIT |
| One continuous shot | [onetake](https://github.com/feitangyuan/onetake) | Launch film or teaser as a single camera move | PolyForm Noncommercial; $79 Pro license for client work |
| Finished explainer | [video-explainer](https://github.com/petergyang/video-explainer) | Topic, doc, codebase or URL to a 1-minute explainer in three styles, voice optional | MIT |
| Editing raw footage | [video-use](https://github.com/browser-use/video-use) | Proposes a plan, checks every cut, burns in captions. Needs an ElevenLabs key for transcripts | MIT |
| Offline editing | [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 41 local FFmpeg tools, verifies length, size and audio of every output, no keys, no cloud | MIT |
| Watching a video | [/watch](https://github.com/bradautomates/claude-video) | Link or file to timestamped frames plus transcript; use it to verify a cut before sign-off | MIT |
| Sound effects | [earshot](https://github.com/Leonxlnx/earshot) | Plain words to SFX rendered in code on the CPU, no audio model | MIT |

What two public side-by-side tests found (Agent Skills Hub, Oct 2026; a 36-repo run, Dec 2026):

- **A skill earns its place with a look, a workflow, or footage to edit.** Skills that only teach a renderer (Remotion's, openmotion, agent-video-toolkit) barely changed the model's output. explainroo finished faster but made a worse video than the model on its own.
- **Always check the render.** The model cannot see its own output unless it looks: read one frame per beat (or one per second) before calling a video done. This catches overlaps and cut-off words.
- **License traps for client work:** onetake, claude-video-effects and anything2explainer are noncommercial-only; OpenMontage and OpenChatCut are AGPL-3.0, which matters once you build a service on them; Remotion is free only for individuals and teams of up to 3 people.

Prompts that work with these skills. Name the file, the result, and the check:

- video-use: "Edit the takes in ./raw into one 60-second video. Cut filler words and silences longer than half a second, burn in subtitles, and show me the plan before you cut."
- ffmpeg-skill: "Reframe clip.mp4 to 9:16 with the speaker centered, remove the pause at 0:42, then check the output's length and size."
- /watch: "/watch <link>, then list every moment where the captions don't match the speech, with timestamps."

## Attribution

- **Claude entries (475)** adapted from [yihui-dev/awesome-opus5-5-videos](https://github.com/yihui-dev/awesome-opus5-5-videos) (MIT).
- **Muse AI entries (7):** 4 official Meta preview prompts via [imaginevid/awesome-muse-video-prompts-and-skills](https://github.com/imaginevid/awesome-muse-video-prompts-and-skills) (CC BY 4.0); 3 curated originally.
- **ChatGPT entries (24)** selected, re-titled, and re-tagged from [kikichalks/awesome_sora2_prompt](https://github.com/kikichalks/awesome_sora2_prompt) (MIT) and [beatapi/awesome-3d-prompts](https://github.com/beatapi/awesome-3d-prompts) (MIT).
- **Gemini entries (39)** selected and re-tagged from [akirakai/awesome-veo3-videos](https://github.com/akirakai/awesome-veo3-videos) (CC0).

- The "Video skills worth knowing" section is summarized from [getkeyframes.com's video skills guide](https://getkeyframes.com/blogs/guides/claude-video-skills) (grades and license facts, Dec 2026), linked not copied.
Every entry credits its creator via `post_url` — the prompts are their words, quoted with credit. "Viral" is survivorship bias: these are the hits. Use them for craft, not as a guarantee.
