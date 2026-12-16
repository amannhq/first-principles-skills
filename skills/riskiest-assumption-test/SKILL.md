---
name: riskiest-assumption-test
description: Before committing to a plan, find the one belief it depends on most and design a small, cheap test that could prove it wrong, such as a spike, prototype, benchmark, load test, shadow traffic, canary, feature flag or partial rollout, with pass and fail decided in advance. Use whenever the user is about to commit to something costly or hard to undo (a migration, rewrite, new database, framework or vendor, big refactor, architecture change, launch, pricing or infra change), asks "how do we de-risk this", "what should we spike first", "will this actually work", "proof of concept", or says the plan "should" work.
license: MIT
---

# Riskiest Assumption Test

An answer built from first principles is only as good as the facts underneath it. Find the belief the plan leans on most, and test it cheaply before betting the plan on it.

## From the source

**The rules, word for word:**

> Find the one belief your new plan depends on most, and test it in a small, cheap way before you commit to the plan.

> Before you make a big decision, run the belief it depends on most through all five questions.

**The idea.** An answer built from first principles is only as good as the facts under it. If one "fact" turns out to be an assumption, everything built on it can be wrong, however careful the reasoning. So find the belief the plan leans on most, and test that one, small and cheap, before committing.

**The source's example.** Someone works out that they could earn a living selling cakes from home. The sums are careful, but they all rest on one belief: people nearby will pay $30 for a cake. Before quitting their job, they sell at a weekend market a few times. If nobody buys, they have lost a few weekends instead of their income. The diagram: Plan → Small test → works → Commit; fails → Stop.

**The five questions**, for finding and sharpening the belief: How do I know this is true? Where did this belief come from? Who gains if I believe it? What would prove it wrong? What would I do if it were not true?

## Procedure

### 1. The plan and the cost of committing
One or two sentences for the plan. Then what committing costs: time, money, and how hard it is to undo.

### 2. List what the plan depends on
The beliefs that must be true for it to work: performance, compatibility, behaviour of a dependency, where the time or cost actually goes, user behaviour, effort, cost.

### 3. Pick the one it depends on most
The belief that, if false, makes the plan fail or its cost explode, and that is **still unchecked**. A load-bearing belief that's already a fact doesn't need testing. If two tie, pick the one that's cheaper to test.

### 4. Run it through the five questions
Briefly and concretely. This sharpens the belief, and it often shows what the test should measure (question 4) and what the fallback is (question 5).

### 5. Turn it into a prediction with a threshold
Set pass and fail **before** testing, in numbers: "p99 write latency under 20 ms at 3,000 writes/s on the new database with our real schema". A test without a threshold set in advance can be read as a pass whatever happens.

### 6. Design the smallest test that could fail
Cheapest, fastest and most reversible first:
- read the docs or source for a known limit (minutes)
- profile or measure the current system (an hour)
- a micro-benchmark or script against the real thing (hours)
- a spike: the thinnest end-to-end slice (a day or two)
- shadow traffic or dual writes (days)
- a canary, feature flag or small-percentage rollout (days, real users)

Use real data and real load shapes where the belief is about them; a toy test proves only toy results.

### 7. Decide in advance what each result means
**Works → commit. Fails → stop or redesign** (question 5 already gave the alternative). Write this rule down before running the test.

### 8. Run it if you can
If the code and environment are available, build and run the test, then report the result against the threshold.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

This follows the source's Plan → Small test → Commit / Stop diagram:

```
Plan: <...>
Cost of committing: <time, money, reversibility>

Belief it depends on most: <...>
Why this one: <if false then ...; currently unchecked because ...>
Five questions: <one line each>

Prediction (set now): <measurable threshold>
Smallest test: <what> · cost: <...> · time: <...>
Decision rule: works → <commit to ...> · fails → <stop / redesign to ...>

Result (if run): <numbers> → <commit / stop>
```

## Example

Plan: move the events table (2B rows) from Postgres to ClickHouse to make dashboards fast. Cost: about 6 engineer-weeks plus a month of dual pipelines.
Depends most on: "our dashboard queries get more than 10× faster in ClickHouse", which came from a vendor benchmark on a different query shape.
Prediction: the 5 slowest dashboard queries run in under 1 s at p95 on 200M real rows.
Test: load one month of real events into a single ClickHouse node and run the 5 queries; 2 days.
Rule: works → plan the migration; fails → try Postgres partitioning plus rollup tables instead.

## Hand-offs
- Not sure which beliefs the plan rests on → `assumption-audit` first.
- The test passes and you're designing the new system → `clean-slate-design`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · riskiest-assumption-test
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
