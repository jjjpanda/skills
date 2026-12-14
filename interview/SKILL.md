---
name: interview
description: Explore a working directory and interview the user to deeply understand scope, intent, and constraints — then execute whatever followup action was requested
---

Understand the user's goal through intensive exploration and targeted questioning, then act on the instruction given.

## Process

**1. Explore Files**
Understand existing patterns, tech stack, similar features, and integration points relevant to the topic within the working directory.

**2. Interview User**
Use your interactive question tool (`AskUserQuestion` / `ask_question`) to probe all open topics.

The user may see only the question, not your exploration, so each question must stand on its own: say what you found, name the files or items involved, and why the choice matters. Keep the wording simple: one decision per question, plain words, short options. Chunk questions 2-4 at a time. Follow up on vague answers. Present options with trade-offs. Stop interviewing when you have enough clarity to execute the requested action.

**3. Execute the Requested Action**
The user's invocation tells you what to do after the interview. Parse the argument and act accordingly:

- `/interview and write a spec` → write `specs/[feature-name]-spec.md` (see spec format below)
- `/interview to identify scope` → summarize scope, boundaries, and open questions in a clear response
- `/interview and make the changes` → implement directly based on gathered context
- `/interview` (no arg) → present a synthesis of what you learned and ask what to do next