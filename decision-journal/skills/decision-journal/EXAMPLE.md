> **Worked example.** A real decision journal produced for the Open Loops project — the
> handoff that brought a fresh agent (a different model, on a new machine) up to speed on
> *why* the design is what it is. ~1800 words covering a multi-session design process. Study
> the beats: the "what this is" preamble, the cast (note how it names the **source** that
> settled many forks), the explicit scope note, numbered decisions in sequence with reversals
> called out by name (§3, §7), "settled points" each with a reason (§8), the one-glance
> summary, and the open questions. Your subject may differ; the shape carries over.

---

# Open Loops — Design Journal (the *why* behind the decisions)

**What this is.** The `charter.md` and the coglet job descriptions (`face.md`, `define.md`,
`worker.md`) are the *conclusions*. This file is the *path we took to get there* — in
sequence, including the options we weighed, the turns we reversed, and the reason behind
each choice. Read it so the design isn't inherited as gospel: almost every choice here has
a "why," and several started out differently before we converged.

**Cast.** "Michael" = the owner/designer. "Claude" = the assistant he designed this with.
"Emmett's material" = the Softmax cogent/coglet reference architecture — the `coglet` repo's
`docs/cogent-design/` plus the architecture-primer snapshot. Many decisions turned on reading
that material and discovering the real system already answered a question we were debating.

*(Build/infra mechanics — moving boxes, exact commands — are deliberately left out; they
don't bear on the design.)*

---

## 1. Starting point: a life-system drawn as an org chart

Michael runs his life on GTD (Getting Things Done) and had drawn his personal system as an
**org chart** of boxes: You, Collect, Inbox, Define, Reminder, Worker, Mechanic, Front desk,
Log, Record keeper, Task board, Supervisor. The framing from the very start was the important
part: treat the whole thing as **one Softmax *cogent*** — a self-editing team of small,
always-on programs (*coglets*) — not a static app someone hand-maintains.

## 2. Reality-check against real ring notes

Before trusting the chart, we checked it against **19 real voice notes** Michael had captured
on his Pebble ring over a few days of actual use. The chart mostly held, but four things
changed because of what real captures (not guesses) demanded:

- **"Look things up" is a frequent, first-class branch** (e.g. "how old was Gandhi?"). Pulled
  into v1 as low-risk "answer a question, text it back." Anything that *spends money* (ordering,
  booking) was deferred.
- **One slip often holds several items** (a task + a feature idea + a complaint). So **Define
  must split one capture into many**, not merely tag it.
- **Journaling/reflection is its own home**, distinct from tasks / projects / someday.
- **Not all feedback is a code fix.** Some is a real-world problem to hand *back* to Michael
  (e.g. "the Pebble app has to stay foregrounded to sync" — a reliability risk, not a bug in
  our code). The system must know the difference.

## 3. Crosswalk to Emmett's model — and a correction worth keeping

We mapped every hand-drawn box onto Emmett's coglet vocabulary (his canonical types — Router,
Interface, Factory, Memory/Database; relational patterns — Optimizer, Reporter, Ownership; and
named reference coglets like FaceCoglet, Journalist, FactoryCoglet, OptimizerCoglet).

- **A wrong turn we caught and fixed:** we first labeled the **Log** as "≈ Journalist." That's
  wrong, and the fix is conceptually important. The **Log is a passive *store*** (the
  journal/ledger). The **Record keeper is the active *Journalist*** — the coglet that *reads*
  the journal and narrates/indexes it. Store vs. narrator is a real split in Emmett's model;
  conflating them hides *who does the work*.

## 4. The conceptual turn: what actually runs, and who keeps it coherent

Michael asked the questions that reshaped the whole mental model:

- **"How does the system reorganize its own org chart as new coglets appear? Is that a
  Founder's job? What keeps it coherent?"** → There is **no human redrawing the chart.** The
  hub's **Optimizer + Factory** propose and build changes; a **human-approval gate** is where
  Michael signs off. Coherence comes from *evidence + gates*, not a manual overseer.
- **"Are the coglets activating each other?"** → No. Key realization: **coglets never talk
  directly.** They exchange messages only through the runtime/router. The "wiring" in the chart
  is really **mail-delivery rules** (who receives which message), not cables the coglets hold.
- **What a coglet *is*, as files:** a thin compiled **Wasm** shell + prompt/skill text + a
  **manifest** (what it's permitted to do) + its own `/data` + `/logs`. The always-on
  **runtime/daemon (`cogletd`)** is what loads and runs them — *cartridge vs. console*: the
  code can't run itself; the daemon runs it.

## 5. The biggest convergence: from "five coglets + a script" to "three domain coglets"

Our earlier plan was **five coglets + a dumb Supervisor script**: Collect, Define, Worker,
Reminder, Mechanic — plus a plain, non-learning Supervisor as a backstop.

Then we read the **real `coglet` repo** and found that **most of those boxes are standard hub
infrastructure that comes for free.** Every runtime that joins a cogent runs a **hub** =
Router + Optimizer + Journalist + Memory + Factory. So:

- Mechanic (self-repair) = the free **Optimizer + Factory + Journalist**.
- Log / Task board = the free **Memory + Journalist**.
- Supervisor = the **runtime itself**.
- Collect / front desk = the **Interface** (our Face).

**What's actually left for *us* to build: three domain coglets — Face, Define, Worker.**
Michael's reaction: "a lot cleaner and easier than I'd expected." We trusted the cut because
it came from Emmett's *actual code*, not a guess, and it matched instincts we'd already
formed (one front desk; shared memory; backtest + sign-off).

## 6. The Worker/Reminder fork — settled by Emmett's code, not by preference

Michael pushed hard on a real question: **should "Reminder" be its own coglet?**

We'd been using a **splitting rule**: give something its own coglet when its *kind of feedback*
differs ("that nudge came at a bad time" vs. "make the message shorter") **or** its *rhythm*
differs (scheduled vs. on-demand); otherwise keep it as a *skill* inside one coglet.

Reading Emmett's code changed the answer: he treats **"wake me later" as a *capability*
(`runtime.timer`), not a role.** Coglets split by **role** (face / doer / hub), not by schedule.

- **Decision:** v1 has **one Worker that sets its own timers.** No separate Reminder coglet.
- **Door left open on purpose:** let the **Optimizer's evidence** decide later whether to split
  Reminder off. That becomes the system's **first self-reorganization experiment** — a concrete
  way to watch the self-editing machinery actually do something.

This was a genuine difference in *how to divide the labor*, confirmed from his code — not an
oversight on his part or ours.

## 7. A small slip worth recording: "voice"

Claude described v1's channels as "ring + Telegram + voice." Michael caught that **"voice" was
redundant** — the ring *is* the voice-capture channel; there is no separate live-voice feature
in v1. Dropped. (Kept here because small sloppy framings can quietly bloat a design.)

## 8. Other settled points — each with its reason

- **One front desk (Telegram).** It carries different message *types* — nudges, answers,
  approvals. But an **outbound message to a third party** goes by *that person's* best channel,
  and **only after Michael approves.** Why: one coherent inbound interface; a human gate on
  anything outward or money-spending.
- **Notes are a library, not a queue.** "Doing" *reads* project notes; nothing silently loops
  back into the inbox. A reactivated idea is a **fresh capture** that Define *links* to the
  existing project page. Why: no invisible re-queuing behind Michael's back.
- **Shared Memory vs. private `/data`.** Shared facts live in the hub Memory; each coglet keeps
  its own private `/data`. Matches the repo's model.
- **Per-item tracing.** Every inbox item gets an id (= its `correlation_id`) and an
  **append-only trace** (classified → routed → result). One slip can fan out into child items
  (task / message / reminder), each with its own trace linking back to the parent. The **Log is
  a thin index** over those traces plus system events; big artifacts are their own records the
  trace points at, not inlined. Grounded in the repo's correlation_id + journal + policy-revision
  (TreeHash) model.
- **Self-repair must be in v1.** Without the Mechanic / self-editing loop, the core idea is
  missing. Breakage uses a **separate alarm route**, so a broken system can still shout for help.
- **Secrets live in adapters** — never in a coglet's `/code` or `/data`. (Both Emmett's rule and
  Michael's own stance.)

## 9. How the system edits itself (what we're building toward)

1. A complaint or "I need help" reaches the **Face**.
2. Face emits a `feature.request` → **Router** → **Code Optimizer**.
3. Code Optimizer files a **Factory ticket** with **gates**: `journal_replay` (always required —
   the *backtest* against real past events) and `human_approval` (yes/no — Michael's sign-off).
4. **Factory** builds + tests; produces a candidate patch.
5. **Optimizer** applies it on **probation with rollback**; emits `feature.update`.
6. **Face** tells Michael what changed.

Two speeds: fast context fixes run through the **Journalist** in seconds (no build); real
behavior changes take the slow build-and-gate path above.

## 10. A sequencing call: why we're *not* testing the "Founder" yet

Michael asked whether we should hand the Founder the missing pieces and watch it propose them —
a nice test of the self-building premise. We decided **v1 is still too thin** for that to be
meaningful; the self-reorg experiments (starting with Worker/Reminder) come **once there's real
evidence** for the system to reason over. Premature self-building would just be theater.

## 11. Build-for-real decisions

- **Build on the real runtime** (not a mockup). The `coglet` repo is public, Rust, Wasm-sandboxed,
  and this is a real Softmax project — so v1 is a genuine cogent on the genuine runtime.
- **Pin the upstream.** The repo churns dozens of commits a day, so we **pin a commit** (currently
  `e3d4755e`) and bump deliberately. See `COGLET_PIN.txt`.
- **Build-here-deploy-there.** Develop/build on a dev box; ship only built artifacts to the
  hardened deploy host (`agent-sandbox`). The deploy host needs no source and no toolchain.
- **De-risked with a tracer bullet.** We proved the real runtime builds and that a stock **echo
  coglet runs end-to-end** — so "a coglet really runs here" is established fact, not hope.
- **Repo naming.** Open Loops is its own repo, **`open-loops-cogent`** — the `-cogent` suffix
  avoids colliding with a future "open loops" *coworld* namespace. The runtime identity stays
  `cog://loops`.

---

## The design in one glance (as of today)

- **We build:** three domain coglets —
  - **Face** — the single human interface (in and out).
  - **Define** — splits a capture into tagged items; links to existing projects.
  - **Worker** — on-demand skills (look-up, draft+send); sets its own timers for nudges.
- **We get free from the hub:** Router, Optimizer, Journalist, Memory, Factory, and the
  runtime-as-Supervisor.
- **v1 I/O:** the ring (capture) + Telegram (front desk). Gmail / Calendar come later.
- **Non-negotiables:** self-repair in v1; backtest + human approval on changes; one front desk;
  outbound-to-others only after approval; secrets only in adapters.

## Open questions / live experiments

- **Reminder:** stay a Worker skill, or split into its own coglet? Let the Optimizer's evidence
  decide — the first self-reorganization experiment.
- **Define:** its own coglet, or folded into Face? Still open.
- **Cog name:** `cog://loops` is a placeholder to confirm.
