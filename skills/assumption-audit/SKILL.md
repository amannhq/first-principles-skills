---
name: assumption-audit
description: Audit a plan, spec, RFC, design doc, estimate, roadmap, PR description or an agent's own execution plan for hidden assumptions. List every belief it rests on (stated and implied), tag each as checked fact or assumption, and run the load-bearing ones through five questions (How do I know this is true? Where did this belief come from? Who gains if I believe it? What would prove it wrong? What would I do if it were not true?). Use whenever asked to "check the assumptions", "poke holes in this", "sanity-check this plan", "red-team this design", "what are we assuming", "is this realistic", before approving a big decision, and before executing your own large multi-step plan.
license: MIT
---

# Assumption Audit

From the inside, assumptions feel exactly like facts. This skill makes them visible in a plan and finds the few that would sink it.

## From the source

**The rules, word for word:**

> Write down everything you believe about the problem. Next to each belief, write "fact" or "assumption". Only count something as a fact if you have checked it yourself.

> Before you make a big decision, run the belief it depends on most through all five questions.

> Expect to feel awkward when you ask the basic questions. Ask them anyway, and notice how often nobody has an answer.

**The idea.** Most of what people "know" about a problem is assumption, believed without a check, and from the inside it feels exactly like fact. The source's example: someone sure they are "bad at maths" traces the belief to one failed test at twelve and a teacher who sighed. The fact is one failed test; everything else was built on top of it and has been making choices for them ever since. The source's chart has two columns, Facts and Assumptions, with one line under Facts and four under Assumptions. Expect a plan to look much the same.

Asking the basic questions feels awkward, as if you missed something everyone else understands, and that is where most people stop. Often nobody in the room knows the answer either: they followed what was there before them. The awkward feeling usually means you have found something nobody has checked in a long time.

**The five questions, word for word:**

- **How do I know this is true?** If the answer is "everyone says so", it is an assumption.
- **Where did this belief come from?** Many beliefs started with one person or one event, a long time ago.
- **Who gains if I believe it?** A belief that makes money for someone else deserves a closer look.
- **What would prove it wrong?** If you cannot think of anything that would, you have not really checked it.
- **What would I do if it were not true?** The answer often shows you the option you have been ignoring.

## Procedure

### 1. Extract every belief, stated and implied
Read the whole plan. Pull out what it says is true, and what it needs to be true without saying so. The implied beliefs are the dangerous ones. Look especially at:
- numbers: estimates, load, growth, costs, timelines
- "users want / need / will", "the customer asked for"
- how dependencies, vendors, libraries or other teams will behave
- "X is the bottleneck", "it will scale", "it's a small change", "no significant risks"
- what the current system does today
- who will do the work and what they already know

### 2. Give each belief a status
One of: **fact** (you read, ran or measured it, or quoted official docs for the exact version), **reported** (stated by the user or the plan's author, unchecked), **assumption**, or **refuted**. See `references/facts-in-software.md`. Numbers the author states about their own system ("2M images a month") are reported; claims about the future, other companies or vendors ("60% cheaper") are assumptions. Record the evidence. Where the plan cites a source, check whether that source actually supports it for this situation. If a belief is cheap to check from where you are (it's in the repo, the data or the metrics), check it.

### 3. Find the load-bearing beliefs
For each assumption ask: if this is false, does the plan fail, cost far more, or need a different approach? Mark load high, medium or low. Usually one to three are high. Those matter; the rest are notes. Put high- and medium-load beliefs in the table, and list the low-load ones in a single line under it, so the table stays readable.

### 4. Run each high-load assumption through the five questions
Answer each question concretely for this belief, with names, dates and numbers rather than generalities. "Who gains" includes vendors, the person whose idea it is, and anyone who would prefer not to do the alternative; say it plainly and without accusing anyone. Beliefs that stand or fall together, such as a claim and the only evidence for it, can share one block; name both in its heading.

### 5. Verdict per load-bearing belief
- **Holds:** it turned out to be checked; cite the evidence.
- **Check before committing:** give the cheapest check and who could run it (→ `riskiest-assumption-test` for anything that needs an experiment).
- **Redesign around it:** the five questions showed it is unlikely or unknowable; say what the plan looks like without it (question 5 usually points the way).

### 6. Report "nobody knows" plainly
If a belief has no source at all, say so directly. It will feel awkward; it is usually also the most useful line in the audit.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

```
## What the plan is
<one or two sentences>

## Beliefs
| # | Belief | Stated / implied | Status | Evidence | Load |
|---|--------|------------------|--------|----------|------|

Also assumed (low load): <one line>

## Load-bearing beliefs
### B<n>: "<belief>"
- How do I know this is true? ...
- Where did this belief come from? ...
- Who gains if I believe it? ...
- What would prove it wrong? ...
- What would I do if it were not true? ...
**Verdict:** holds | check before committing (<cheapest check>) | redesign around it (<how>)

## Summary
Facts: <n> · Reported: <r> · Assumptions: <m> · Refuted: <x> · Load-bearing assumptions: <k>
Before committing: <ordered list of checks, cheapest first>
Nobody could say where these came from: <list>
```

## Auditing your own plan

Before executing a large plan of your own (many files, a migration, irreversible commands), run a short version: list the beliefs the plan depends on, check the cheap ones in the repo, and show the user any high-load assumption you couldn't check before going ahead.

## Example (one belief)

Plan: "Move image processing to Lambda; it will cut costs by 60%."
B2: "Lambda will be cheaper at our volume." Implied, assumption, load high.
- How do I know? A vendor blog post, so an assumption.
- Where from? A case study of a spiky workload; ours is flat around the clock [measured].
- Who gains? The vendor; also whoever wants to build the Lambda project.
- What would prove it wrong? Pricing our actual 2.1M invocations × 3 s × 1 GB: one spreadsheet.
- If not true? Keep EC2 but right-size it (the instances run at 18% CPU).
Verdict: check before committing. Price it with real numbers (30 minutes).

## Hand-offs
- Testing a load-bearing assumption → `riskiest-assumption-test`.
- The plan's goal is unclear or names its solution → `find-the-real-goal`.
- A belief turns out to be an old rule → `inherited-limits-check`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · assumption-audit
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
