---
tags: [skill-creator, first-principles]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Review this PR from a first-principles angle. It adds sending invoices to our internal billing API.

```ts
// billing/retry.ts (copied from payments/retry.ts)
export async function withRetry<T>(fn: () => Promise<T>): Promise<T> {
  let delay = 200;
  for (let attempt = 0; attempt < 7; attempt++) {
    try { return await fn(); }
    catch (e) { await sleep(delay); delay *= 2; }
  }
  return fn();
}

// billing/InvoiceSender.ts
export interface InvoiceTransport { send(inv: Invoice): Promise<void>; }
export class HttpInvoiceTransport implements InvoiceTransport {
  async send(inv: Invoice) {
    await withRetry(() => http.post('http://billing.internal/invoices', inv));
  }
}
export class InvoiceSender {
  constructor(private transport: InvoiceTransport = new HttpInvoiceTransport()) {}
  send(inv: Invoice) { return this.transport.send(inv); }
}
```

The billing API returns 400 for invalid invoices and is not idempotent.
