---
name: periodic-summary
description: Generate a weekly, monthly, or quarterly summary from Obsidian periodic notes. Use for "weekly summary", "monthly summary", "quarterly summary", or "summarize this month". Confirms date range before summarizing.
---

The argument is `week`, `month` or `quarter`. Ask if it is missing.

## Date range

Use the user's dates if given. Otherwise:
- **Week**: the last 7 days, including today.
- **Month**: on days 1–7, the previous full month; after that, the current month so far.
- **Quarter**: the current quarter so far. Use the previous full quarter if asked, or early in a new quarter.

Confirm the range with the user before reading.

## Sources

Notes live under `doc/notes/periodic/` in `daily/YYYY-MM-DD.md`, `weekly/`, `monthly/` and `quarterly/`.

Read the target period's note if it exists, plus the previous one of the same kind for continuity. Then read shorter-period notes that overlap the range. For a quarter, read dailies only to fill gaps or exact dates. Trust longer-period notes first. On weeklies, use the `ai_summary` frontmatter if present.

Follow wikilinks in these notes and read the linked files.

Then use the **query-vault** skill. Query only entity names likely to have their own note: possessions, places visited, named projects, products. Don't query events, themes, institutions, financial or legal terms, acronyms, or anything already linked. Use confirmed hits as context and link candidates.

## Format

No preamble, no closing paragraph.

**Week**: `## Weekly Summary: [start] to [end]`, then `### Highlights`, `### Themes & Patterns` and `### Open Items`. Favor signal over coverage.

**Month or quarter**: `## AI Summary`, then one `###` per theme that had activity. Include every distinct event, without curating or editorializing. Don't group by month or week.

## Style

- Terse, lowercase, first person implied. Brief opinions are fine when they carry signal.
- No em-dashes. No AI tells like "leveraged", "delved", "streamlined", "seamless" or "robust".
- First names only for people, never wikilinked.
- Nest sub-bullets under their parent event.
- Wikilink an entity that has its own note, with display text that fits the phrase: `working on [[Side Project Notes|side project]]`.
- Otherwise, anchor it to its date mid-phrase with display text: `[[2026-04-07|experimented]] with local llms`. For spans, use `[[date1]]–[[date2]]` mid-phrase.
- Never end a bullet with a date, bare or in parentheses. ✗ `experimented with local llms on [[2026-04-07]]`, ✗ `event happened ([[2026-06-06]])`.
