---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I'm about to open a PR for 'export users to CSV' for admins. I built a generic ExportService with pluggable formatters (CSV, XLSX, JSON), a background job queue with Redis and BullMQ, an S3 upload with a signed URL emailed to the admin, and a progress-tracking UI. About 1,900 lines. We have 12k users. Only CSV was asked for. Can you review the scope?
