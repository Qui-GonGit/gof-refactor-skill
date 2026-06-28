# Chain of Responsibility

**Intent:** Pass a request along a chain of handlers; each decides to handle
it or forward.

## When to use
- Decouple sender from a specific handler; layered/ordered handling (auth,
  validation, logging, middleware pipelines).

## When NOT to use
- Order or branching is complex and not linear → Middleware / explicit
  pipeline, or Strategy with selection.

## Example (TypeScript)
```ts
type Handler = (req: Req, next: () => void) => void;
const chain = (hs: Handler[]) => (req: Req) => {
  const next = (i = 0) => i < hs.length ? hs[i](req, () => next(i + 1)) : undefined;
  next();
};
```

## Refactor tip
Replaces long `if (cond) ... else if (cond) ...` sequences when each step can
either short-circuit or pass through. In web stacks, usually expressed as
middleware rather than Paul ChainOfResponsibility classes.