# skills

Short guides that teach coding agents to do a job your way.

Put this repo in your app's skills folder, such as `~/.claude/skills`.
Then ask for a job in plain words, or type a name, such as `/explain`.

## Work as a team

These need [agent-guard](https://github.com/jjjpanda/agent-guard).

- `team-head`: lead a goal that agents in any app can work on. `team-lead` is the same.
- `team-worker`: take tasks from that goal.

## Review code

- `review-full`: review a change in depth, and save what it finds.
- `address-findings`: check each finding, and fix the real ones.
- `pr-review-loop`: review and fix, again and again, until nothing is left.
- `post-pr-comments`: post the findings on a GitHub PR.
- `validate-completion`: check that finished work does what you wanted.

## Think and learn

- `explain`: explain how something works, in plain words.
- `interview`: ask you questions first, then do the work.
- `socratic-tutor`: teach you a topic, with quizzes.

## Write notes

- `expand-daily-note`: turn a short daily note into full text, in your voice.
- `weekly-narrative`: write the story of your week.
- `periodic-summary`: sum up a week, month or quarter.
- `periodic-loose-ends`: find what you dropped between notes.

## Use Obsidian

- `obsidian-markdown`, `obsidian-bases`, `json-canvas`: write notes, bases and canvases.
- `obsidian-cli`, `obsidian-headless`: run Obsidian from a terminal.
- `defuddle`: turn a web page into clean Markdown.
- `knap`: fill Markdown templates with data.
- `query-vault`, `rebuild-vault-index`: search your vault by meaning. They need [embedding-viewer](https://github.com/jjjpanda/embedding-viewer).

## Keep things tidy

- `retire-handoff`: end a chat, and hand its work to the next one.
- `update-tools`: update these tools on your PC. It reads its folders from `~/.agents/tools.toml`.

## Credits

- Obsidian skills are from [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills).
- `socratic-tutor` is from [janestreet/agent_skills](https://github.com/janestreet/agent_skills).
