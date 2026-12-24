---
name: decision-journal
description: >-
  Write a "decision journal": a compact narrative handoff that captures the reasoning behind a
  piece of work — the options weighed, the dead ends and reversals, and WHY each choice landed
  where it did — so a future agent, another model, or a teammate inherits the thinking, not just
  the conclusions. Use when the user asks to save / capture / hand off a session or project as a
  narrative, to write up "the why behind the decisions," to create a design or decision journal,
  or to bring a fresh agent up to speed on how we got here. This is NOT a status summary and NOT
  a transcript — it is the story of the choices and the forks.
---

# Decision journal

## What this is for

A normal summary (and the auto-compaction summary) records **conclusions and current state**. It
answers "where are we?" It throws away the part that is hardest to reconstruct and most valuable
to a newcomer: **why** the work landed where it did — what else was considered, what was tried and
abandoned, and what tipped each call. A fresh agent handed only the conclusions tends to treat them
as gospel and can't tell which are load-bearing, which were close calls, and which are still open.

A **decision journal** fixes that. It narrates the *path*: in sequence, including the options
weighed, the turns reversed, and the reason behind each choice. It is deliberately **more compact
than the session** (distilled, not transcribed) while being **more complete on reasoning** than a
status summary.

Reach for it when the user says things like: "save this session," "write a handoff," "capture the
why," "make a design/decision journal," "get the next agent up to speed," "I want another model to
inherit this context."

**Read `EXAMPLE.md` in this skill folder** — a real multi-session design handoff (~1800 words) that
is the gold standard for shape, voice, and level of detail.

## The core principle

> Narrate the forks, not just the finish line. For every real decision, a reader should be able to
> see what *else* was on the table and what made this the answer.

If a sentence states a conclusion with no "why," no alternative, and no history, it probably belongs
in the summary, not the journal.

## Sibling skill: `save-convo`

This skill and `save-convo` are **independent but paired**. `save-convo` produces the *faithful
record* — the real back-and-forth, tool noise stripped. This one produces the *distilled why* — the
forks and the reasons, reorganized. If, partway in, you realize the user's real need is the full
transcript rather than the reasoning (or the reverse), **say so and suggest switching to the other.**
Use the one that serves the purpose, not the one that happened to be typed.

## What to capture (and what to leave out)

**Capture:**
- **Genuine decision points and forks** — moments where it could have gone more than one way.
- **For each fork:** the options considered, what tipped it (evidence, an argument, reading a
  source, a constraint surfacing), the resolution, and the **reason**.
- **Reversals and dead ends** — "we first thought X; that was wrong; here's the correction and why
  it matters." These are the single most valuable entries. Flag them explicitly.
- **The human↔agent interplay** — who proposed, who pushed back, who caught the mistake. Keep it;
  it tells the reader how decisions actually get made here.
- **Small but consequential slips** — a sloppy framing that was caught and dropped. Little wrong
  turns quietly bloat a design; recording them teaches the reader to watch for the same.
- **Doors left open on purpose** — a decision deferred *deliberately*, with the trigger that will
  settle it later. Distinguish these from things simply not yet discussed.

**Leave out:**
- **Mechanics and logistics that don't bear on the decisions** — exact commands, file-moving,
  install steps, retry loops. Say so in a one-line scope note so the reader knows it was a choice.
- **Blow-by-blow transcript.** Collapse ten exchanges that reached one decision into that decision.
- **Pure status** ("X is done, Y is pending"). That's the summary's job; link to it or keep it to
  the one-glance section.
- **Anything the reader can already see.** They have the same repo and files you did — don't
  reproduce file contents, diffs, or command output. Name the action in a few words and move on.

## Structure (a flexible template — use the beats that fit)

Not every journal needs every beat. A design session leans on forks and convergence; a debugging
session leans on hypotheses-tried-and-killed; a research session on sources-weighed. Keep the spine:
**preamble → numbered narrative of decisions in sequence → quick-hit settled points → one-glance
summary → open questions.**

1. **Title + "What this is."** One short paragraph: this is the *path*, not the conclusions; name
   where the conclusions live (the charter, the code, the summary); and tell the reader to read it
   *so the decisions aren't inherited as gospel.*
2. **Cast.** Name the people and their roles, and — crucially — the **key sources or evidence** that
   decisions turned on (a reference doc, a repo you read, real user data, a benchmark). Many forks
   resolve because someone *read the actual thing*; the reader should know what that thing was.
3. **Scope note.** One line on what you deliberately omitted (e.g. "build/infra mechanics left out —
   they don't bear on the design").
4. **Numbered narrative sections**, roughly chronological. Each section = one decision, turn, or
   theme. Within it: the fork (what options), what tipped it, the resolution, the **why**. Give
   reversals and slips their own clearly-labeled sections.
5. **Settled points — each with its reason.** A bulleted list of the smaller decisions that don't
   need a full section, every bullet carrying its one-clause "why."
6. **(If useful) How it works now.** A short mechanism walk-through of the thing you converged on.
7. **The design/plan in one glance.** The compact current picture — this is the one place pure
   conclusions belong.
8. **Open questions / live experiments.** What's genuinely unresolved, and (where known) what will
   decide it.

## Voice and length

- **Plain, direct, specific.** Prefer "we first labeled the Log as the Journalist; that's wrong
  because the Log is a passive store" over "an initial mapping was subsequently refined."
- **Quote the pivotal human question or the one-line reaction** when it carries the turn ("a lot
  cleaner than I'd expected"). It anchors the reasoning in how it actually happened.
- **Bold the claim, then give the why.** Scannable, but never a conclusion without its reason.
- **Compact by construction.** Even a long, multi-session effort should land in roughly
  1,000–2,500 words. If it's longer, you're transcribing, not distilling. One decision, one section.

## Pull the raw session first (recommended for long or compacted work)

Reconstructing only from your in-context memory is lossy — exactly when it matters most, after a
long or already-compacted session. Two helper scripts are bundled in this skill's directory
(`$CLAUDE_PLUGIN_ROOT/skills/decision-journal/`, or wherever the skill loaded from) to rebuild from
the actual transcript:

1. `bash find-convo.sh` lists this project's Claude Code sessions with previews; `bash find-convo.sh
   "keyword"` searches human messages for a phrase.
2. `python3 parse-convo.py <path-to-jsonl>` turns a session into clean dialogue with tool actions
   summarized. Write it to a temp file, read that, and mine it for the decision points.

Work from the transcript, not memory, whenever the session is long or has been compacted.
(These are the same helpers the `save-convo` skill uses — borrowed, with thanks, from Rhizeme.)

## How to build it

1. **Reconstruct the arc.** Read the conversation; if there's a compaction summary or a session
   transcript, use it. You're mining for *decision points*, not events.
2. **List the forks first.** Before writing prose, jot the 6–12 real decisions/turns. If a moment
   had only one possible outcome, it's probably not a fork — demote it to the settled-points list or
   drop it.
3. **For each fork, fill the quartet:** options → what tipped it → resolution → why. If you can't
   name what tipped it, you don't understand the decision yet — go find it in the history.
4. **Hunt specifically for reversals and dropped ideas.** They're easy to lose because the final
   state hides them, and they're the highest-value content. Include at least the ones that changed
   the shape of the work.
5. **Separate "settled (with reason)" from "still open."** Don't imply more certainty than exists.
6. **Write the one-glance summary last**, from the body — it should need no new information.
7. **Offer the user a correction pass.** You may have mis-remembered which fork resolved which way;
   invite them to flag anything wrong or missing. (This is how the example was finalized.)
8. **Consider durable memory.** If the session set lasting decisions or conventions, update the
   project's long-term memory or docs too — not just this journal.

## Where to save it

- Default: in the project's repo under `docs/` (e.g. `docs/design-journal.md`), so it versions with
  the work — **unless** the content is personal/sensitive or the repo is shared, in which case ask,
  and prefer a non-repo location.
- If it's a standalone session capture not tied to a repo, ask the user where it lives, or propose a
  dated, sequenced file (e.g. `conversations/YYYY-MM-DD-N-slug.md`, or `~/<project>-journal-YYYY-MM-DD.md`).
- Say "created/saved," and confirm the path.

## Anti-patterns (if you catch yourself doing these, stop)

- Producing a **status report** in disguise ("Completed: … Pending: …").
- Listing **conclusions with no why, no alternative, no history.**
- A **tidy straight line** that hides the back-and-forth — the forks *are* the content.
- **Transcribing** the conversation instead of distilling it.
- Dropping the **reversals** because the final design looks clean without them.
