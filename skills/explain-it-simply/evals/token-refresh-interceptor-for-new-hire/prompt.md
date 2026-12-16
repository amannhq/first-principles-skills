---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Explain what this does for a new hire on our frontend team:

```js
let refreshing = false;
let queue = [];

api.interceptors.response.use((r) => r, async (error) => {
  const original = error.config;
  if (error.response?.status !== 401 || original._retry) throw error;
  original._retry = true;

  if (refreshing) {
    return new Promise((resolve) => queue.push(() => resolve(api(original))));
  }

  refreshing = true;
  const { data } = await axios.post('/auth/refresh');
  setToken(data.token);
  refreshing = false;
  queue.forEach((cb) => cb());
  queue = [];
  return api(original);
});
```
