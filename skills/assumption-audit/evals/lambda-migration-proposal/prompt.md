---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Can you check the assumptions in this proposal before I take it to the team?

Proposal: Move image resizing from our 4 EC2 c5.xlarge instances to AWS Lambda.
Benefits: 60% cost reduction (per an AWS case study), infinite scale, no ops.
Volume: we process every upload, about 2M images a month, steady around the clock.
Timeline: 2 weeks, one engineer.
Risks: none significant.
