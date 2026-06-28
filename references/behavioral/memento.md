# Memento

**Intent:** Capture and externalize an object's internal state so it can be
restored later, without breaking encapsulation.

## When to use
- Undo/rollback/transaction snapshots that must hide internals.

## When NOT to use
- Object is immutable / re-creatable from public data → no memento needed.
- State is huge → snapshot costs dominate.

## Example (TypeScript)
```ts
class Editor {
  private text = '';
  snap(): Memento { return { text: this.text }; }     // immutable snapshot
  restore(m: Memento){ this.text = m.text; }
  type(s: string){ this.text += s; }
}
interface Memento { readonly text: string; }
```

## Refactor tip
Pairs with Command for undo. Ensure the memento is opaque to clients so
internal structure can change during the refactor.