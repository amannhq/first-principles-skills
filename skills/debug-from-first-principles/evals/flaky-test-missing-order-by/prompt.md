---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

`test_order_total_with_discount` fails about 1 in 20 CI runs. Everyone calls it flaky and we added `@pytest.mark.flaky(reruns=3)`. It still bites us sometimes. Here's the test:

```python
def test_order_total_with_discount(db):
    make_order(customer=CUSTOMER, items=[("A", 10)])
    make_order(customer=CUSTOMER, items=[("B", 20)], discount="SAVE10")
    orders = list(Order.objects.filter(customer=CUSTOMER))
    assert orders[1].total == 18
```

`Order` has no `Meta.ordering`. CI uses Postgres 15, local dev uses SQLite. Find the root cause properly.
