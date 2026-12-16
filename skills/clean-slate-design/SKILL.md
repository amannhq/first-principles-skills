---
name: clean-slate-design
description: Redesign a system, service, module or process from the ground up. Gather the facts it must satisfy, design only from those facts without looking at the current design or at how others do it, then compare with the current system afterwards and decide what to change. Use whenever someone wants a rewrite or re-architecture, asks "if we built this today", "design it from scratch", "greenfield version", "what would the ideal architecture be", when a system has been patched for years and the current design is the only one anyone can imagine, or before copying a competitor's or a popular reference architecture.
license: MIT
---

# Clean-Slate Design

Breaking a problem down is only half the work. The other half is putting the facts back together in a new way, without copying how it was done before.

## From the source

**The rules, word for word:**

> Once you have the facts, design your answer from them alone. Compare it with how others do it only after it is finished.

> Treat everything you believe about a problem as open to question, except the facts at the very bottom.

> Before you look for solutions, write down what you are really trying to achieve, in a way that does not mention any solution.

**The idea.** Breaking a problem down is only half the work. The other half is putting the facts back together in a new way, without copying how it was done before. Every belief rests on others; dig until you reach what is simply true (the source's pyramid has "First principles" as its bottom row and "Beliefs" stacked above, all open to change). Build only from that bottom row, and keep the goal free of any solution so the old design can't sneak back in.

**The source's example.** Having found that rocket materials cost about 2 percent of a rocket's price, Musk didn't try to buy rockets more cheaply. SpaceX bought the raw materials and built most parts itself, then learned to land its rockets and fly them again, which the older makers had never done, and its launches came to cost a fraction of what others charged. The materials had been cheap all along; what changed was building from them instead of from the old way. The diagram: a scattered pile of blocks labelled "Facts", then the same blocks arranged into "A new answer". A clean-slate design can do things the copied one never could, not just the same things more cheaply.

## Procedure

### 1. The goal, with no solution in it
What the system is for, in terms its users would recognise, measurable where possible. (Use `find-the-real-goal` if this isn't clear.)

### 2. Gather the facts the design must satisfy
Each with evidence (`references/facts-in-software.md`): measured load and growth, data volume and shape, the latency and freshness each consumer actually needs, contracts and APIs that can't change, regulations, budget, team size and skills, deadlines. Get these from the code, the data and the consumers, not from the old design doc.

### 3. Separate out beliefs that come only from the current system
"We need a queue between A and B", "orders and inventory must be separate services", "this needs a nightly batch". These describe the current design, not the problem. List them as assumptions and don't build on them.

### 4. Freeze the fact list
Number the facts. The design may use only these.

### 5. Design from the facts alone
Don't open the current architecture while doing this, and avoid the current system's names for things (they carry its shape). For every component, write which fact requires it. A component with no fact behind it doesn't go in. Sketch two variants if that's cheap.

### 6. Only now compare
Put the fact-built design next to the current system (and any reference architecture being considered). For each difference ask: does the current design have this because of a fact I missed? If yes, add the fact and revise. If no, it's habit, and a candidate to change.

### 7. Decide what to do
A clean-slate design doesn't have to mean a big-bang rewrite. Usually the result is a target to move toward step by step. List keep, change and remove, and name the riskiest change (→ `riskiest-assumption-test`).

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

This mirrors the source's diagram: scattered facts, then a new structure.

```
## Goal
<no solution named>

## Facts (frozen)
| # | Fact | Evidence |
|---|------|----------|

## Beliefs from the current system (not used)
- ...

## Design from the facts
- <component>: required by F2, F5
- <component>: required by F1
(variant B, if any)

## Compared with the current system
| Aspect | Current | From facts | Fact missed, or habit? |
|--------|---------|------------|------------------------|

## Plan
Keep: ... · Change: ... · Remove: ... · Test first: <riskiest change>
```

## Example (short)

System: a notification service with 6 microservices, Kafka and a scheduler, built in 2018.
Facts: 40k notifications a day [measured]; 95% email, 5% push [measured]; delivery within 5 minutes is fine for every consumer [read: product spec, confirmed with the teams]; the `/notify` API must stay [read: 14 callers].
Design from facts: one service with a Postgres-backed job table and two senders. No fact requires Kafka (40k a day is about 0.5 per second).
Compared: Kafka was added in 2018 for an SMS volume that never arrived [git log], so it's habit. The separate template service matches a real fact (marketing edits templates without deploys), so keep it.

## Hand-offs
- Testing the riskiest change → `riskiest-assumption-test`.
- Checking the new design's own assumptions → `assumption-audit`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · clean-slate-design
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
