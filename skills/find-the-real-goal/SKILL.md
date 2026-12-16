---
name: find-the-real-goal
description: Separate what someone actually needs from the solution they assumed. Rewrite a request, ticket, feature idea or requirement as a goal that names no solution, define how to know it's met, then list other ways to reach it. Use whenever a ticket or request names its implementation ("add Redis", "we need Kubernetes", "build an admin panel", "add a retry", "migrate to GraphQL", "add a config flag", "make it a microservice"), when requirements read like solutions, for XY problems, when the user asks "what problem are we really solving" or "what's the real requirement", and before starting a feature so the work aims at the hole, not the drill.
license: MIT
---

# Find the Real Goal

People don't want a drill, they want a hole in the wall. Tickets usually arrive as drills. This skill finds the hole, then looks for the cheapest way to make it.

## From the source

**The rule, word for word:**

> Before you look for solutions, write down what you are really trying to achieve, in a way that does not mention any solution.

**The idea.** People mix up what they want with the way they assumed they would get it, and then only look at solutions that resemble their first idea. Someone who thinks they want a drill spends an afternoon comparing drills; someone who knows they want a hole in the wall might use an adhesive hook, or borrow a neighbour's drill. The source draws three arrows, "A drill", "A hook" and "A neighbour", all pointing at one circle on the wall labelled "The hole". Step 3 below fills in those arrows.

**A worked case from the source.** Sara works in customer service, wants to move into marketing, and assumes she first needs a $40,000, two-year qualification. Asking two people who hire showed the real goal: proof that she can bring in customers. Her rebuilt plan, one free and measured campaign for a local business, costs a few months of evenings. The qualification was one way to the hole, not the hole.

## Procedure

### 1. Write the request exactly as given
Then mark its **solution words**: technologies, components, and build verbs ("add", "migrate", "build", "use", "switch to").

### 2. Climb up with "what would that give us?"
Ask it of the request, then of the answer, until you reach an outcome a user, customer, operator or the business would notice without knowing anything about the implementation. That's the goal. (This is the Five Whys pointed upward: debugging asks why something happens; this asks why we want it.)

If the request comes with context (the ticket, an incident, a Slack thread, metrics), read it. The real goal is often stated there in passing.

### 3. Write the goal with no solution in it
Make it measurable where possible: who, what, how much, by when. Test it: could a different team meet this goal with a completely different approach? If the goal still names a technology or component, rewrite it.

### 4. Define how you'll know it's met
One acceptance check: a metric and a threshold, a test, or something a user can now do.

### 5. List at least three ways to get there
Include:
- the original request (it may well be the best one)
- a no-new-code option: config, an index, a process change, deleting something, a docs fix
- a "borrow the neighbour's drill" option: something already in the stack, a library, a managed service, another team's existing tool
- anything else the goal now makes obvious

Where the facts to choose between them are missing (for example, where the time actually goes), say what to measure first.

### 6. Compare quickly and recommend
Cost to build, cost to run, how reversible, time to first result. Recommend one.

### 7. Confirm the goal with the requester
If the requester is in the conversation, ask one short question that confirms the goal ("Is the real aim that product pages load in under 300 ms on mobile?"). The goal is theirs to confirm; the options are yours to propose.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

```
Request as given: <text>   (solution words: <list>)

Climbing up:
  <request> → what would that give us? <answer> → ... → <outcome>

Real goal (no solution named): <one sentence, measurable>
How we'll know it's met: <check>

Ways to get there:
| Option | What it is | Cost | Reversible? | Notes |
|--------|------------|------|-------------|-------|

Measure first (if needed): <...>
Recommendation: <option>, because <why>
To confirm: <one question, if needed>
```

## Example

Request: "Add Redis caching to the product API."
Climb: caching → faster product responses → product pages load faster → shoppers don't abandon slow pages.
Goal: "Product pages load in under 300 ms at p95 for shoppers." Check: p95 in real-user monitoring over 7 days.
Options: (1) a Redis cache: new infrastructure and invalidation bugs; (2) add the missing index on `products.slug`: the query is a 400 ms sequential scan [measured with EXPLAIN]; (3) HTTP cache headers plus the CDN already in front of the site; (4) precompute the listing page.
Recommendation: (2) then (3). Revisit Redis only if p95 is still above 300 ms.

## Hand-offs
- Once the goal is clear and the problem is open → `think-from-first-principles`.
- Redesigning a system around the goal → `clean-slate-design`.
- Picking an option that's costly to undo → `riskiest-assumption-test`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · find-the-real-goal
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
