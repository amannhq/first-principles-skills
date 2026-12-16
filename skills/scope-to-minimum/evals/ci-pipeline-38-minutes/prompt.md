---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our GitHub Actions CI takes 38 minutes per push. Jobs, all sequential: eslint 3m, prettier check 2m, typecheck 4m, unit tests 6m, build docker image 7m, push image to ECR 3m, full Playwright e2e suite 11m, Lighthouse 2m. We merge about 25 PRs a day and only main deploys. Devs are annoyed. Do we need all of this?
