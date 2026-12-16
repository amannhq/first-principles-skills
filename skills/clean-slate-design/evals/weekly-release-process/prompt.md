---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Design our release process from scratch. Current: code freeze Thursday, the QA team manually tests on staging Friday, a release manager deploys Monday 6am with a 40-step runbook and two approvals. We deploy once a week. 20 engineers, one monolith, 92% test coverage, feature flags exist but are rarely used.
