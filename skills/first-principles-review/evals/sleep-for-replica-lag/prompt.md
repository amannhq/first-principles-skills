---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Can you challenge the approach in this diff?

```python
def update_profile(user_id, data):
    db.primary.execute(UPDATE_SQL, data, user_id)
    time.sleep(2)  # wait for replica, same as we do in orders/
    return db.replica.fetch_one(SELECT_SQL, user_id)
```
