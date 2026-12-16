---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We want to rewrite our Python image-processing worker in Rust because it 'should be 10x faster', and we spend $6k a month on worker instances. The estimate is 3 months for 2 engineers. How do we de-risk this?
