---
name: save-convo
description: "Use when the user asks to save, export, or archive the current working session as a readable conversation log, or invokes /save-convo. Produces a cleaned transcript — the real back-and-forth with reasoning, decisions, and pushback kept, and tool output redacted — saved as markdown. Can also reconstruct and save a PRIOR session from its Claude Code JSONL via the bundled helper scripts."
---

# Save conversation

Export a working session as a cleaned-up, readable conversation log in markdown:
the actual dialogue, with the *thinking* kept and the tool noise stripped. The
goal is a record a future reader (you, a teammate, or a later session) can skim
to understand what happened and *why* — not a raw transcript, and not a status
summary.

*(Adapted from Rhizeme's `rz:save-convo` skill at Softmax — faithful to her method, generalized to any project.)*

## Sibling skill: `decision-journal`

This skill and `decision-journal` are **independent but paired**. This one produces the *faithful
record* — the real back-and-forth, tool noise stripped. `decision-journal` produces the *distilled
why* — just the forks and the reasons, reorganized. If, partway in, you realize the user's real need
is the reasoning rather than the full transcript (or the reverse), **say so and suggest switching to
the other.** Use the one that serves the purpose, not the one that happened to be typed.

## Saving a previous session from JSONL

If the user wants to save a session other than the current one, use the helper
scripts bundled in this skill's directory (`$CLAUDE_PLUGIN_ROOT/skills/save-convo/`,
or wherever the skill was loaded from):

1. **Find the right JSONL file**: run `bash find-convo.sh` to list sessions for
   the current project with previews, or `bash find-convo.sh "keyword"` to search
   human messages for a phrase.
2. **Parse it**: run `python3 parse-convo.py <path-to-jsonl>` to get clean dialogue
   with tool actions summarized. The output is large — write it to a temp file and
   read that, then write the log.
3. Follow the same process below.

## Process

### 1. Determine metadata
- **Date**: today (YYYY-MM-DD).
- **Sequence number**: check existing logs for the same date and increment.
- **Slug**: short kebab-case summary of the main topic.
- **Participants**: who spoke, e.g. `[Michael, Claude]`.

### 2. Write the log
Save to a conversations folder in the current project — default
`conversations/YYYY-MM-DD-N-slug.md` (create the folder if needed), or wherever
the user asks. Start the file with frontmatter, then an H1 title and a 1–2
sentence summary of what the session was about:

```yaml
---
participants: [Michael, Claude]
---
```

Then write the dialogue using `**Name:**` for each turn.

### 3. What to keep
- Reasoning, sensemaking, analysis
- Questions asked and answers given
- Decisions made and *why*
- Disagreements, pushback, uncertainty
- Key insights and connections noticed
- High-level descriptions of what was built or changed

### 4. What to redact
Summarize tool actions in `*[italicized brackets]*` rather than reproducing output:
- `*[reads config.py]*`
- `*[edits api/routes.py to restructure the handler]*`
- `*[searches the repo for callers of `login()`]*`

**Do NOT include:** raw file contents that were read, diff or edit details,
grep/glob results, tool-call parameters, or loaded system prompts and skill text.
The reader has access to the same files — they don't need the content repeated,
they need to understand the *thinking* that led to the changes.

### 5. Preserve chronological order
Tool actions go where they actually happened, not front-loaded. If you read files
*in response to* a message, that action appears after the message. The log should
reflect the real sequence of events.

### 6. Voice and style
Write in the natural voice of the conversation. Don't over-formalize. Keep casual
turns casual and technical turns technical. It should read like watching two
people work together, not like formal meeting minutes.

### 7. Consider durable memory
If the session produced notable decisions, patterns, or new key files, consider
whether the project's long-term memory or docs should be updated too.

## Common mistakes
- **Including too much tool output** — the whole point is redaction; when in doubt, summarize.
- **Losing the reasoning** — "did X, then Y" is useless; the *why* is what matters.
- **Over-summarizing dialogue** — keep the real back-and-forth; don't collapse a 5-turn discussion into one line.
- **Forgetting the summary** — the opening sentence(s) help a future reader judge relevance.
- **Reordering events** — if you read files in response to a message, don't place the read before it.
