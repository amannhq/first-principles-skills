---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

users keep getting randomly logged out of our app. last week we bumped the session TTL from 1h to 24h and it's still happening, a few times a day per user. frontend is at app.acme.io, the API is at api.acme.io. the login page can be reached from either host depending on which link people click. here's the session code:

```ts
// auth/session.ts
export function issueSession(req: Request, res: Response, token: string) {
  res.cookie('sid', token, {
    domain: req.hostname,
    httpOnly: true,
    secure: true,
    sameSite: 'lax',
    maxAge: 24 * 60 * 60 * 1000,
  });
}
```

can you debug this from first principles?
