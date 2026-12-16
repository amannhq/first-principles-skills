---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

In jobs/sync_inventory.py there's `BATCH_SIZE = 200  # DO NOT RAISE - see incident`. The sync takes 3 hours now and we'd like it faster. I ran git log -S and found commit 4f9e2a1 (2019-03-14): 'Lower batch size to 200 - MySQL 5.6 replication lag on bulk upserts (INC-112)'. We migrated to Postgres 15 on RDS in 2022. Should we raise it?
