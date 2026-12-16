---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our AWS bill went from $9k to $18k a month over 6 months. Everyone assumes it's EC2 because we added servers. Cost Explorer by service for last month: EC2 instances $4,100; data transfer out $5,200; NAT gateway $2,300; RDS $2,900; CloudWatch logs $1,400; S3 $600; other $500. The invoice total is $18,000. Where should we look?
