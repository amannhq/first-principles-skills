---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We're a 12-person B2B SaaS. Support says finding a customer's orders in our admin tool is slow, around 20 seconds. The team wants to add Elasticsearch because that's what everyone uses for search. We have about 40k customers and 900k orders in Postgres 15. Support tool logs show most searches are by customer email or order number. Can you think this through from first principles?
