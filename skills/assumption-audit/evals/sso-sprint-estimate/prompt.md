---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Here's my plan for the sprint: add SAML SSO for our enterprise prospect Globex. 3 days of work, because our auth library supports SAML. Their sales contact says they need it by the 30th to sign. We'll reuse our existing user model; SAML users will just be normal users with a flag. Can you sanity-check my assumptions?
