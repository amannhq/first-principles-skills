---
name: scope-to-minimum
description: Find the smallest version of a piece of work that would still do the job, show the gap between that minimum and the current plan or practice, and make everything in the gap justify itself. Use whenever something takes a lot of time or money for what it delivers, such as an over-engineered design, a bloated PR or MVP, a heavy process (reports, release checklists, approvals, meetings), a long CI pipeline, a sprawling test suite, gold-plating or premature abstraction, or when the user asks "what's the MVP", "simplest thing that could work", "cut scope", "YAGNI", "is this overkill", "do we need all of this".
license: MIT
---

# Scope to the Minimum

The gap between the smallest thing that would do the job and what you're doing now shows how much of the current way is habit rather than need.

## From the source

**The rule, word for word:**

> For anything that takes a lot of your time or money, work out the smallest version that would still do the job. Then ask why you are doing more than that.

**The idea.** Ask what the simplest, cheapest or fastest version would be if you started from nothing. The gap between that minimum and what you do now shows how much of the current way is habit rather than need.

**The source's examples.**
- A ten-page weekly report eats every Friday afternoon. Its reader, the manager, uses three numbers from it to plan the next week. Those three numbers take twenty minutes; the other three hours go into pages nobody reads. The diagram: a long "Now" bar labelled "Pages nobody reads" beside a tiny "Minimum" bar labelled "20 minutes".
- Mark thinks getting fit means a gym, an hour, four times a week, about six hours, so he does nothing at all. Rebuilt from the facts: twenty minutes at home, three times a week, about one hour. An oversized plan doesn't only waste effort; it can stop the work from happening at all.

## Procedure

### 1. Find who uses the output, and what they actually use
The job is defined by the consumer, not the producer. Check rather than guess: read the callers of the code, the consumers of the API or event, the usage logs and dashboards, who opens the report, which CI checks actually gate merges. Ask the consumer when it can't be read.

### 2. State the job in one line
From the consumer's real use. "Block merges that break the build or the unit tests", not "run CI".

### 3. Build the minimum from nothing
Imagine nothing exists yet. What is the smallest version that does exactly that job? Describe it and estimate its cost in the same unit as the current one (minutes, dollars, lines of code, hours per week, number of services).

### 4. Measure the current version
Real numbers where possible (`references/facts-in-software.md`): CI timings, lines in the diff, hours spent, monthly cost.

### 5. Make the gap justify itself
List everything the current version has that the minimum doesn't. For each item ask why it's there, and tag it:
- **needed:** someone uses it; cite who and the evidence
- **insurance:** it guards against a risk; name the risk and say whether it's real here
- **habit:** nobody can name the user or the risk

### 6. Recommend
Cut habit. Keep needed. Decide insurance explicitly, item by item, by the size of the risk; insurance can often move somewhere cheaper (run it less often, later, or only where the risk is). The minimum is a yardstick, not a demand: extras can stay, but each one should earn its place. Give the new cost.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

Use the source's Now vs. Minimum bars:

```
Job: <one line, from the consumer's real use>
Who uses it and what they use: <evidence>

Now:      ████████████████████  <cost>
Minimum:  ███                   <cost>

The gap:
| Item | Cost | Why it's there | Needed / insurance / habit | Keep? |
|------|------|----------------|----------------------------|-------|

Recommendation: <what to cut, what to keep or move>. New cost: <...>
```

## Examples

**CI pipeline (40 min).** Job: block merges that break the build or unit tests. Minimum: build plus unit tests on changed packages, about 6 min. Gap: full E2E on every push (insurance: move it to the merge queue), a Docker image build on every branch (habit: only `main` deploys), three lint jobs run separately (habit: make it one job). New cost: about 9 min.

**Feature PR (1,800 lines).** Job: let admins export users as CSV. Minimum: one endpoint streaming a query as CSV, about 80 lines. Gap: a generic export framework with pluggable formats (habit: one format, one caller), a background job queue (insurance: the export is 20k rows and takes 2 s [measured], so not needed yet).

## Hand-offs
- Not sure what the job really is → `find-the-real-goal`.
- The cost needs splitting before you can see the gap → `break-into-parts`.
- An extra exists because of an old rule → `inherited-limits-check`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · scope-to-minimum
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
