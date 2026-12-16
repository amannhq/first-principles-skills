---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

If we built our notification system today, what would it look like? Today: 6 microservices (api, router, email-sender, push-sender, template-service, scheduler), Kafka between them, built in 2018. Facts I know: about 40k notifications a day; 95% email, 5% push; every team says delivery within 5 minutes is fine; 14 internal services call POST /notify and we can't change that API; marketing edits email templates without deploys.
