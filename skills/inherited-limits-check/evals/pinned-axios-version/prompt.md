---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our package.json pins `"axios": "0.21.1"` with a comment saying don't upgrade, it breaks uploads. Nobody on the team knows why. How should we figure out whether we can upgrade?
