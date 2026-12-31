---
name: design-system-guard
description: "Use when the user wants a landing page or UI improved without replacing their existing build: first detect the project's design system (tokens, components, fonts, spacing), follow it if it exists, create a small one only if none exists, then improve copy and visuals inside those rules. Use when redesigning, polishing, or extending an existing site, page, or app screen."
category: creative-design
---

# Design System Guard

## Overview

Most AI redesigns fail socially, not visually: the agent ignores the client's
existing design system, invents a new look, and the client rejects the whole
build. This skill does the opposite. It reads what already exists, treats it
as the contract, and improves the page inside that contract. If no system
exists, it creates the smallest useful one first, then works inside it.
The build, stack, components and brand stay; only copy, hierarchy and
polish change.

## When to use

- The user asks to improve, polish, redesign or extend an existing landing page
- A client or team already has a site, app, brand colours or component library
- Every new project keeps recreating the same rules, tokens and components
- Copy and visuals feel weak but a rebuild is not wanted or not allowed
- When not to use: greenfield brand identity work, or when the user explicitly
  wants a full rebrand and replacement build

## Core rules

- **Detect before designing.** Never propose colours, fonts or components
  until you have looked for an existing system.
- **The existing system wins.** If tokens or components exist, use them even
  when you would choose differently. Flag a conflict, do not silently override.
- **Smallest system that works.** If nothing exists, define only what this
  page needs: colour roles, type scale, spacing, radius, one button style.
- **Improve, do not replace.** Keep routes, stack, data flow and component
  names. Change copy, order, hierarchy, spacing and states.
- **One clear promise.** Landing copy leads with the outcome for the visitor,
  one primary call to action, proof before features.
- **Show the diff in words.** Report what was kept, what changed and why,
  so the owner can approve without reading every line.

## Workflow

1. **Inventory the project.** Look for design tokens, theme files, CSS
   variables, Tailwind or framework config, component folders, a DESIGN.md
   or brand guide, logo and font files, and the current landing page.
   Note exact values: colours, fonts, spacing scale, radius, shadows.
2. **Classify what you found.** Full system (tokens plus components),
   partial system (brand colours and fonts only), or none. Say which,
   with the evidence, before changing anything.
3. **Follow or create.** Full or partial: write down the rules you will
   obey, in the project's own names. None: propose a minimal token set
   (background, surface, text, muted, accent, border; two font families
   maximum; 4 or 8 point spacing; one radius family) and get a yes.
4. **Audit the page against the system.** List violations and weak spots:
   off-token colours, mixed button styles, cramped spacing, weak headline,
   buried call to action, missing proof, poor phone layout, low contrast.
5. **Improve copy first.** Rewrite headline to one outcome, subhead to who
   it is for plus proof, call to action to a verb plus result. Cut filler.
   Keep every factual claim the owner can defend; invent no numbers,
   logos, testimonials or guarantees.
6. **Improve visuals inside the rules.** Fix hierarchy, spacing rhythm,
   alignment, type sizes from the existing scale, component states
   (hover, focus, disabled), and phone layout. Reuse existing components
   before creating new ones; new components must use existing tokens.
7. **Verify.** Check contrast, tap targets, keyboard focus, phone and
   desktop widths, and that no off-system colour or font slipped in.
   Confirm the build still runs and existing pages did not change look.
8. **Hand over.** Summarise kept versus changed, list any new tokens or
   components added, and name the next smallest improvement. Leave the
   rules written down (DESIGN.md or theme file) so the next session
   follows them instead of recreating them.

## Copy checklist

- Headline: outcome in plain words, under about ten words, no jargon
- Subhead: who it helps, how, and one proof point if a real one exists
- Call to action: one primary action, verb first, repeated after proof
- Sections: problem, how it works, proof, pricing or next step, questions
- Every claim checkable; no invented scarcity, ratings or customer names

## Visual checklist

- Colours only from tokens; accent reserved for action and emphasis
- Type from the existing scale; two font families maximum
- Spacing on the existing scale; generous space around the main action
- Buttons, cards and inputs match existing components and states
- Phone first: readable type, tap targets at least 44 pixels, no overlap
- Images real or clearly illustrative; no fake logos or screenshots

## Common pitfalls

- **Replacing instead of improving.** A new look the owner did not ask for
  gets rejected even when it is prettier. Guard the existing build.
- **Inventing a parallel system.** New colours beside old tokens fork the
  brand. Extend the system in its own naming, or do not extend it.
- **Copy that oversells.** Invented proof destroys trust and can break
  advertising rules. Polish true claims, never fabricate them.
- **Desktop-only polish.** Most landing traffic is phone. Check the small
  screen before calling the page done.
- **Silent rule changes.** Changing a token changes every page. Name the
  blast radius and get approval before touching shared tokens.
- **Overbuilding the system.** Fifty components for one landing page is
  waste. Define what this page needs, document it, stop.

## Example

Request: "Make our landing page look better, do not rebuild the site."

Guard response shape:

```text
Found: partial system. Tailwind config has brand colours (ink, accent,
surface), Inter font, 8-point spacing, rounded-xl cards. No token file.
Kept: stack, routes, components, colours, font.
Changed: headline to one outcome, primary action above the fold and
repeated after proof, spacing rhythm on the 8-point scale, button states
matched, phone tap targets fixed, contrast raised on muted text.
Added: DESIGN.md recording the rules above for the next session.
Not changed: logo, pricing, checkout flow.
```

That report is the product: the owner sees their build respected,
the page improved, and the rules saved so nobody recreates them again.
