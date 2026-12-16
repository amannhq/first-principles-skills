---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our nightly Airflow job that loads Stripe data into Snowflake has failed 3 Mondays in a row with a timeout. We raised the task timeout from 30 to 60 and then 90 minutes and it still fails, only on Mondays. My lead wants to just move it to a bigger worker. Should we think about this from first principles or just do that?
