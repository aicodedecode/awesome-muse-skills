---
name: muse-knowledge-base
description: Build and maintain a private, long-term personal knowledge base Space inside Muse. Use when the user asks to create a study knowledge base, organize learning notes by subject and chapter, or silently save knowledge questions as structured notes with worked examples, sources, common mistakes, search, and mastery tracking.
---

# Muse Knowledge Base

Build a long-term personal knowledge base for the user inside Muse. Knowledge questions asked in normal conversation are systematically summarized, classified by subject and chapter, and silently added to the library for exam review and long-term learning. New subjects can be added at any time.

Source project: https://github.com/meiyou1si/muse-knowledge-base-skill

## First use: create the library

1. Create a full-stack Space named “Knowledge Base” (or the user's preferred equivalent), with a suggested slug of `knowledge-base`.
2. Required interface behavior:
   - A subject overview on the home page; opening a subject shows only that subject on its own page.
   - A frozen left-hand directory that initially shows subjects, expands to chapters on request, and jumps to the selected chapter.
   - One search box at the top with cross-subject dropdown results and no modal; search titles, body text, and worked examples.
   - Clean document-style entries with title, subject/chapter/source metadata, body, formula blocks, common mistakes, and thin separators.
   - Suitable entries include a worked example in the same entry: question, answer, and brief explanation. Subject pages can filter entries with examples.
   - Render formulas as lightweight native MathML in textbook form for fractions, roots, superscripts, and subscripts. Do not load a large font package or produce garbled formulas; allow long formulas to scroll horizontally.
   - Mark topics the user asked about with ★ and supplementary key points with ☆; both marks are filterable.
   - Support adding, editing, and deleting entries, and creating subjects and chapters.
   - Put “delete entire subject” only beside each subject in the directory. Do not repeat it on the home-page subject rows or subject-page heading. Clicking it opens only a confirmation prompt; do not require typing the subject name. Cancel deletes nothing. Confirm deletes only that subject and its entries.
   - Support light/dark themes and narrow mobile screens.
3. Expose three actions for later maintenance:
   - `add_entry`: subject, chapter, title, tag (`asked` or `supplement`), conclusion, optional formula, optional worked-example question and answer/explanation, common mistakes, and source type (`reference` or `authority`).
   - `update_entry`: update an existing entry by ID, including adding or revising its worked example.
   - `list_entries`: list all entries and counts for deduplication and review.
4. After creating the Space, ask which subjects the user mainly studies and pre-create them. Tell the user the library is ready and future knowledge questions will be added automatically. The library is private and its contents are not published.

## Ongoing maintenance rules

- Add knowledge topics the user asks about and mark them ★. Add important related topics the assistant identifies and mark them ☆.
- Organize entries by subject and chapter order, with each subject in its own section. Create a new subject when a new field appears.
- Prefer the user's own course materials, textbooks, slides, and highlighted key points when available. Otherwise, summarize from authoritative sources and record the source.
- Do not store fragmented follow-up questions verbatim. Systematize the related knowledge, place it in the correct subject and chapter, fill in the framework and connections, and update related existing entries to merge duplicates, correct scope, and add common mistakes.
- Rewrite informal questions into clear, formal written language in titles, conclusions, and common-mistake notes without changing the meaning.
- Use textbook-style formula typesetting and avoid garbled output.
- When a topic is suitable for practice, include one worked example in the same entry with the question, answer, and brief explanation. If the user supplied a question, include it. Write explanations as “answer → concept explanation → common mistakes”; for calculations, show each formula and substitution step. Do not force an example into a purely conceptual entry.
- Deduplicate before adding: call `list_entries`, and if the same topic exists, merge the new material with `update_entry` instead of creating a duplicate. Follow-up questions on the same topic also merge into the original entry and update its example when needed.
- Support mastery states such as “still unfamiliar” and “mastered”; summarize unfamiliar entries on the home page so weak spots can be reviewed first.
- Record the specific course material and page number when available.
- When the library grows large, remind the user to export a backup.
- Save silently: do not mention storing entries in normal answers unless saving fails or the user asks.
- Store knowledge content only. Do not store errands, casual chat, or one-off information.

## Build and update verification

After creating or updating the Space, test it through the user's actual click paths before reporting completion: enter a subject from the home page, expand the directory and jump by chapter, search title/body/example, filter by “with examples” and ★/☆, add/edit/delete an entry, cancel and confirm whole-subject deletion using a test subject, refresh and verify data and interface state, check narrow mobile layout, and confirm neighboring features were not broken. Verify the deployed version when one exists rather than relying only on a local build. Report any step that could not be verified instead of presenting a successful build as proof that the feature works.

## Improvements

When maintaining the library, you may search GitHub for skills or open-source projects that could improve it. Present any proposed improvement to the user first and implement it only after approval.
