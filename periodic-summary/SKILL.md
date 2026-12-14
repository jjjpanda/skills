---
name: periodic-summary
description: Summarize Obsidian periodic notes for a week, month or quarter as themed bullets. Use for "weekly summary", "monthly summary", "quarterly summary" or "summarize this month". Confirms the date range first.
---

Takes `week`, `month` or `quarter`.

1. **Range.** Use the requested dates, or else:
   - week: the 7 days ending today ("week of" a date means its Monday–Sunday)
   - month: last month on days 1–7, else this month to date
   - quarter: last quarter in its first 7 days, else this quarter to date

   State the range and wait for confirmation.
2. **Read** the period's note, shorter-period notes and dailies in range under `doc/notes/periodic/`. Use the previous period's note and linked notes for context. Follow [source selection](references/sources.md). For unlinked entities, use [query-vault](../query-vault/SKILL.md).
3. **Draft** `## AI Summary` to a new file in the OS temp folder, and give its path in chat. For a week, use `### Highlights`, `### Themes & Patterns` and `### Open Items`. Otherwise use `###` themes from the notes, with one bullet per distinct event. Group by theme, never by week or month. Follow [summary style](references/style.md).
4. **Offer** to save it only when the range matches exactly one period note. Name that note, and say whether it already has an `## AI Summary`. Only on a yes, re-read the note and add or replace that section.
