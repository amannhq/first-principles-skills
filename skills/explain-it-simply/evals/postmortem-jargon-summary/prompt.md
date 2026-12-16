---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Can you clean up this postmortem summary for the company-wide channel? 'Root cause: a race condition in the distributed cache layer caused stale reads due to eventual consistency under high concurrency, leading to incorrect pricing for ~4% of checkouts between 14:02 and 14:47 UTC. Mitigation: cache flush. Remediation: TBD.'
