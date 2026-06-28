# Observer

**Intent:** Define a one-to-many dependency; when one object changes state,
all dependents are notified automatically.

## When to use
- Events, reactive updates, "shotgun surgery" caused by many objects needing
  to react to one change at once.

## When NOT to use
- Single listener → direct call is simpler.
- Notifications cascade unpredictably → Mediator or explicit event bus with
  tracing.

## Example (TypeScript)
```ts
type Listener<T> = (v: T) => void;
class Subject<T> {
  private ls = new Set<Listener<T>>();
  subscribe(l: Listener<T>){ this.ls.add(l); return () => this.ls.delete(l); }
  notify(v: T){ this.ls.forEach(l => l(v)); }
}
```

## Refactor tip
Cures "every time X updates I must also update A, B, C". Modern languages
often give this as built-in events / reactive streams — prefer those over
hand-rolled classes.