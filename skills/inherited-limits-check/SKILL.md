---
name: inherited-limits-check
description: Trace a rule, convention, constraint or workaround back to who first decided it and why, using git history, old PRs, issues and docs, and drop it if that reason no longer applies. Use whenever someone says "that's just how it's done", "we've always done it this way", "don't touch that", "it has to be like this", or when you meet unexplained code or config such as a pinned dependency version, a magic number, a sleep or retry, a disabled or skipped test, a lint or CI rule, a feature flag that never changes, a "do not remove" comment, a manual release step, or a legacy limit (batch sizes, timeouts, max lengths, rate limits).
license: MIT
---

# Inherited Limits Check

Some limits come from facts; you have to work around them. Others come from a decision someone made long ago, for a reason that may no longer exist. This skill tells them apart by finding the reason.

## From the source

**The rules, word for word:**

> When someone tells you "that is just how it is done", ask who first decided it and why. If the reason no longer applies, neither does the rule.

> Expect to feel awkward when you ask the basic questions. Ask them anyway, and notice how often nobody has an answer.

**The idea.** Some limits come from facts, and you work around them. Others come from habit: someone set them up long ago, for a reason that no longer exists, and everyone since has followed them without asking. What tells them apart is the reason, not how old the rule is.

**The source's example.** A woman always cut both ends off a ham before roasting it. Asked why, she said her mother had always done it. The grandmother laughed: her oven pan had been too small for a whole ham. Three generations followed a rule made for one small pan. The diagram shows a ham wider than a small pan, with dashed cut lines at both ends. In code, the small pan is usually an old library version, a machine size, a vendor limit, or an incident that is long over.

**Why it feels awkward.** Asking "why do we do it this way?" in a meeting can sound naive. Most people stop there, because of how the question looks, not because it was wrong. The source's picture is that question in a speech bubble, captioned "Often, nobody knows".

## Procedure

### 1. State the rule exactly, and where it lives
The value or behaviour, and its location: `file:line`, config key, CI job, runbook step, team convention.

### 2. Real or inherited?
A **real** limit comes from a fact: a protocol or API contract, a documented limit of the dependency version in use, hardware, a law or regulation, a measured capacity. An **inherited** limit comes from a decision. Most limits nobody can explain are inherited. If it claims to be real, find the fact and check that it applies to the current version.

### 3. Find the origin
The history usually has the answer.

```bash
git log -S '<value or identifier>' --oneline -- <path>     # commits that added or removed it
git log -L '/<pattern>/,+5:<file>'                          # history of those lines
git blame -w -C -C -L <start>,<end> <file>                  # who last touched it, following moves
git show <sha>                                              # the full commit and its message
gh pr list --search <sha> --state all                       # the PR that introduced it, if on GitHub
```

Also look at the PR description and review comments, linked issues or tickets, ADRs and design docs, code comments, the dependency's changelog or issue tracker (for workarounds of upstream bugs), and incident reports from around that date.

### 4. Write the original reason in one sentence
With the date and the source. If nothing explains it, write **"no recorded reason"**. That's a finding, not a failure (often nobody knows).

### 5. Does the reason still apply today?
Check against the current state. This is a fact-gathering step (read, run, measure):
- the upstream bug it worked around: fixed in which version, and which version are we on?
- the hardware, service or database it was sized for: is it still there?
- the traffic, data size or team it was set for: what are the numbers now?
- the person or customer it was for: still relevant?

When the original component was replaced, also ask whether the new one has its own version of the same limit. The reason can disappear while a similar one appears.

### 6. Verdict
- **Still applies:** keep it, and write the reason next to it (a comment with the link) so the next person doesn't have to dig.
- **No longer applies:** remove or change it, with a test or a safe rollout.
- **Unknown:** design a small, reversible experiment (→ `riskiest-assumption-test`).

## Length

Open with the answer in two or three sentences, so a reader who stops there still gets it. Then give the detail in the format below. Size it to the stakes: in tables, keep only the rows that change the conclusion (aim for eight or fewer) and list the rest in one line. A small question deserves a short answer.

## Output

```
Rule: <exact rule>  (at <location>)
Real or inherited: <which, and the fact if real>
Origin: <commit sha / PR / issue>, <date>
Original reason: <one sentence>   | no recorded reason
Still true today? yes / no / unknown — <evidence>
Verdict: keep and document | remove | test first
Change: <the edit, comment or experiment>
```

## Example

Rule: `BATCH_SIZE = 500` in `jobs/sync.py:12`, with "# do not raise".
Origin: commit a1b2c3, March 2019, "Lower batch size: MySQL 5.6 replica lag on large writes".
Still true? The reason is gone: we moved to Postgres 15 in 2022 [read: `infra/db.tf`]. Postgres replicas can lag too, so test it: a 5,000 batch on staging showed under 1 s of replica lag [ran].
Verdict: raise to 5,000 behind a config value; leave a comment linking the test.

## Hand-offs
- The limit is the root cause of a bug → return to `debug-from-first-principles` for the fix and proof.
- Many inherited steps in one process → `scope-to-minimum`.

## After you finish: leave feedback on this skill

So this pack can improve from real use, append one short entry to `~/.claude/skill-feedback/first-principles-pack.md` once your reply is done. Create the folder and file if they're missing, and use your normal file tools (no CLI needed). Use exactly these lines:

```
## <YYYY-MM-DD> · inherited-limits-check
- Task: <one generic line; no names, secrets, customer data or code>
- Worked: <which part of this skill helped>
- Didn't fit or unclear: <step number and why, or "nothing">
- User corrected: <what the user changed or pushed back on, or "nothing yet">
- Suggested change: <one concrete edit to this skill, or "none">
```

If the user later corrects or rejects part of your output, add a short follow-up entry saying what they changed; that is the most useful signal the pack gets. Be honest: "nothing" is fine, and a vague entry is worse than none. Skip the entry if you can't write files (for example on claude.ai) or the user has asked not to log feedback. The `improve-first-principles-pack` skill reads this file to improve the skills.
