# What Counts as a Fact in Software Work

Every skill in this pack depends on one rule from the source:

> Write down everything you believe about the problem. Next to each belief, write "fact" or "assumption". Only count something as a fact if you have checked it yourself.

This file says what "checked it yourself" means when the problem is code, systems or engineering decisions.

## Checked: a fact

| Tag | Meaning | Example |
|---|---|---|
| `read` | You opened the code, config, schema, data or history and can cite where | `auth/session.ts:42 sets cookie domain from req.hostname` |
| `ran` | You ran it in this session and saw the result | `curl -i /orders → 500`, failing test output, a reproduction |
| `measured` | You have a number from a profiler, metric, trace, log query, bill or benchmark | `p95 = 1.8 s over the last 7 days (Grafana)` |
| `doc` | Official docs or source code for the exact version in use, quoted | `Postgres 15 docs, "CREATE INDEX CONCURRENTLY": ...` |

## Not checked: an assumption (however confident it feels)

- what the ticket, issue, PM or a teammate says
- what a comment, function name, variable name or README says the code does
- "it worked before", "it works on my machine", "it should"
- docs or answers for a different version, Stack Overflow, blog posts, vendor case studies
- what you (the model) remember from training
- the conclusion of an earlier step that was itself built on an assumption

From the inside, "assumptions feel exactly like facts, which is why they are so hard to spot".

## The four statuses

Every belief gets exactly one status. Use these words in the "Status" column of any table.

| Status | Meaning | Build on it? |
|---|---|---|
| **fact** | Checked by you: read, ran or measured (cite which) | Yes |
| **reported** | Stated by a person (the user, the plan's author, a teammate), but not checked by you ("we have 40k customers", "CI uses Postgres 15") | Yes, provisionally. If it is load-bearing, say so and say how to check it |
| **assumption** | Believed without a check (from a ticket, comment, name, memory, vendor material, or inferred) | No. Cross it out until checked |
| **refuted** | Checked, and it turned out false | No. Say what is true instead |

Code, config, logs or data that the user pasted into the conversation count as **read**: you can check them yourself. What the user *says about* the system is **reported**. Your own inferences are never reported: a mechanism you worked out, or what you remember about how a database or library behaves, is an **assumption** however likely, until you check it or quote the docs for the exact version (which makes it a fact: doc).

Inline, tag like this: `[fact: read auth/session.ts:42]`, `[fact: ran npm test]`, `[fact: measured p95 1.8 s]`, `[reported: user]`, `[assumption: ticket says]`, `[refuted: ran it, returns 200]`.

When an assumption is cheap to check (one file read, one command, one query), check it instead of carrying it.

A short qualifier in brackets is fine when the plain status would mislead, for example `refuted (as worded)` for "infinite scale": false as stated, though a weaker version may hold. Don't stack statuses ("fact (refuted)"); pick the one that is true now.

## When you can't check anything

With no access to the system (only the conversation), most beliefs will be reported or assumption. That's fine: say once, near the top, that nothing was run, keep the tags honest, and end with the checks the user should run, cheapest first. Don't present a plausible mechanism as a fact.

Crossing out an assumption does not mean it is false. It means nothing gets built on it until it is checked.

## Labels that are not causes

"flaky", "race condition", "network blip", "timing issue", "user error", "bad data", "legacy", "performance issue", "caching issue", "config problem", "eventual consistency". These name a category, not a cause. Ask what exactly happens, and why, once more.

## The source examples, mapped to software

| Source example | Software analogue |
|---|---|
| Choosing a degree because the family did (S01) | Picking a stack because the last company or big tech uses it |
| "Bad at maths" from one failed test (S03) | "This service can't scale" from one incident two years ago |
| Keys with no fixed place (S04) | A cookie domain taken from whichever host served the login |
| Rocket materials about 2% of the price (S05) | Compute is 20% of the bill; data transfer is 40% |
| Drill vs. hole (S06) | "Add Redis" vs. "product pages load in under 300 ms" |
| Grandmother's small pan (S07) | A batch size chosen for a database that was replaced years ago |
| Ten-page report, three numbers used (S08) | A 40-minute CI pipeline when the merge gate needs 6 minutes of it |
| SpaceX building from raw materials (S09) | Designing from measured load, not from the reference architecture |
| Feynman's lecture (S10) | A postmortem that can't say what happened without "race condition" |
| Cakes at a weekend market (S11) | A two-day spike or a 5% canary before a migration |
| Boiling an egg (S12) | Naming a variable, picking a well-known date library |
| Mark's gym plan (S13) | "We need full E2E coverage" so no tests get written at all |
| Sara's qualification (S14) | "We need SOC 2 first" vs. what buyers actually check |
| The family and the ham (S15) | A release step everyone follows and nobody can explain |
