---
name: high-craft-transitions
description: "Use when the user wants polished UI transitions an AI agent will not add unless asked: edge glow, arc paths, squash and stretch, text morph, stagger, genie effect, icon swap, odometer numbers, icon to search bar, or ring to checkbox, with exact timing, easing, prompt wording and a reduced-motion fallback for each."
category: creative-design
---

# High-Craft Transitions

## Overview

Default agent motion is a fade and a slide. It works, and it feels
generated. Craft lives in the transitions nobody requests by name: a
button that squashes before it springs, a number that rolls like an
odometer, a search icon that grows into the field it opens. This skill
gives an agent ten named transitions with exact specs — duration, easing,
transform origin, what moves and what stays still — plus the prompt
wording that gets each one built, and a reduced-motion version of every
one. One transition per interaction. Restraint is the craft.

This skill is docs only. It describes motion; it ships no code, loads no
libraries and asks for no accounts or keys. Implement with the stack
already in the project: CSS transitions, the Web Animations API, or the
animation library the codebase already uses. Never add a dependency just
to get one transition.

## When to use

- A landing page, app or dashboard feels flat or obviously AI-made
- The user asks for polish, delight, micro-interactions or "make it feel
  premium" without naming specific effects
- Buttons, toggles, counters, search and success states need feedback
- A design review says the motion is generic: everything fades, nothing
  has weight
- When not to use: page-level routing animation, scroll-jacking, or
  decoration with no state change behind it. Motion must explain a
  change, confirm an action, or show where something came from.

## Core rules

- **One transition per interaction.** Stacking three effects on one click
  reads as noise. Pick the transition that matches the state change.
- **Transform and opacity only.** Animate translate, scale, rotate and
  opacity. Animating width, height, top or left forces layout and janks
  on phones. The two exceptions below fake size with scale and clip.
- **Short beats fancy.** Interface transitions live between 120ms and
  450ms. Anything longer must earn it by covering real distance or a
  real wait.
- **Ease out for entrances, ease in for exits, spring for touch.** Things
  arriving decelerate. Things leaving accelerate away. Things a finger
  or cursor pushed overshoot slightly, then settle.
- **Origin tells the story.** Scale and grow from the element that caused
  the change: the button, the icon, the card. Growing from screen centre
  when the trigger sits in a corner breaks the mental map.
- **Interruptible always.** A second click mid-animation reverses or
  retargets smoothly. Never lock the interface waiting for motion.
- **Reduced motion is a design, not a deletion.** Every transition below
  ships a calm equivalent: crossfade, instant state with a colour change,
  or a shorter distance. Respect the operating system setting and any
  in-app toggle.
- **No motion on first paint for content.** Entrances are for things that
  change after load. Text the user came to read appears immediately.

## The ten transitions

### 1. Edge glow

A soft light travels along the border of a card or input when it gains
focus or becomes active, instead of a flat outline swap. Spec: a
conic-gradient border layer masked to a 1px ring, rotating once over
600ms ease-out, glow colour taken from the accent token at low opacity,
then settling to a steady 1px accent border. Prompt: "On focus, sweep a
soft accent glow once around the border, 600ms, then settle to a steady
border. No pulsing loop." Reduced motion: steady border and a subtle
background tint, no sweep. Pitfall: a looping glow reads as an alert;
sweep once, on the state change only.

### 2. Arc paths

An element travelling between two points follows a shallow arc instead of
a straight line, the way a thrown object does. Spec: translate along a
quadratic curve, peak height about 12% of the travel distance, 350ms to
500ms ease-in-out, slight scale down at the peak (0.96) and back to 1 on
landing. Use for add-to-cart, save-to-collection, drag ghosts. Prompt:
"Animate it along a shallow arc, peaking above the midpoint, landing
exactly on the target with a tiny settle." Reduced motion: crossfade at
the destination with a brief highlight ring. Pitfall: arcs over long
distances look playful in a finance tool; keep the peak shallow or skip.

### 3. Squash and stretch

A pressed element compresses, then springs back past its resting size
before settling, giving it physical weight. Spec: on press, scale to
0.97 in 90ms ease-out with transform origin at the contact point; on
release, spring to 1.02 then 1 over 220ms with a soft overshoot curve.
Buttons, chips, toggles, cards that act as buttons. Prompt: "Press
squashes to 0.97 fast, release springs slightly past full size and
settles. Origin at the press point." Reduced motion: opacity dip to 0.85
on press, no scale. Pitfall: squash on large containers looks like jelly;
reserve it for small, tappable things.

### 4. Text morph

A label changes by morphing rather than swapping: characters blur, shift
or crossfade in sequence so the eye tracks the change. Spec: outgoing
text fades and rises 4px over 140ms, incoming text fades in from 4px
below over 180ms, staggered per word by 20ms when the label is short.
Use for button states (Save to Saved), tab labels, rotating headlines.
Prompt: "Morph the label: old text drifts up and fades, new text rises
in word by word. Keep the container width steady so nothing jumps."
Reduced motion: instant swap with a 120ms crossfade. Pitfall: morphing
long sentences is unreadable; labels and short phrases only.

### 5. Stagger

A group enters as a cascade: each item starts a beat after the previous,
so a list or grid feels assembled rather than dumped. Spec: items fade
and rise 8px over 240ms ease-out, delay 30ms to 50ms per item, total
cascade capped at 400ms — items past the cap enter together. Prompt:
"Stagger the grid in, 40ms apart, rise 8px and fade, whole cascade under
half a second." Reduced motion: all items fade together over 150ms, no
rise. Pitfall: staggering on every re-render makes a tool feel slow;
stagger first appearance and genuine list changes only.

### 6. Genie effect

A panel appears to pour out of its trigger and retract back into it,
narrowing as it goes, like smoke into a lamp. Spec: scale from the
trigger's size and position to full panel over 380ms with a strong
ease-out, transform origin pinned to the trigger, horizontal scale
lagging vertical so the shape funnels. Use for popovers, menus, mini
players, chat bubbles. Prompt: "Grow the panel out of the button it came
from, funnel-shaped, origin locked to the button; closing reverses into
the same point." Reduced motion: fade and a 4px rise from the trigger
side. Pitfall: genie on full-screen modals is theatre; keep it for small
anchored surfaces.

### 7. Icon swap

One icon transforms into another in place — play to pause, plus to close,
moon to sun — by rotating, morphing paths or crossfading with a quarter
turn. Spec: outgoing icon rotates 90 degrees and fades over 140ms,
incoming rotates from -90 degrees to 0 and fades in over 160ms, same
bounding box, no layout shift. Prompt: "Swap the icon with a quarter-turn
morph in place; the button itself never moves or resizes." Reduced
motion: plain crossfade, 120ms. Pitfall: swapping without any motion
makes users doubt the click registered; swapping with a full spin makes
them wait. Quarter turn is the sweet spot.

### 8. Odometer

Numbers roll digit by digit to their new value, each column spinning like
a mechanical counter, instead of jumping. Spec: each digit column
translates vertically through its strip over 500ms to 700ms ease-out,
columns staggered right to left by 40ms, tabular numerals so width never
changes. Use for counters, prices, scores, follower counts, timers that
tick in steps. Prompt: "Roll each digit to the new value like an
odometer, right column first, tabular figures, under 700ms total."
Reduced motion: crossfade to the new number. Pitfall: odometer on a
rapidly updating value never settles; only roll when the value changes
occasionally and the change matters.

### 9. Icon to search bar

A search icon expands into the full search field: the circle stretches
into a rounded rectangle, the handle fades, the placeholder and caret
arrive as the field reaches full width. Spec: fake the growth with
scaleX from the icon's width plus a clip reveal, 320ms ease-out, origin
at the icon; input fades in during the last third; closing reverses and
returns focus to the icon button. Prompt: "Expand the search icon itself
into the field, origin at the icon, placeholder fading in as it opens;
collapse back into the icon on close." Reduced motion: field appears
with a crossfade, focus moves immediately. Pitfall: animating real width
reflows the whole header; scale and clip, or reserve the space.

### 10. Ring to checkbox

A progress or selection ring completes its circle, then the ring fills
and a checkmark draws itself inside — the success moment made visible.
Spec: ring stroke draws to full over 400ms ease-in-out, fill fades in
over 150ms, check path strokes in over 220ms ease-out with a slight
delay, whole sequence under 800ms, then still. Use for task completion,
upload done, form submitted, onboarding steps. Prompt: "Complete the
ring, fill it, then draw the check inside, in that order, under 800ms,
then stop. No bounce, no confetti." Reduced motion: filled circle and
check appear together with a crossfade. Pitfall: celebrating every tiny
toggle cheapens it; save the full sequence for genuine completion.

## Workflow

1. **Audit the current motion.** List every animated element, its trigger
   and its duration. Flag fades with no purpose, anything over 500ms, and
   layout-animating properties.
2. **Map state changes to transitions.** Each interaction gets at most
   one: press gets squash, label change gets text morph, arrival from a
   trigger gets genie, completion gets ring to checkbox.
3. **Write the spec before the code.** Element, trigger, transition name,
   duration, easing, origin, reduced-motion version. Six fields, one line
   each. No spec, no animation.
4. **Implement with what exists.** CSS transitions first, Web Animations
   for sequences, the project's library only if already present.
5. **Check interruption.** Click twice fast, open and close mid-flight,
   resize during the animation. Nothing sticks, jumps or locks.
6. **Check reduced motion.** Turn the system setting on and repeat every
   interaction. Every state change must still be obvious.
7. **Check a slow phone.** Throttle the CPU, scroll while things animate.
   Transform and opacity hold frame rate; anything else gets cut.
8. **Remove one.** Before shipping, delete the weakest transition. The
   set that remains is the craft.

## Prompt templates

```text
Add [transition name] to [element] when [trigger].
Spec: [duration]ms, [easing], transform origin at [trigger point],
transform and opacity only, interruptible on second click.
Reduced motion: [calm equivalent] when prefers-reduced-motion is set.
Do not add a library. Show me the spec line before the code.
```

```text
Audit this interface for generic motion. For each animated element list
trigger, duration and purpose. Then propose at most five transitions
from: edge glow, arc paths, squash and stretch, text morph, stagger,
genie effect, icon swap, odometer, icon to search bar, ring to
checkbox — each with duration, easing, origin and reduced-motion
version. Nothing over 500ms except odometer and ring to checkbox.
```

## Pitfalls

- Fading everything because fade is the default, not a decision
- Durations copied from marketing sites, twice what an interface needs
- Growing panels from screen centre instead of from their trigger
- Animating width and height, then blaming the phone for jank
- Looping glows and pulses that read as alerts and drain attention
- Staggering every render until the tool feels like it is wading
- Celebrating trivial toggles with the full success sequence
- Shipping motion with no reduced-motion equivalent
- Adding an animation library for one 200ms effect
- Motion that hides a slow response instead of covering a real wait

## Example

A task app feels flat. Audit finds: every panel fades, the counter jumps,
the search field pops in. Spec lines written first: completing a task
gets ring to checkbox (ring 400ms, fill 150ms, check 220ms, reduced
motion crossfade); the completed-count gets odometer (600ms, right
column first, tabular figures); search gets icon to search bar (320ms
scale and clip from the icon, focus returned on close). Buttons get
squash and stretch at 0.97. Four transitions, each tied to a state
change, nothing loops, reduced motion verified on device. The app did not
gain decoration; it gained feedback.

## Handover checklist

- Every transition named, specced and tied to one state change
- Durations inside budget: 120ms to 450ms, odometer and ring excepted
- Transform and opacity only, origins at triggers
- Interruptible: fast double-clicks tested
- Reduced-motion equivalent designed and verified for each
- Slow-phone pass done, no layout jank
- No new dependency added for motion alone
- Weakest transition removed before shipping
