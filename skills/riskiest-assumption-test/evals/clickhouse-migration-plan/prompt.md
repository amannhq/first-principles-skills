---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We plan to migrate our events table (2B rows, Postgres 15) to ClickHouse to make customer dashboards fast. Estimate: 6 engineer-weeks plus a month of dual writes. The vendor benchmark says 100x faster. Our 5 slowest dashboard queries take 8 to 25 seconds now. We're ready to start next sprint. Anything we should do first?
