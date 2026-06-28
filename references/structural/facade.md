# Facade

**Intent:** Provide a unified, simplified interface to a complex subsystem.

## When to use
- Tame a god class / entangled subsystem clients depend on.
- Reduce client coupling: depend on a small facade, not N internals.

## When NOT to use
- Subsystem is already small / clean.
- Will the facade become another god class → split into multiple facades.

## Example (TypeScript)
```ts
class OrderFacade {
  constructor(private inv: Inventory, private pay: Payment, private ship: Shipping){}
  place(o: Order) {
    this.inv.reserve(o);
    this.pay.charge(o);
    this.ship.dispatch(o);
  }
}
```

## Refactor tip
First line of defense for **god classes**: keep the messy internals, expose a
clean `XxxService` facade, migrate callers, THEN refactor internals under
tests. The facade itself must stay thin — or it's a new god class.