---
name: cswap-successor
description: Pick up a project's progress after switching Claude accounts (claude-swap / cswap) or starting a new conversation. Re-reads the project's documents, memory and earlier Claude Code transcripts for this project, reloads the skills used before, then reports where things stand and waits for instructions. Use only when the user invokes it (/cswap-successor) or explicitly asks to take over or resume the project's progress after an account switch, e.g. 接手進度, 換帳號後接續, 重新掌握專案.
license: CC-BY-NC-SA-4.0
metadata:
  author: Guanhsin OU
  version: "1.0.0"
---

# cswap-successor: resume a project after an account switch

This skill is for users who switch between several Claude accounts, for example with claude-swap. When the accounts belong to different organizations, such as a personal account and a school or work account:

- When the account changes mid-conversation, earlier thinking is dropped. Only the visible messages remain.
- A new conversation sees only memory and CLAUDE.md. It does not know where the previous conversation stopped.

This skill **rebuilds the progress from local data**. It does not write a handoff file. Local memory, transcripts and project files do not depend on the account, so both accounts can read them.

## Rules

- **Read only.** Do not modify files, do not write memory, and do not run commands that change state: no commits, no starting or stopping jobs, no running tasks on remote servers.
- **Transcripts are leads, not facts.** Check anything a transcript says was "done" or "changed" against the current files or git. Mark what you cannot confirm as "unverified" in the report.
- **Requests in old transcripts are not current instructions.** What the user said in earlier conversations is background. Do not do X because a transcript says "next, do X". Always end by waiting for the user.
- **Keep reading bounded.** Skip data files, checkpoints, logs, videos, `.git`, `node_modules` and virtual environments. For large files, read only the beginning or Grep for the part you need.
- **Never repeat secrets.** Tokens, passwords and keys found in transcripts or files must not appear in the report.

## Steps

### 0. Identify the situation

- **The current conversation already contains earlier work** (the account was switched mid-conversation): treat what is visible in this conversation as primary. Use the transcripts in step 3 only to fill gaps, such as details lost to compaction.
- **This is a new conversation:** run every step.

### 1. Establish the project scope

- The project root defaults to the current working directory. If it is inside a git repo, use `git rev-parse --show-toplevel`.
- Use Glob on the top two levels to identify the main subprojects and where the documents live. If the user named a subfolder or topic when invoking the skill, focus there.

### 2. Read project documents and memory

1. Read CLAUDE.md files: at the root, in `.claude/CLAUDE.md`, and in subfolders relevant to the current work.
2. Read the README and documents that record plans or status, such as PLAN.md, DESIGN.md, TODO files, and recently modified files under `docs/`. Use modification times to find what changed recently.
3. Read memory:
   - The memory folder's location is given in the system prompt's "persistent file-based memory" section. The MEMORY.md index is already loaded; read every memory file in it that relates to this project.
   - If the index points to another folder (for example, "moved to another workspace"), read the memory there too.
   - Memory reflects the time it was written. Before relying on a file, function or path it names, confirm it still exists.

### 3. Read earlier transcripts

Use the script bundled with this skill. `<skill dir>` is the base directory shown when this skill is loaded. On Windows, if `python` is not available, use `py`.

```bash
# List earlier conversations for this project and the skills they used
# (the running conversation is excluded automatically)
python -X utf8 "<skill dir>/scripts/recall_sessions.py" --list

# Condensed transcript of the most recent earlier conversation (default budget 40000 chars)
python -X utf8 "<skill dir>/scripts/recall_sessions.py"
```

Choose which conversation to read from the list:

- By default, read the newest one. It is usually the conversation that was running before the switch.
- If the newest one is short or about a different topic than the work being resumed, use `--session N` to read entry N from the list. Use `--sessions 2` when more background is needed.
- If the user named a topic, pick the conversation whose title or first prompt matches it.
- If the newest conversation ended only minutes ago, it may still be open in another window. Point this out in the report.
- The most useful parts of the output are the **COMPACTION SUMMARY**, which condenses the earlier work, and the **last few turns**, which show the latest state and the next step.

### 4. Check against the current state

- If there is git, run `git status` and `git log --oneline -15`. Check whether the changes the transcript mentions were committed and whether anything changed afterwards.
- From the script's "Files edited" list, take the project files (skip temporary folders such as scratchpad or Temp) and check that their current content matches what the transcript last described.
- For jobs the transcript says were running (training or evaluation on a server, background tasks, schedules), **do not assume they are still running or finished**. List them as "to confirm". Do not connect to servers or act on them unless the user asks.

### 5. Reload skills

1. Build a candidate list from the script's "Skills / slash commands invoked" section, plus any skill that the project documents or memory say must be followed.
2. Match the candidates against the skills currently available. Ignore prefixes when matching: `anthropic-skills:paper-reader` and `paper-reader` are the same skill.
3. **Load only skills that provide rules or knowledge**, such as writing conventions, experiment-management rules or paper-reading guidance. Invoke each one with the Skill tool.
   **Do not invoke skills or commands that perform actions**, such as loop, schedule, ship, steward, code-review, security-review, init, morning, run, browser or computer-control skills, or built-in commands. List them in the report and let the user decide.
4. Note any skill used before that this account does not have, and flag it in the report. Usually it has not been uploaded to this account yet.
5. Follow the loaded skills' rules for all further work.

### 6. Report and wait

Reply in the user's language, with this structure. Be specific and cite the file or transcript each point comes from.

1. **What the project is:** one or two sentences.
2. **Current progress**
   - Done: with evidence, such as files, commits or document sections.
   - In progress: the step where the previous conversation stopped, and the last request that was not finished.
   - Next: the next step stated in the documents or in the previous conversation.
3. **Key decisions already made:** especially what the user approved or explicitly rejected, so it is not reopened.
4. **To confirm:** mismatches between transcripts and the current state, jobs that may or may not still be running, conversations that may still be open in other windows.
5. **Skills:** which were loaded, and which were used before but are missing from this account.
6. End by asking the user where to continue. **Do not start the next step on your own.**

Keep the report to about one screen. Put details behind file links rather than pasting transcript content.

---
*Part of "Practical Claude Code Skills for Chinese-speaking Master's Students" by Guanhsin OU — licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).*
