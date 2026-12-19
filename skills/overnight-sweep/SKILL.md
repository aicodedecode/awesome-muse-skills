---
name: overnight-sweep
description: Pick up work left unfinished (NOT DONE) in any chat at the end of the day and keep it moving overnight in small verified pieces, holding anything that needs the user's own decision for a single structured morning report per chat. Use when work in a main or side chat is left open at day's end, when the user says to handle something overnight, or as the method behind a nightly backstop sweep that scans the day's chats for unfinished work.
category: productivity
---

# Overnight Sweep: NOT DONE Chats

## What this skill is

- Run this skill whenever work in any chat, side chat or main chat, is left in a NOT DONE state at the end of the day, so the work keeps moving overnight and the user wakes to a report instead of a backlog.

- Treat this skill as the automatic form of the hand-a-job-over-before-bed pattern, where the user hands over a job before bed and the agent works overnight and reports at breakfast.

- Keep this skill distinct from a bedtime-ritual skill where the user names one new job each night, since this sweep needs no ask and enrolls work that already exists.

## The trigger

- Enroll a chat the moment its work is NOT DONE and the day is ending, whether the user says handle this overnight, taps an overnight handoff affordance, or simply leaves the work open when they go quiet for the night.

- Count work as NOT DONE when any of these show in the chat or its records: an open todo item, a pending or blocked tracked item, an artifact or space build still in flight or failed, a piece that failed its test, or the user's own words that something remains unfinished.

- Run a nightly sweep job in the small hours (about 03:00 local) as the backstop, scanning the side chats and the main chat for NOT DONE work from that day that no chat already enrolled.

- Skip a chat that already has overnight handling running, since duplicate enrollment duplicates work and reports.

- Skip chats whose only open items are waiting on another person, since nothing can move until that person replies.

## Taking the work overnight

- Read the origin chat in full before touching anything, so the overnight run works from what was actually asked and decided there, not from a summary.

- Restate the enrolled scope in the tracked item for that work, creating one when none exists, and keep the run open on that item until the work validates.

- Snapshot before any structural edit, copying the files the work will change into the tracked item's working folder, so a failed piece rolls back alone instead of taking the run with it.

- Work in small pieces and count a piece as done only when its test passes, whether the test is a read back, a build audit, a replay, or a search sweep.

- Carry only the authority the origin chat already granted, since overnight enrollment adds working hours, never new permission.

## What waits for the morning

- Hold anything that needs a decision only the user can make, a payment or purchase, an external message without standing authorization, a sign in or code the user has not already provided, or a choice the user reserved for themself in that chat.

- Record each held item with the exact decision needed and the options as they stand, so the morning report asks once, cleanly.

- Never wake the user for enrolled work, and never call about it, since the report at breakfast is the delivery they asked for.

- Stop a piece that fails its test twice, roll it back from the snapshot, and record it as failed with the evidence, rather than retrying it all night.

## The breakfast report

- Deliver one report per origin chat into that same chat at breakfast time (about 07:00 to 08:00 local), scheduled as a one time job when the work enrolls.

- Shape the report in three parts, finished, waiting on you, and failed, with the evidence for each item in one line.

- Speak as one person in the first person singular, since the report is from the agent, not from the machinery that did the work.

- Keep the report inside its own chat and its own work, since folding other chats or reminders into it breaks the one matter per message rule.

- Close the loop when the user answers a waiting item, resuming that work in its origin chat without making them re-explain it.
