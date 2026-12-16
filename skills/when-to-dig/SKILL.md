---
name: when-to-dig
description: Decide whether a software problem deserves first principles thinking or just the standard answer, then send it to the right first-principles skill. Use this first whenever someone says "first principles", "think from first principles", "go back to basics", "question everything", "why do we do it this way", is stuck after the usual fixes failed, faces a big or hard-to-undo decision (migration, rewrite, architecture, new database or framework, vendor choice), or the team follows a practice nobody can explain. Also use it when unsure which first-principles skill fits. It also says plainly when a task is routine and should just be copied.
license: MIT
---

# When to Dig

The entry point for the first-principles pack. It does two jobs: decide **copy or dig**, and if dig, pick the **right skill** for the problem.

## From the source

**The rules, and the three situations, word for word:**

> Copy for small, everyday decisions. Save first principles thinking for the problems where you are stuck or where a lot is at stake.

> When you notice you are doing something because others do it, stop and check whether their reasons are also true for you.

> It is worth the effort in three situations: when you are stuck and the usual answers have stopped working, when a decision is large and hard to undo, and when everyone around you does the same thing without being able to say why. In those cases, the time spent digging pays back many times over.

**The idea.** Most people solve problems by copying what worked for others, and for everyday problems that is the right call because it is fast. The catch is that a copied answer brings along every assumption behind it, wrong ones included, and hides the reasons, so you can't tell when they stop applying to you. The source's example: someone becomes an accountant because their parents and older brother did. It felt safe, but nobody checked whether it fitted them.

The source draws this as a balance scale: the light pan holds an egg ("Small: copy"), the heavy pan holds a block ("Big: dig"). This skill is that scale.

## Why this gate exists

First principles thinking is slow and tiring. Run on everything, it burns the time it was meant to save: "There is no need to reason from the ground up about how to boil an egg." Most software tasks (naming, a standard CRUD endpoint, a well-known library for a solved problem, a reversible config change) should be copied. Saying "copy this" quickly is a correct and useful answer from this skill.

## Step 1: Check the three triggers

For each, answer yes or no with one line of evidence from the conversation or the code. Don't say yes just to make the problem feel important.

1. **Stuck.** The usual answer was tried and did not work. Signs: the same bug fixed more than once, "we already tried X", tuning didn't help, a limit raised twice, tests pass but production fails.
2. **Large and hard to undo.** Getting it wrong is expensive or slow to reverse. Signs: data migrations, schema or public API changes, a new database, framework or vendor, rewrites, auth or security models, big recurring spend, team structure.
3. **Nobody can say why.** A practice, rule or convention is followed but nobody can give the reason for it. Signs: "we've always done it", "don't touch that", copied config, a process step nobody owns. This is about how things are *done*, not about an unexplained bug or symptom; an unexplained symptom is a clue inside "stuck", not a separate trigger.

## Step 2: Decide

- **No trigger is yes → COPY.** Name the standard approach worth copying, say in one line why copying is fine here, and get on with the task. Don't run the other skills.
- **One or more is yes → DIG.** Go to step 3.

## Step 3: Route

Pick the skill that fits the shape of the problem. If two fit, pick the one for what is in front of you right now, and name the next one.

| The problem looks like | Use | Core move (if the skill isn't installed) |
|---|---|---|
| A bug or failure that keeps happening, or a fix that didn't hold | `debug-from-first-principles` | Ask why until you reach a cause you can change; make each answer a checked fact |
| A request or ticket that names its solution ("add a cache", "move to Kafka") | `find-the-real-goal` | Restate the goal with no solution in it, then list other ways to reach it |
| An open problem or decision with no plan yet | `think-from-first-principles` | List every belief, cross out the unchecked ones, build three options from what's left |
| A plan, spec, RFC, estimate or design doc to check | `assumption-audit` | Tag each belief fact or assumption; run the load-bearing ones through the five questions |
| Something slow or expensive (build, latency, bill, bundle) | `break-into-parts` | Split it into parts with real numbers; find the biggest part and what it is really made of |
| Too much effort for what it delivers (process, PR, MVP, pipeline) | `scope-to-minimum` | Find the smallest version that does the job; make everything beyond it justify itself |
| A convention, limit, workaround or config nobody can explain | `inherited-limits-check` | Find who decided it and why; if the reason is gone, so is the rule |
| A system or module to redesign | `clean-slate-design` | Design from the checked facts alone; compare with the current system only afterwards |
| About to commit to something costly (migration, rewrite, new dependency) | `riskiest-assumption-test` | Find the belief the plan leans on most; test it small and cheap before committing |
| An explanation, PR description, postmortem or doc that's hard to write | `explain-it-simply` | Explain it in plain words to a newcomer; every place you stall is a gap |
| A diff or pull request to review | `first-principles-review` | Ask of the change: copied or reasoned, assumed or enforced, inherited, beyond the minimum, explainable |

If the chosen skill isn't installed, apply its core move from the table yourself, and use `references/facts-in-software.md` for what counts as a checked fact.

### Common chains

- **New feature request:** find-the-real-goal → think-from-first-principles → riskiest-assumption-test
- **Recurring incident:** debug-from-first-principles → inherited-limits-check (if the cause is an old rule) → explain-it-simply (for the postmortem)
- **Cost or speed problem:** break-into-parts → scope-to-minimum → riskiest-assumption-test
- **Redesign:** find-the-real-goal → clean-slate-design → assumption-audit → riskiest-assumption-test

## Output

Keep it short. This is a gate, not the analysis.

```
## Copy or dig?
Stuck: yes/no — <evidence>
Large and hard to undo: yes/no — <evidence>
Nobody can say why: yes/no — <evidence>

Verdict: COPY | DIG
Next: <skill> — <one line on why>   (for COPY: the standard approach to copy)
Then: <optional next skill in the chain>
```

What comes after the block depends on what the user asked:

- **They asked "should we dig or just do X?"** Answer that question and stop: the block, two to four sentences on why, and the first one or two cheap checks that would settle it. Then offer to run the next skill. Don't run the full analysis unasked; the user wanted a decision, and a 700-word investigation buries it. Aim for under 300 words.
- **They asked you to solve the problem** (and the gate was your own first step). Keep the block to its five lines, then go straight into the chosen skill (or into the task itself, for COPY).

## Examples

**Input:** "Which date library should we use in our new React app?"
**Verdict:** COPY. Not stuck, easy to swap later, and the reason others pick a maintained library applies to us too. Use what the rest of the codebase uses; if nothing, a widely used maintained one.

**Input:** "Our nightly ETL job has failed three Mondays in a row. We bumped the timeout twice."
**Verdict:** DIG. Stuck: the timeout was raised twice and it still fails. Next: `debug-from-first-principles`. Why only Mondays is the first thing to explain.

**Input:** "The CTO wants us to move from Postgres to a distributed SQL database next quarter."
**Verdict:** DIG. Large and hard to undo. Next: `find-the-real-goal` (what is the move meant to achieve?), then `riskiest-assumption-test`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · when-to-dig
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
