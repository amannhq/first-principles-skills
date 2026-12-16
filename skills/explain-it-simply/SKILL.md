---
name: explain-it-simply
description: Test understanding by explaining a system, bug, design, change or concept in plain words to someone who knows nothing about it, and flag every place the explanation gets stuck or reaches for jargon as a gap to investigate. Use whenever writing or reviewing a PR description, postmortem, incident summary, design doc, ADR, README, onboarding notes or handover, when the user asks to "explain like I'm new", "ELI5", "rubber-duck this", "do I actually understand this", and whenever an explanation (yours or theirs) leans on buzzwords like "race condition", "eventual consistency", "it's a caching issue" or "the framework handles it".
license: MIT
---

# Explain It Simply

If you cannot explain something in plain words, you probably haven't broken it down far enough. Jargon often covers the exact place where understanding stops. This skill uses plain explanation as a test, and the gaps it finds are the main result.

## From the source

**The rule, word for word:**

> Explain the problem out loud to someone who knows nothing about it. Wherever you get stuck or reach for a fancy word, you have found something you do not yet understand.

**The idea.** If you can't explain something in plain words, you probably haven't broken it down far enough. Hard words and jargon often cover the exact places where understanding stops. The source draws two paths: "Hard words" along a wavy line to "Lost", and "Plain words" along a straight arrow to "Got it".

**The source's example.** Richard Feynman was asked to prepare a first-year lecture on a difficult point in physics. After a few days he said he couldn't bring it down to their level, and that this meant nobody really understood it yet. For him a simple explanation was the test of understanding, not a courtesy to the audience. This skill uses it the same way: the places where the plain version breaks are the findings.

## Procedure

### 1. Pick the listener
Someone smart who knows nothing about this system: a new hire on day one, an engineer from another team, a product manager. Write for them.

### 2. Explain what actually happens, step by step
Plain words, short sentences. Be concrete: real names of services and files, real numbers, and one specific example (a particular request, user, row or event) followed from start to end. The order of events beats a list of components.

### 3. Jargon check
For each technical term, either replace it with plain words or define it in one plain sentence the listener would understand. If you can't define it without another technical term, that's a **gap**.

### 4. Stuck check
Mark a **gap** wherever the explanation leans on words that hide a step: "somehow", "basically", "handles", "takes care of", "magic", "under the hood", "for some reason", "it just works", "the framework does it", "eventually", "should". Also mark any step where you can't say what happens when something fails.

### 5. Close the gaps you can, and don't invent the rest
For each gap, say exactly what isn't known and how to find out (which file to read, what to run, who to ask). If the code is available, read it now, close the gap, and rewrite that part of the explanation. A gap you can't close stays a gap: don't fill it with a plausible mechanism and present that as fact. Open gaps are the honest state of understanding.

### 6. Deliver
The plain explanation (rewritten with the closed gaps) plus the gap list. If this was for a document (PR description, postmortem, announcement), give the final text ready to paste, with open gaps marked as unknowns rather than hidden.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

```
## Plain explanation
<step by step, concrete, for someone new>

## Gaps found
| Where it got stuck | Word reached for | What we don't actually know | How to find out | Closed? |
|--------------------|------------------|-----------------------------|-----------------|---------|

## Terms kept, with plain definitions
- <term>: <one plain sentence>
```

## Example

Draft postmortem line: "The outage was caused by a race condition in the cache layer under high concurrency."
Plain attempt: "When two requests for the same product arrived at once, both found the cache empty, both... [stuck: then what?]"
Gap: what happens when both miss? Read `cache/get_or_set.py`: both query the database and both write; the slower one stores the price it read *before* the update. Closed.
Rewritten: "When a price changed, two requests could read the price from the database at almost the same moment as the update. The one that finished last wrote the old price back into the cache, where it stayed for an hour."

## Hand-offs
- A gap turns out to be a bug → `debug-from-first-principles`.
- Reviewing a PR rather than writing one → `first-principles-review`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · explain-it-simply
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
