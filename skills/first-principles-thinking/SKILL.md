---
name: first-principles-thinking
description: First principles thinking for software. Work through an open problem or decision from first principles with the one-page method. State the problem in one sentence, list every belief, cross out the ones nobody has checked, keep the facts, and build three different solutions from those facts alone before comparing with what others do. Use whenever the user says "think from first principles", "reason from first principles", "what do we actually know", or faces an open design, architecture, tooling, process or approach decision where the default is to copy others (for example "should we use microservices", "everyone uses X, should we?", "how should we handle auth, queues, caching or testing for this").
license: MIT
---

# First Principles Thinking

The general-purpose method of the pack. Use it for an open question that doesn't have a plan yet.

## From the source

**The rules, word for word:**

> When you notice you are doing something because others do it, stop and check whether their reasons are also true for you.

> Treat everything you believe about a problem as open to question, except the facts at the very bottom.

> Write down everything you believe about the problem. Next to each belief, write "fact" or "assumption". Only count something as a fact if you have checked it yourself.

> Once you have the facts, design your answer from them alone. Compare it with how others do it only after it is finished.

**The idea.** Every belief rests on other beliefs. Keep asking what each one rests on and you reach things that are simply true: the first principles. The source draws a pyramid whose bottom row is "First principles"; every row above is "Beliefs", open to change however long things have been done that way. Most of what people "know" about a problem is assumption, and from the inside it feels exactly like fact: one failed maths test at twelve becomes "I'm bad at maths" and quietly decides subjects and jobs for years. Breaking down is only half the work. The other half, which people skip, is putting the facts back together into a new answer (the source's picture: a scattered pile of blocks rebuilt into a new structure), and only then comparing with what others do.

**The one-page method, word for word:**

1. At the top of the page, write the problem in one sentence.
2. Below it, write everything you believe about the problem, one belief per line.
3. Cross out every belief you have not checked for yourself.
4. Circle what is left. These are your facts.
5. Using only the circled facts, write down three different ways to solve the problem.

**The source's two worked cases, which run this method end to end:**
- *No time to get fit.* Mark believes getting fit means a gym, an hour, four times a week (about six hours a week), so he does nothing. Those are three assumptions. The facts underneath (muscles get stronger against resistance that slowly gets harder; the heart gets fitter when made to work hard) don't mention a gym. Rebuilt: twenty minutes at home, three times a week, each session a little harder than the last. In software: "we can't add tests until we have a full end-to-end suite" usually rests on the same kind of assumptions; a few targeted tests around the modules that keep breaking fit into the time the team already has.
- *The course she didn't need.* Sara is saving for a $40,000, two-year marketing qualification so she can move into marketing. She checks: thirty job listings, then two people who hire. Both say they look for proof a candidate can bring in customers; the qualification only suggests it. Rebuilt: one free, measured campaign for a local business, taken to interviews, for a few months of evenings. In software: "we need SOC 2 before enterprise customers will buy" is worth checking the same way, by asking two real buyers what they actually look at.

## Procedure

### 0. Name the answer you would copy
Before anything else, write down the default answer: what most teams, the popular blog post, the last project or big tech would do. Then write why it works for *them*. Keep it aside for the end. Naming it up front stops it from quietly steering everything else.

### 1. The problem in one sentence
No solution words in it. "Let customers see order status within a minute of a change", not "add websockets for order status".

### 2. Every belief, one per line
Requirements, constraints, user needs, load, team skills, deadlines, what the current system does, what "can't" be done, and what the default answer assumes. Write down the obvious ones too.

### 3. Cross out the unchecked
Give each belief a status: fact (you read, ran or measured it), reported (the user said it, unchecked), assumption, or refuted. See `references/facts-in-software.md`. If an assumption is cheap to check now (read the code, query the data, look at the metrics), check it and re-tag it. Assumptions are crossed out: not false, just not something to build on. Reported beliefs stay, marked, so you can see which solutions depend on them. Keep the crossed-out list, with the cheapest check for each.

### 4. Circle what's left
These are the facts (plus reported beliefs, marked as such). If there are very few, that is a finding: say which checks would add the most.

### 5. Three different solutions from the facts alone
Each one must follow from the circled facts, and each must differ in **approach**, not just in a setting (polling every 30 s vs. every 60 s is one approach). Aim for at least one that the copied default would never have produced. For each: one line on how it works and which facts it relies on.

### 6. Only now, compare with the default
Put the copied answer from step 0 next to your three. Where it differs, ask which crossed-out belief would have to be true for the default to win. That belief is what to check next.

### 7. Recommend
Pick one, say why in terms of the facts, and name the belief it depends on most (→ `riskiest-assumption-test`).

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

```
## The answer we'd copy
<default>: works for them because <reason>. True for us? <yes / no / unknown>

## Problem
<one sentence>

## Beliefs
| # | Belief | Status | Evidence or cheapest check |
|---|--------|--------|----------------------------|
(crossed-out beliefs shown as ~~strikethrough~~)

## Facts (circled)
- F1 ...
- F2 ...

## Three ways to solve it
1. <approach>: uses F1, F3
2. <approach>: uses F2, F4
3. <approach>: uses F1, F2

## Compared with the copied answer
<differences, and which unchecked belief it depends on>

## Recommendation
<choice + reason>. Depends most on: <belief>. Test it next.
```

## Example (short)

Problem: "Let support staff find any customer's orders in under 5 seconds."
Copied answer: "Add Elasticsearch." It works for companies searching millions of free-text documents.
Facts: 40k customers [measured]; 95% of searches are by email or order ID [measured: support tool logs]; Postgres is already in place [read].
Three ways: (1) btree indexes on email and order ID; (2) a Postgres trigram index for partial matches; (3) Elasticsearch.
Compared: Elasticsearch only wins if free-text search over notes matters, a crossed-out belief nobody had checked.
Recommendation: (1) plus (2). Depends most on "95% exact-match searches"; confirm with one more week of logs.

## Hand-offs
- The request names a solution → start with `find-the-real-goal`.
- There's already a written plan → `assumption-audit`.
- Redesigning an existing system → `clean-slate-design`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · first-principles-thinking
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
