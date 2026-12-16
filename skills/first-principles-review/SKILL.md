---
name: first-principles-review
description: Review code, a diff or a pull request through a first-principles lens. Find patterns copied without their reasons, assumptions the code relies on but never checks, inherited rules carried forward, and work beyond the smallest change that does the job, and check the change can be explained in plain words. Use whenever asked for a "first principles review", to "challenge this PR", "question the approach", "is this over-engineered", "why is it done this way", or when reviewing a design-heavy change, a refactor, a new abstraction, a new dependency or framework, or code copied from elsewhere (another service, Stack Overflow, an AI suggestion). It questions the approach and complements a line-by-line bug review.
license: MIT
---

# First-Principles Review

A normal review asks "is this code correct?". This one asks "is this the right code, for reasons that are true here?".

## From the source

**The rules, word for word:**

> When you notice you are doing something because others do it, stop and check whether their reasons are also true for you.

> Write down everything you believe about the problem. Next to each belief, write "fact" or "assumption". Only count something as a fact if you have checked it yourself.

> When someone tells you "that is just how it is done", ask who first decided it and why. If the reason no longer applies, neither does the rule.

> For anything that takes a lot of your time or money, work out the smallest version that would still do the job. Then ask why you are doing more than that.

> Explain the problem out loud to someone who knows nothing about it. Wherever you get stuck or reach for a fancy word, you have found something you do not yet understand.

**What each rule catches, with the source's example.** The five lenses in step 3 apply them to a diff.
1. *Copying.* Someone becomes an accountant because their parents and brother did; it felt safe, but nobody checked it fitted them. In a diff: a pattern copied from another service whose reasons don't hold here.
2. *Facts vs. assumptions.* "I'm bad at maths" turns out to rest on one failed test at twelve. In a diff: what the code assumes about its inputs, callers or timing without enforcing it.
3. *Inherited limits.* Three generations cut the ends off a ham because the grandmother's pan was small. In a diff: an old workaround, magic number, retry or sleep carried forward.
4. *The minimum.* A ten-page weekly report whose reader uses three numbers. In a diff: abstraction, configuration or generality beyond what the goal needs.
5. *Plain words.* Feynman: if it can't be explained to first-year students, nobody really understands it yet. In a diff: names, comments or a PR description that lean on jargon.

## Procedure

### 1. Get the change and its stated goal
The diff (`git diff <base>...HEAD`, `gh pr diff <n>`), the PR description and the linked issue. Write the goal of the change in one line, with no solution in it.

### 2. Explain it in three plain sentences
What changed, why, and what happens differently for a user or caller. Wherever you get stuck, that's the first question for the author.

### 3. Look through five lenses
Read the diff and enough of the surrounding code (callers, config, tests) to check rather than guess.

1. **Copied or reasoned?** Patterns, abstractions, libraries, config or code blocks that come from elsewhere. What was the reason in the original context, and is it true here? (For example, a circuit breaker copied from a high-traffic service onto an internal cron job.)
2. **Unchecked assumptions in the code.** What must be true for this code to work: input shape, non-null values, ordering, a single caller, idempotency, timing, environment, size limits? Is each one enforced (validated, typed or tested, so a fact) or only hoped for (an assumption)? Read the callers to check.
3. **Inherited rules.** Does the change carry forward an old workaround, magic number, retry, sleep or limit? Is its reason still true? (→ `inherited-limits-check` for a deep dig.)
4. **The minimum.** What is the smallest change that achieves the goal? What in the diff goes beyond it: an abstraction with one implementation, configuration nobody sets, generality for cases that don't exist, a new dependency for a few lines? Each extra should earn its place.
5. **Explainable?** Do the names, comments and PR description say plainly what the code does, or lean on jargon that hides a step?

### 4. Write findings
Each finding cites `file:line`, the lens, what you saw, and a question or suggestion. Severity: **question** (the reason may exist; ask), **suggestion** (a simpler or safer way), **blocker** (an unchecked assumption that will fail, with evidence). Phrase findings as questions where the author may know something you don't. Basic "why?" questions can feel awkward to post; ask them anyway, because often nobody has an answer.

### 5. Say what's good
If the change is reasoned from the facts and minimal, say so in one line. Not every review needs findings.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

```
## Goal of the change
<one line, no solution named>

## In plain words
<three sentences>

## Findings
| # | Where | Lens | What I see | Question / suggestion | Severity |
|---|-------|------|------------|-----------------------|----------|

## The smallest version
<what the minimal change would be, and what in the diff goes beyond it>

## Questions for the author
1. ...
```

## Example finding

| # | Where | Lens | What I see | Question / suggestion | Severity |
|---|-------|------|------------|-----------------------|----------|
| 3 | `billing/retry.ts:18` | Copied or reasoned? | Exponential backoff with 7 retries, copied from `payments/` | `payments/` retries because the card network times out under load. This calls our own internal API, which returns 4xx for bad input; retrying those 7 times only delays the error. Retry only on 5xx and timeouts? | suggestion |

## Hand-offs
- A finding needs deep history → `inherited-limits-check`.
- The PR rests on a big unchecked belief → `riskiest-assumption-test`.
- For line-level correctness bugs, pair this with the repo's usual code review.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · first-principles-review
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
