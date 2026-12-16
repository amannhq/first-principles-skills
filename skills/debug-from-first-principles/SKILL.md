---
name: debug-from-first-principles
description: Debug a recurring or stubborn bug from first principles. Separate checked facts from assumptions, ask "why?" until reaching a cause the code can change, and prove that cause with a small test before fixing. Use whenever a bug keeps coming back, a fix didn't hold, tests pass but production fails, a test is called flaky, an error is intermittent, "it should work but doesn't", "we already fixed this", or the user asks to find the root cause, do a five whys, or debug from first principles. Prefer this over a quick patch whenever the same symptom has appeared before or the obvious explanation was already tried.
license: MIT
---

# Debug From First Principles

Most debugging time is lost building on a "fact" that was never checked. This skill makes every step of the reasoning stand on something checked, and stops only at a cause you can change.

## From the source

**The rules, word for word:**

> Write down everything you believe about the problem. Next to each belief, write "fact" or "assumption". Only count something as a fact if you have checked it yourself.

> When a problem keeps happening, ask why it happened, then ask why about your answer. Stop when you reach something you can change directly.

> Find the one belief your new plan depends on most, and test it in a small, cheap way before you commit to the plan.

> Treat everything you believe about a problem as open to question, except the facts at the very bottom.

**The idea.** Ask why a problem happens, then ask why about that answer, and keep going. Toyota made this a factory standard, the Five Whys, because about five rounds usually reach the real cause. Each answer has to be a fact: a chain of reasoning is only as good as the facts under it, and if one "fact" is really an assumption, everything built on it can be wrong however careful the reasoning was.

**The source's example.** Someone is late for work most mornings. Why? They leave ten minutes after they planned to. Why? They spend those minutes looking for their keys, wallet and badge. Why? Those get put down in a different place every evening. Root: the keys have no fixed place, so a bowl by the front door fixes it. The cause is not waking up late, and not "being a disorganised person": a label is not a cause. The source draws a vertical chain of boxes joined by "why?" arrows, with the root highlighted; the why chain in the Output has the same shape.

## What counts as a fact here

Checked means one of: **read** (you opened the code, config or data and can cite `file:line`), **ran** (you reproduced it or ran the command in this session), **measured** (a number from logs, metrics, traces or a profiler). What the user tells you about their system is **reported**: usable, but say when the chain rests on it. Everything else is an **assumption**: the ticket, a comment, a function's name, "it worked before the deploy", docs for another version, and what you remember from training. A belief you checked and found false is **refuted**. Details in `references/facts-in-software.md`.

## Procedure

### 1. State the symptom in one sentence
Observable behaviour, not a theory. "POST /orders returns 500 for about 2% of requests since Tuesday's deploy", not "the database is flaky". Include when, how often and where, if known.

### 2. Write down every belief
List everything you and the user believe about this bug, one per line, especially the ones that feel too obvious to write: "the env var is set in prod", "this handler runs once per request", "the cache is cleared on write", "nothing changed in that service", "the test covers this path". Include the belief behind any fix already tried.

### 3. Tag each belief, and check the cheap ones
Give each one status: `fact` (with its evidence), `reported` (the user said it, you haven't checked), `assumption`, or `refuted` (checked and false). Code or logs pasted into the conversation count as read. Your own inferences, and what you remember about how a tool behaves, are assumptions, not reported, however likely they are. Then, for every assumption the reasoning depends on that is cheap to check (one file read, one command, one log query), check it now and re-tag it. Don't carry an assumption you could check in a minute. A crossed-out belief isn't false; nothing gets built on it until it's checked.

### 4. Ask why, standing on facts
Start at the symptom and ask why it happens. Before asking the next why, make sure the answer is a fact; if it isn't, check it first, or, when you can't, mark the link as reported or assumption and carry on. Keep going until you reach **something you can change directly** in code, config, data or process.

- Labels are not causes: "flaky", "race condition", "network blip", "timing issue", "user error", "bad data", "legacy code". If an answer is a label, ask why again: what exactly races, what makes the data bad.
- About five rounds usually reaches the real cause. Stop earlier if you hit something changeable; go further if not.
- If an answer has two real causes, branch and follow both.
- Don't stop at "someone made a mistake". Ask why the mistake was possible.

### 5. Prove the cause before fixing
Turn the root cause into a prediction and test it cheaply: a failing test, a minimal reproduction, or "if X is the cause, then doing Y will make it fail every time (or never)". Run it if you can. If you can't (no access to the system), still write the exact test, mark the result "not run", and name the result that would prove the chain wrong, so the user can settle it in one step. If the prediction fails, an assumption is hiding in the chain: go back to step 3.

### 6. Fix at the bottom of the chain
Fix the root, not the symptom. In the source, the fix for being late every morning is "a bowl by the front door", not an earlier alarm. Optionally add a guard or a clearer error at the symptom so the next failure is louder. Re-run the proof from step 5 and show it now passes. Remove workarounds (retries, bigger timeouts, longer TTLs) that were only there to hide the symptom.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

Use this structure. The why chain has the shape of the source's Five Whys diagram: one line per why, root at the bottom.

```
## Symptom
<one sentence>

## Beliefs
| # | Belief | Status | Evidence or how to check |
|---|--------|--------|--------------------------|

## Why chain
Symptom: <...>
  ↓ why? <answer>   [fact: <evidence>]
  ↓ why? <answer>   [fact: <evidence>]
  ↓ why? <answer>   [fact: <evidence>]
ROOT (changeable): <...>

## Proof
Prediction: <if the root is X, then Y>
Test: <what was run, or the exact test to run>  →  Result: <...> or "not run"
Would prove the chain wrong: <result>

## Fix
At the root: <change>
Guard at the symptom (optional): <change>
Workarounds to remove: <...>
Verified by: <re-run result, or "not run">

## Checks for you, cheapest first   (only when you couldn't run things yourself)
1. <check>  →  <what each result would mean>
```

If you couldn't run anything, say so once, keep the unchecked links marked as reported or assumption, and fill in the last section.

## Example

Symptom: "Users get logged out at random, a few times a day."

- why? The session cookie is missing on some requests. [fact: ran, the HAR shows no cookie on api.example.com calls]
- why? The cookie is set for `app.example.com` only. [fact: read, `auth/session.ts:42` sets `domain: req.hostname`]
- why? The domain comes from whichever host served the login. [fact: read, same line]
- ROOT: the cookie domain is never configured explicitly. Changeable.
- Proof: log in via `app.`, call `api.`: logged out every time. Fix: set `domain: ".example.com"` from config, add a test, and undo last week's TTL increase.

The earlier fix (raising the session TTL) treated the symptom and was built on the unchecked assumption "sessions are expiring".

## Hand-offs
- The root cause is an old rule or workaround → `inherited-limits-check`.
- Writing the postmortem → `explain-it-simply`.
- The fix is large or risky → `riskiest-assumption-test`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · debug-from-first-principles
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
