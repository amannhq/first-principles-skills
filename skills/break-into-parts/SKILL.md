---
name: break-into-parts
description: Split a big, slow or expensive problem into parts that add up to the whole, measure each part separately, and find where the cost really sits, which is often not where people expect. Use for performance and cost work such as slow builds or CI, slow pages or endpoints, high p95 or p99 latency, large bundles, memory use, slow test suites, long deploys, and high cloud, infra or vendor bills; for any "why is this so slow" or "why is this so expensive" question; when someone wants to optimize or rewrite before measuring; and for breaking an overwhelming task into smaller problems.
license: MIT
---

# Break It Into Parts

A big problem is hard to think about as one thing. Split into parts, it is usually several smaller problems, and the expensive part is often not the one you expected.

## From the source

**The rule, word for word:**

> Split the problem into its parts and look at each one separately. The part that costs the most is often not the part you expected.

**The idea.** A big problem is hard to think about as one thing. Split into its parts, it usually turns out to be several smaller problems, and some of them are much easier than the whole looked.

**The source's example.** In the early 2000s, buying a rocket cost tens of millions of dollars. Instead of accepting the price, Elon Musk asked what a rocket is made of (aluminium, titanium, copper, carbon fibre and fuel) and what those cost on the open market: about 2 percent of the price. The rest came from the way rockets had always been built and sold. The diagram labels each part of the rocket, captioned "Materials: about 2% of the price". The table in the Output does the same for a bill, a build or a request: each part, its share, and how much of it must happen.

## Procedure

### 1. State the total as one number
With a unit and where it came from: "CI takes 24 min (median of the last 50 runs)", "AWS bill $18.4k/month", "checkout p95 1.8 s".

### 2. Write down the expected biggest part, before measuring
What does everyone think the cost is? Write it down now. The comparison at the end is where the insight is, and it only works if the guess was recorded first.

### 3. Split into parts that add up to the total
Use the natural seams: pipeline stages, trace spans, bill line items by service or tag, bundle modules, test files, request phases (DNS, TLS, server, database, render). Parts shouldn't overlap, and together they should cover the whole.

### 4. Measure each part
Use the tool that gives real numbers: a profiler, tracing, CI timing, `time`, the cost console grouped by service or tag, a bundle analyzer, test durations, `EXPLAIN ANALYZE`. Label anything estimated as an estimate. Check that the parts add up to about the total. If they don't, add an "unaccounted" row and go looking for it; missing time or money is often the answer. Watch for parts that run one after another when they could overlap, since their cost adds up.

### 5. Rank, and compare with the guess
Sort by cost. Was the biggest part the expected one? Say so either way.

### 6. For the top parts, separate material from habit
Ask what each top part is actually made of. The **irreducible core** is what must happen (bytes that must move, compute that must be done, data that must be stored). The rest comes from how it's done (retries, duplication, sequential steps, over-provisioning, defaults never changed, work done for nobody). The gap between the two is the opportunity: the rocket's 98%.

### 7. Note the easy parts
Some parts are much easier than the whole looked. Small, safe wins go first.

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

```
Total: <number, unit, source>
Expected biggest part (before measuring): <guess>

| Part | Measured | % of total | How measured | Irreducible core | The rest comes from |
|------|----------|------------|--------------|------------------|---------------------|
| ...  |          |            |              |                  |                     |
| Unaccounted | | | | | |

Biggest part: <part>. Expected? yes / no
Opportunities (largest first): <list>
Easy wins: <list>
```

If you can't measure from where you are, give the exact commands or console views the user should use to get each number, and mark the table as estimates.

## Example

Total: AWS $18.4k/month. Expected biggest part: EC2.
Measured: data transfer out $7.9k (43%), EC2 $4.1k (22%), RDS $3.0k, NAT gateway $2.2k, S3 $0.6k, other $0.6k.
Biggest part: data transfer, which nobody expected. Core: about 2 TB/month of real API responses. The rest: images served straight from S3 without the CDN, and cross-zone traffic through the NAT gateway.
Easy win: put the existing CloudFront distribution in front of the image bucket.

## Hand-offs
- A part shouldn't exist at all → `scope-to-minimum`.
- A part exists because of an old rule → `inherited-limits-check`.
- The fix for the biggest part is costly or risky → `riskiest-assumption-test`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · break-into-parts
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
