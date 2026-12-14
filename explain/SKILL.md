---
name: explain
description: Explain how a mechanism or design works in plain terms. Use when the answer is a mechanism, mental model or comparison, or for "walk me through".
---

Open with what it does in one plain sentence. Then give the few steps that change the outcome, in normal sentences. Put code anchors in parentheses at the end.

Example:

> The pool caps connections at 10 and makes extra callers wait up to 5 seconds (`db/pool.js:88`).
>
> 1. If a connection is idle, the caller gets it.
> 2. Otherwise a new one opens, up to 10.
> 3. At 10, the caller waits. After 5 seconds it fails without retrying.
>
> One slow query can fill the queue, so every waiting caller times out at once.
