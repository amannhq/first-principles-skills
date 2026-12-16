---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

GET /dashboard takes 2.4s at p95. The team wants to rewrite the frontend in a faster framework. A trace of a typical request: DNS and TLS 120ms, auth middleware 80ms, three sequential calls to /api/stats at about 450ms each, server render 150ms. Is the rewrite the right move?
