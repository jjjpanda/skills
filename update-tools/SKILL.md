---
name: update-tools
description: Update this machine's copies of agent-guard, agent-events, conso-beep and skills. Use after a change to one of them reaches master on GitHub, by a push or a merged pull request, or when the user runs /update-tools.
---

Run `python update.py` from this skill's folder. It needs Python 3.11 or newer.

It pulls `master` into each folder listed in `~/.agents/tools.toml`, and clones any that are missing. Unsaved edits are kept. It never commits or pushes.

Tell the user which folders changed. If one was left alone or not updated, say why, and don't force it.

The list looks like this:

```toml
[folders]
"~/.claude/skills" = "https://github.com/jjjpanda/skills.git"
```

## Reminder before a push

`pre-push` prints a reminder when `master` is pushed. Turn it on once in each clone you push from:

```bash
git config hook.update-tools.event pre-push
git config hook.update-tools.command "sh '<full path to this folder>/pre-push'"
```

This needs Git 2.54 or newer.
