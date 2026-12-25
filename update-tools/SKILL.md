---
name: update-tools
description: Bring this machine up to date after a change to agent-guard, agent-events, conso-beep or skills. Use after such a change reaches master on GitHub, by a push or a merged pull request, or when the user runs /update-tools.
---

Don't run the script yourself, because it pushes. Ask the user to type this, with the full path to this skill's folder:

`python "<this folder>/update.py"`

It needs Python 3.11 or newer, and reads two lists from `~/.agents/tools.toml`:

- **`pull`:** it pulls each of these folders.
- **`skills_inside`:** in each of these repos, it pulls and moves the `skills` submodule to the newest `master`. If the submodule pointer changed, it commits only that and pushes the current branch. Other local commits on that branch are pushed too. If the pointer is unchanged, it skips the commit and push.

Unsaved edits are kept. If a line says `STOPPED`, tell the user why, and don't force it.

## Reminder before a push

`pre-push` prints a reminder when `master` is pushed. Turn it on once in each clone you push from. This needs Git 2.54 or newer:

```bash
git config hook.update-tools.event pre-push
git config hook.update-tools.command "sh '<full path to this folder>/pre-push'"
```
