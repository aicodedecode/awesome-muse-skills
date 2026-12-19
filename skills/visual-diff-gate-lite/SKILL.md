---
name: visual-diff-gate-lite
description: A free (MIT) Muse skill that makes an agent verify generated images against the approved reference image itself — matched pose and camera, side-by-side at the same scale, checked across eight defect classes — instead of judging from its own description. Use it after generating or editing an image, before calling the result done.
category: media
---

# Visual Diff Gate Lite
> One rule: no reference, no verdict.

The agent already saw the image once, through its own eyes, when it generated it. Its internal description of what it *intended* to make is not evidence of what it actually made. If the generated image has an extra limb, a missing object, or garbled text, the agent will not notice by re-reading its own prompt — it has to look again, at the image itself, next to the reference.

This skill is a **visual diff gate**: before the agent declares an image done, it must compare the generated image against the approved reference image, side by side, and report what it actually sees.

## When to use

Use this skill after generating or editing an image, **before** calling the result done — whenever there is an approved reference image to compare against: an approved mockup, a prior version, a client's reference photo, or a design comp.

Do **not** use it when there is no reference image. Judging a generated image against nothing is exactly the failure this skill exists to prevent.

## The gate

### 1. Load both images

Load the **reference image** and the **generated image**. Do not rely on memory, the generation prompt, or a text description of either image.

### 2. Match the view before comparing

Differences in pose, camera, or framing are not defects — but they hide defects. Before judging, align the two images as closely as possible:

- Same subject pose and framing
- Same camera angle and distance
- Same crop, so the subject is the same size in both

If the generated image is a different pose or angle, **regenerate or re-render it to match the reference view first**. A verdict on mismatched views is unreliable.

### 3. Compare side by side, at the same scale

Place the two images side by side at the same scale and compare them directly. Do not compare one image against a memory of the other.

### 4. Check the eight defect classes

Check each class explicitly. A class is either **pass**, **fail**, or **not applicable** — never skipped silently.

| # | Class | What to look for |
|---|-------|------------------|
| 1 | Anatomy | Extra, missing, or deformed limbs, hands, fingers, faces, ears |
| 2 | Objects | Objects present in the reference but missing, added, or wrong in the generated image |
| 3 | Text | Garbled, misspelled, missing, or extra text; wrong font or placement |
| 4 | Proportions | Subject, limbs, or objects the wrong size relative to each other or the frame |
| 5 | Pose | Subject pose, gesture, or orientation differs from the reference |
| 6 | Lighting | Light direction, shadows, or exposure inconsistent with the reference |
| 7 | Color | Colors, palette, or skin tones shifted from the reference |
| 8 | Composition | Framing, placement, or background elements differ from the reference |

### 5. Report a verdict

Report the verdict in this format:

```
VERDICT: PASS | FAIL | INCONCLUSIVE
Reference: <path or identifier>
Generated: <path or identifier>
Matched view: yes | no — <what differs>

| Class | Result | Evidence |
|-------|--------|----------|
| Anatomy | pass/fail/n/a | <what you saw, in both images> |
| ... | ... | ... |

Fixes needed:
- <specific, actionable fix, or "none">
```

**PASS** means every applicable class passed at the matched view. **FAIL** means at least one class failed — list the fix and do not call the image done. **INCONCLUSIVE** means the view could not be matched, or an image could not be loaded — say which, and do not guess.

## Rules

- **No reference, no verdict.** If there is no approved reference image, do not issue a PASS. Say so and stop.
- **Look at the images, not the prompt.** The generation prompt is intent, not evidence.
- **Same scale, side by side.** Comparing from memory is not comparing.
- **One failure fails the gate.** A single failed class is a FAIL, even if the rest passed.
- **Be specific about fixes.** "Looks off" is not a fix. Name the class, the location, and what should change.
- **Do not approve your own work unseen.** If the agent generated the image, it still has to run the gate on the actual output file.

## Example verdict

```
VERDICT: FAIL
Reference: refs/hero-approved.png
Generated: out/hero-v3.png
Matched view: yes

| Class | Result | Evidence |
|-------|--------|----------|
| Anatomy | fail | Reference shows five fingers on the raised hand; generated shows six |
| Objects | pass | All objects present |
| Text | n/a | No text in either image |
| Proportions | pass | Subject size matches reference |
| Pose | pass | Pose matches reference |
| Lighting | pass | Light direction matches |
| Color | pass | Palette matches |
| Composition | pass | Framing matches |

Fixes needed:
- Regenerate the raised hand with five fingers, keeping the same pose and framing.
```

## License

MIT. Free to use, modify, and redistribute.
